# 10. Code and notebooks

**Q1. How is the code organised?**
- `notebooks/`: eight Jupyter notebooks, numbered 01 to 08, one for each stage.
- `app/`: the Streamlit web app.
- `data/`: raw files (downloaded by notebook 01) and cleaned files.
- `results/`: tables, figures and saved models.
- `README.md`, `ABOUT.md`, `NOTEBOOKS.md`: how to run it, the background, and a guide to each notebook.

**Q2. What does each notebook do?**
1. `01_download_data`: downloads the six datasets from UCI and Kaggle.
2. `02_understanding_the_data`: looks at the columns and checks how the label was made.
3. `03_preprocessing`: cleans the data and saves it.
4. `04_eda`: charts of class balance, age, scores, answers and correlations.
5. `05_model_training`: trains the six models with cross-validation, runs the cross-source test and saves the chosen models.
6. `06_results`: result tables, PR-AUC, calibration, the baseline, sanity checks, statistical tests and the fairness check.
7. `07_explainability`: compares SHAP, LIME and EBM.
8. `08_harder_settings`: the reduced questionnaire and noisy answers tests.
