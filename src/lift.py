"""Small, reusable statistics helpers for a two-arm conversion experiment."""
import numpy as np
import pandas as pd
from scipy import stats
from statsmodels.stats.proportion import confint_proportions_2indep, proportion_confint, proportions_ztest


def lift(x_t, n_t, x_c, n_c, alpha=0.05):
    """Treatment vs. control: absolute lift, relative lift, CIs and a two-sided z-test."""
    p_t, p_c = x_t / n_t, x_c / n_c
    lo, hi = confint_proportions_2indep(x_t, n_t, x_c, n_c, method="newcomb", compare="diff", alpha=alpha)
    z, p = proportions_ztest([x_t, x_c], [n_t, n_c])
    out = dict(rate_ad=p_t, rate_psa=p_c, diff=p_t - p_c, diff_lo=lo, diff_hi=hi, z=z, p=p)
    if x_t and x_c:  # relative lift: normal interval on the log risk ratio
        se = np.sqrt(1 / x_t - 1 / n_t + 1 / x_c - 1 / n_c)
        k = stats.norm.ppf(1 - alpha / 2)
        rr = p_t / p_c
        out |= dict(rel=rr - 1, rel_lo=rr * np.exp(-k * se) - 1, rel_hi=rr * np.exp(k * se) - 1)
    else:
        out |= dict(rel=np.nan, rel_lo=np.nan, rel_hi=np.nan)
    return out


def segment_lift(df, by):
    """One lift row per segment, with Holm-adjusted p-values and small-cell flag."""
    g = df.groupby([by, "group"], observed=True)["converted"].agg(["sum", "count"]).unstack("group")
    rows = []
    for seg, r in g.iterrows():
        x_t, x_c = r[("sum", "ad")], r[("sum", "psa")]
        n_t, n_c = r[("count", "ad")], r[("count", "psa")]
        if not (n_t > 0 and n_c > 0):  # also false for NaN: segment seen in one arm only
            continue
        rows.append({by: seg, "n_ad": int(n_t), "n_psa": int(n_c), "conv_psa": int(x_c), **lift(x_t, n_t, x_c, n_c)})
    out = pd.DataFrame(rows).set_index(by)
    from statsmodels.stats.multitest import multipletests
    out["p_holm"] = multipletests(out["p"].fillna(1), method="holm")[1]
    return out


def heterogeneity(seg):
    """Cochran's Q: do absolute lifts differ across segments more than noise would explain?"""
    v = seg.rate_ad * (1 - seg.rate_ad) / seg.n_ad + seg.rate_psa * (1 - seg.rate_psa) / seg.n_psa
    w = 1 / v
    q = (w * (seg["diff"] - (w * seg["diff"]).sum() / w.sum()) ** 2).sum()
    return q, len(seg) - 1, stats.chi2.sf(q, len(seg) - 1)


def wilson(x, n):
    return proportion_confint(x, n, method="wilson")
