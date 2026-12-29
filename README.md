# Netflix Content Analysis

Data science internship tasks (Auspify Technologies) by Mohit Kunjadiya.

| Folder | Task | Main result |
|---|---|---|
| Task1_Data_Cleaning | Cleaning and preprocessing | 8,787 titles after removing 3 repeated records |
| Task2_EDA | Exploratory analysis | 69.7% movies, 30.3% TV shows |
| Task3_Recommender | Content-based recommendations | Genre overlap 0.72 vs 0.10 for random picks (genre is also an input) |
| Task4_Trend_Prediction | Release-year forecasting | Last-value baseline beat the trend models |
| Task5_Classification | Movie or TV Show | 79.1% test accuracy vs 69.7% baseline; 44% TV show recall |
| Task6_Dashboard | Interactive dashboard and report | `dashboard.html`, `report.md` |

## Run
1. `pip install -r requirements.txt`
2. `jupyter notebook`, then open a task folder and choose "Run All".
3. For the dashboard, open `Task6_Dashboard/dashboard.html` in a browser. To rebuild it, run `python build_dashboard.py` inside that folder.

## Limitations
The data is a single snapshot with titles added up to 25 September 2021. It has no descriptions, viewing figures or revenue.

## Contact
- GitHub: github.com/mohitkunjadiya64-bit
- LinkedIn: linkedin.com/in/mohit-kunjadiya-81b94835a
