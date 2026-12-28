# Ad Campaign Lift: Measuring What an Ad Campaign Actually Caused

An A/B test analysis of an online ad campaign against a public service announcement (PSA) control group. It answers three questions a marketing team asks after a campaign: **did the ads work, how much of the result did they cause, and where should the next dollar go?**

![Conversion and lift](figures/01_conversion_and_lift.png)

## Headline results

| Metric | Result |
|---|---|
| Ad group conversion | **2.55%** (564,577 users) |
| PSA control conversion | **1.79%** (23,524 users) |
| Absolute lift | **+0.77 percentage points** (95% CI 0.59 to 0.94) |
| Relative lift | **+43%** (95% CI 30% to 58%) |
| Significance | z = 7.37, p < 0.0001; bootstrap agrees |
| Incremental conversions | **~4,340** of 14,423 ad-group conversions (about 30%) |

**What it means:** the campaign works, but only about 30% of the conversions in the ad group were caused by the ads. The rest would have happened anyway. Judging spend on total conversions would overstate the campaign's return by more than three times, so the right budget metric is **cost per incremental conversion**, about 3.3x the naive cost per conversion.

## Recommendation

1. **Keep the campaign**, and budget against incremental conversions, not attributed ones.
2. **Run a frequency test.** Users who saw 20 or fewer ads (two thirds of the audience) show no measurable lift; the lift is concentrated among users who saw 21 to 200 ads. A test that raises frequency for light users would show whether more impressions create lift or whether budget should move to audiences that respond.
3. **Test early-week scheduling.** Users whose peak exposure fell Monday through Wednesday show the largest lift. Treat this as a lead for a test, not a finding to act on directly.
4. **Use a larger holdout next time.** The 4% control was enough for the headline but thin for segments; a 10% holdout would tighten segment estimates at a small cost in reach.

![Lift by exposure](figures/02_lift_by_exposure.png)

## Slide decks

- [What happened](slides/what-happened.pdf): the question, the data, the results and the recommendation, in plain language (7 slides).
- [How I analyzed it](slides/how-i-analyzed-it.pdf): the data checks, tests, power check, segment cuts and caveats, step by step (8 slides).

## What the analysis covers

- **Data checks:** schema, missing values, duplicate users, value ranges, and balance between groups on exposure, peak day and peak hour.
- **Lift and significance:** two-proportion z-test, chi-square cross-check, Newcombe interval for the difference, log interval for the ratio, and a 10,000-draw bootstrap.
- **Power:** achieved power, minimum detectable effect for this design, and the sample size a 50/50 vs. 96/4 split would need.
- **Business translation:** incremental conversions with a confidence interval and a break-even rule for spend.
- **Segments:** lift by exposure band, peak day and time of day, with Holm correction for multiple comparisons, plus a logistic regression that holds exposure and timing fixed (odds ratio 1.48, 95% CI 1.33 to 1.64).

![Lift by day and time](figures/03_lift_by_day_and_time.png)

## Limitations

- No cost, revenue or pre-period data, so ROI and balance on prior behavior can't be checked directly.
- Exposure isn't randomized within the ad group: heavier users see more ads and convert more in both groups, so exposure-band results describe audiences rather than a dose effect.
- Day and hour fields record each user's peak exposure, not when they converted.

## Run it yourself

```bash
pip install -r requirements.txt
python scripts/download_data.py
jupyter notebook notebooks/ad_campaign_lift.ipynb
```

`scripts/download_data.py` uses the Kaggle API if you have it set up, and otherwise downloads a public copy of the same file. The raw data isn't committed to this repository.

## Data

[Marketing A/B Testing](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing) by Favio Vázquez on Kaggle: 588,101 users with test group (`ad` or `psa`), conversion, total ads seen, and the day and hour of peak exposure.

## Repository layout

```
notebooks/ad_campaign_lift.ipynb   full analysis, executed with outputs
scripts/download_data.py           fetches the dataset into data/raw/
figures/                           charts used in this README
slides/                            slide decks (PDF)
requirements.txt                   Python dependencies
```

## Tools

Python, pandas, NumPy, SciPy, statsmodels, matplotlib, Jupyter.
