# Netflix catalogue: business insights report

## Objective and data
Describe the catalogue and test simple predictive models. The cleaned data has 8,787 titles added up to 25 September 2021.

## Method
Cleaning (Task 1), exploratory analysis (Task 2), trend forecasting (Task 4), classification (Task 5) and an interactive dashboard.

## Findings
- Movies are 69.7% of titles and TV shows 30.3%.
- Among known countries, the United States has about 38% and India about 12%.
- Yearly additions rose sharply from 2015 to 2019.
- About 46% of titles are rated for adults.
- 67.2% of TV shows have one season. This may include new shows, so it does not by itself show cancellation.

## Predictive models
- Trend: the last-value baseline had the lowest error on 2018-2020 (MAE 64), so trend extrapolation is not reliable here.
- Classification: Random Forest reached 79.1% test accuracy against a 69.7% baseline, with 44% recall for TV shows.

## Recommendations
1. Collect viewing and rating data before content investment decisions.
2. Fill in missing director and country values.
3. Add title descriptions to improve recommendations.
4. Study TV show renewals alongside viewing data.

## Limitations
One snapshot, one country per title, and no information on viewing, revenue or cost.
