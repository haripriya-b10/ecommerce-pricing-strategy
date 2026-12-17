# E-commerce discount strategy (Amazon India)

**Client question:** how can we cut the discount budget without losing sales?

## Suggested discount ceiling per category
| Category | Ceiling |
|---|---|
| Car&Motorbike | Not enough data |
| Computers&Accessories | 40% |
| Electronics | 20% |
| Health&PersonalCare | Not enough data |
| Home&Kitchen | 20% |
| HomeImprovement | Not enough data |
| MusicalInstruments | Not enough data |
| OfficeProducts | Not enough data |
| Toys&Games | Not enough data |

## Findings
- 1348 unique products analysed.
- Highest median demand proxy overall: the 20-40% discount band.
- Correlation between discount and rating: -0.16.
- 73 products are over-discounted (above 60% off, below category median rating_count, rating under 4).

## Limits
rating_count is **not** sales. The data is one snapshot and observational, so it cannot show that discounts cause demand. Ceilings are hypotheses to A/B test.

## Run it
Download `amazon.csv` from [Kaggle](https://www.kaggle.com/datasets/karkavelrajaj/amazon-sales-dataset) into `data/`, then:

    pip install -r requirements.txt
    jupyter nbconvert --to notebook --execute --inplace notebooks/analysis.ipynb
    python build_dashboard.py

Dashboard: `docs/index.html`
