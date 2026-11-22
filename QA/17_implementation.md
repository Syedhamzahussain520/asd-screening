# 17. Implementation: what was done in which file

**Q1. Which files make up the web app?**
- `app/Home.py`: the first page.
- `app/pages/1_Screening.py`: the questions, the result and the explanation chart.
- `app/pages/2_Model_Performance.py`: the test results.
- `app/pages/3_About.py`: data, method, limits and privacy.
- `app/questions.py`: the wording and scoring of the questionnaires.
- `app/models/` and `app/data/`: the saved models and result tables that the app reads.

**Q2. How is the app connected to the notebooks?**
Notebook 05 saves the chosen models and summary tables into the `app` folder. The app only reads them. It does not train anything.
