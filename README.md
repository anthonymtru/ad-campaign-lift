# Did the ads work? An A/B test of an ad campaign

**The ads raised conversions by 43%, but about 7 in 10 conversions in the ad group would have happened anyway.**

I analyzed an experiment covering 588,101 users to answer a question every advertiser asks: did the campaign cause more conversions, and is it worth the money?

![Conversion by group](charts/1_conversion_by_group.png)

## Slide decks

- [What happened](slides/what-happened.pdf): the question, the data, the results and the recommendation, in plain language (7 slides).
- [How I analyzed it](slides/how-i-analyzed-it.pdf): the data checks, tests, power check, segment cuts and caveats, step by step (8 slides).

## What I found

| | Ad | Control (public service announcement) |
|---|---|---|
| Users | 564,577 | 23,524 |
| Converted | 2.55% | 1.79% |

- **Lift:** 0.77 percentage points (95% CI 0.59 to 0.94), or 43% in relative terms (95% CI 30% to 58%). Chance is a very unlikely explanation (p < 0.001).
- **Extra conversions:** about 4,300 of the ad group's 14,423, or one for every 3,200 ads served.
- **Where the lift is:** users who saw 41 to 200 ads. They were 15% of the ad group but account for about 95% of the extra conversions. There was no clear lift at 40 ads or fewer.

![Conversion and lift by ads seen](charts/3_exposure_curve.png)

Heavy viewers converted more often even when they only saw public service announcements. Without the control group, it would have been easy to credit the ads for all of that.

## What I'd recommend

Keep the campaign running if a conversion is worth more than its break-even value: about $16 at an example price of $5 per 1,000 ads. Before moving budget toward heavier exposure, run a randomized test of frequency caps, starting with a cap of 200 ads per user. Users above that level took 13% of all ads with no detectable lift, though the control group there was too small to rule one out.

## How I did it

- Two-proportion z-test, with confidence intervals by formula and by bootstrap
- Power check: the test could reliably detect a lift of 0.26 points, a third of the one observed
- Lift by ads seen, day and hour, adjusted for testing many segments
- Lift recalculated within matching levels of ads seen, day and time of day: 0.76 points, almost unchanged

## What could be wrong

The file can't confirm that users were randomly assigned. About 90,000 user ids are also missing from the ad group's range. If all of those were real users who didn't convert, the lift falls to 0.42 points, which is still clearly above zero. The number of ads seen wasn't randomized either, so the exposure pattern is a lead to test, not proof.

## Run it

```bash
pip install -r requirements.txt
python scripts/download_data.py
jupyter notebook ad_campaign_lift.ipynb
```

The download script uses the Kaggle API if you have it set up. Otherwise it gets a public copy of the same file. The data isn't stored in this repository.

## What's in here

```
ad_campaign_lift.ipynb     full analysis, with outputs
src/lift.py                statistics helpers the notebook uses
scripts/download_data.py   downloads the dataset into data/raw/
charts/                    charts from the notebook
slides/                    slide decks (PDF)
```

**Data:** [Marketing A/B Testing](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing) by Favio Vázquez on Kaggle.

**Tools:** Python, pandas, NumPy, SciPy, statsmodels, matplotlib, Jupyter.
