# Checks on the data, the saved results and the web app.
# Run from the main folder of the project:  python tests/test_checks.py
import sys
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / "app"))
from questions import score_answer

PROCESSED = ROOT / "data" / "processed"
TABLES = ROOT / "results" / "tables"

GROUPS = ["toddler", "child", "adolescent", "adult"]
QUESTIONS = [f"A{i}" for i in range(1, 11)]
CUTOFF = {"toddler": 3, "child": 6, "adolescent": 6, "adult": 6}
AGE_RANGE = {"toddler": (12, 36), "child": (4, 11), "adolescent": (12, 16), "adult": (17, 100)}


# T1: the label is the questionnaire score compared with the cut-off, in every record
def test_label_rule():
    for g in GROUPS:
        df = pd.read_csv(PROCESSED / f"{g}.csv")
        rule = (df[QUESTIONS].sum(axis=1) > CUTOFF[g]).astype(int)
        assert (rule == df["asd"]).all(), g


# T2: no copied records and no age outside the range are left after cleaning
def test_cleaning():
    for g in GROUPS:
        df = pd.read_csv(PROCESSED / f"{g}.csv")
        low, high = AGE_RANGE[g]
        assert not df.duplicated().any(), g
        assert df["age"].between(low, high).all(), g


# T3: the total score and ethnicity are never given to a model
def test_model_inputs():
    for g in GROUPS:
        bundle = joblib.load(ROOT / "app" / "models" / f"{g}.joblib")
        assert "score" not in bundle["features"] and "ethnicity" not in bundle["features"], g


# T4: every record is tested exactly once in each of the 3 repeats, with and without SMOTENC
def test_folds():
    for name in ["cv_predictions.csv", "cv_predictions_no_smotenc.csv"]:
        preds = pd.read_csv(TABLES / name)
        for g in GROUPS:
            n = len(pd.read_csv(PROCESSED / f"{g}.csv"))
            part = preds[(preds.group == g) & (preds.model == "EBM")]
            counts = part.groupby("repeat")["row"].nunique()
            assert len(counts) == 3 and (counts == n).all(), (name, g)


# T5: the saved tables agree with the numbers in the report
def test_reported_numbers():
    cv = pd.read_csv(TABLES / "cv_folds.csv")
    auc = cv.groupby(["group", "model"])["roc_auc"].mean()
    assert round(auc["toddler", "EBM"], 3) == 1.000
    assert round(auc["adolescent", "TabPFN"], 3) == 0.990
    errors = pd.read_csv(TABLES / "errors.csv", index_col=["group", "model"])
    for g in ["toddler", "child", "adult"]:
        assert errors.loc[(g, "EBM"), "fp"] == 0 and errors.loc[(g, "EBM"), "fn"] == 0, g


# T6: with the same starting point, the EBM and SHAP rankings are the same
def test_ebm_equals_shap():
    agreement = pd.read_csv(TABLES / "explanation_agreement.csv")
    same = agreement[agreement.pair == "EBM vs SHAP"]
    assert (same["spearman"] > 0.999).all() and (same["top-5 overlap"] == 5).all()


# T7: the app gives the right point for an answer
def test_app_scoring():
    assert score_answer("adult", 1, "Slightly agree") == 1
    assert score_answer("adult", 1, "Definitely disagree") == 0
    assert score_answer("toddler", 10, "Many times a day") == 1
    assert score_answer("toddler", 1, "Always") == 0


# T8: the saved models load and give a sensible number
def test_models_predict():
    for g in GROUPS:
        bundle = joblib.load(ROOT / "app" / "models" / f"{g}.joblib")
        person = bundle["background"].iloc[[0]].copy()
        person[QUESTIONS] = 1
        high = bundle["model"].predict_proba(person)[0, 1]
        person[QUESTIONS] = 0
        low = bundle["model"].predict_proba(person)[0, 1]
        # ten answers of 1 must give a high number, ten answers of 0 a low number
        assert high > 0.5 > low, g


# T9: every page of the web app opens without an error
def test_app_pages():
    from streamlit.testing.v1 import AppTest
    for page in ["Home.py", "pages/1_Screening.py", "pages/2_Model_Performance.py", "pages/3_About.py"]:
        app = AppTest.from_file(str(ROOT / "app" / page), default_timeout=180).run()
        assert not app.exception, page


if __name__ == "__main__":
    tests = [value for name, value in list(globals().items()) if name.startswith("test_")]
    failed = 0
    for test in tests:
        try:
            test()
            print("pass ", test.__name__)
        except AssertionError as error:
            failed += 1
            print("FAIL ", test.__name__, error)
    print(f"{len(tests) - failed} of {len(tests)} checks passed")
    sys.exit(1 if failed else 0)
