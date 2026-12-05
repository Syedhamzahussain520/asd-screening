# Checks on the data, the saved results and the web app.
# Run from the main folder of the project:  python tests/test_checks.py
# sys gives access to Python itself. Here it is used to add a folder for imports and to end the program.
import sys
# Path helps to write the place of a file or folder in a way that works on every computer.
from pathlib import Path

# joblib saves Python objects to a file and loads them again. Here it loads the saved models.
import joblib
# pandas works with tables of data. We call it "pd" for short. A table in pandas is called a DataFrame.
import pandas as pd

# ROOT is the main folder of the project. __file__ is this file, and parents[1] goes up two steps.
ROOT = Path(__file__).parents[1]
# Add the folder of the app to the places where Python looks for files to import.
# insert(0, ...) puts it at the front of the list, so it is looked at first.
sys.path.insert(0, str(ROOT / "app"))
# take the scoring function of the app, so that it can be checked here
from questions import score_answer

# the folder with the cleaned data, one CSV file for each age group
PROCESSED = ROOT / "data" / "processed"
# the folder with the saved result tables
TABLES = ROOT / "results" / "tables"

# the short names of the four age groups
GROUPS = ["toddler", "child", "adolescent", "adult"]
# The names of the ten answer columns: "A1", "A2", ... "A10". range(1, 11) counts from 1 to 10.
QUESTIONS = [f"A{i}" for i in range(1, 11)]
# cut-off: the score where the result changes. Example: for adults the cut-off is 6, so a score
# of 7 or more is labelled "ASD traits".
CUTOFF = {"toddler": 3, "child": 6, "adolescent": 6, "adult": 6}
# the lowest and the highest allowed age for each group (months for toddlers, years for the others)
AGE_RANGE = {"toddler": (12, 36), "child": (4, 11), "adolescent": (12, 16), "adult": (17, 100)}


# T1: the label is the questionnaire score compared with the cut-off, in every record
def test_label_rule():
    # do the same check for each of the four age groups
    for g in GROUPS:
        # pd.read_csv reads a CSV file (a text file with a table in it) and gives back a DataFrame
        df = pd.read_csv(PROCESSED / f"{g}.csv")
        # Work out the label again from the rule. sum(axis=1) adds the ten answers of each row (the score).
        # "> CUTOFF[g]" gives True or False for each row. astype(int) changes True to 1 and False to 0.
        rule = (df[QUESTIONS].sum(axis=1) > CUTOFF[g]).astype(int)
        # assert checks that something is true. If it is not true, the check stops with an AssertionError.
        # Example: "assert 2 + 2 == 4" passes and nothing happens. .all() means "true in every row".
        # The g after the comma is shown when the check fails, so we see which age group has the problem.
        assert (rule == df["asd"]).all(), g


# T2: no copied records and no age outside the range are left after cleaning
def test_cleaning():
    # do the same check for each of the four age groups
    for g in GROUPS:
        # read the cleaned data of this group
        df = pd.read_csv(PROCESSED / f"{g}.csv")
        # take the lowest and the highest allowed age out of the pair. Example: (4, 11) gives low = 4, high = 11
        low, high = AGE_RANGE[g]
        # duplicated() marks every row that is an exact copy of an earlier row. any() is True if there is
        # at least one. So "not ... any()" means: there is no copy at all.
        assert not df.duplicated().any(), g
        # between(low, high) is True when the age is inside the range (both ends count). All rows must be True.
        assert df["age"].between(low, high).all(), g


# T3: the total score and ethnicity are never given to a model
def test_model_inputs():
    # do the same check for each of the four age groups
    for g in GROUPS:
        # joblib.load reads a saved file and gives back the Python object inside it. Here it is a dictionary
        # with the trained model, the names of its input columns and a few rows of training data.
        bundle = joblib.load(ROOT / "app" / "models" / f"{g}.joblib")
        # "features" is the list of input columns of the model. Neither "score" nor "ethnicity" may be in it.
        assert "score" not in bundle["features"] and "ethnicity" not in bundle["features"], g


# T4: every record is tested exactly once in each of the 3 repeats, with and without SMOTENC
def test_folds():
    # two files with the saved predictions: one made with SMOTENC and one made without it
    for name in ["cv_predictions.csv", "cv_predictions_no_smotenc.csv"]:
        # read the predictions
        preds = pd.read_csv(TABLES / name)
        # check each age group in this file
        for g in GROUPS:
            # len gives the number of rows, so n is the number of records of this group
            n = len(pd.read_csv(PROCESSED / f"{g}.csv"))
            # Keep only the rows of this group and of the EBM model. & means "and".
            part = preds[(preds.group == g) & (preds.model == "EBM")]
            # groupby puts the rows with the same repeat number together. nunique counts how many different
            # records were tested in each repeat. Example: repeat 1 -> 704, repeat 2 -> 704, repeat 3 -> 704.
            counts = part.groupby("repeat")["row"].nunique()
            # There must be 3 repeats, and in each repeat the count must be the same as the number of records.
            assert len(counts) == 3 and (counts == n).all(), (name, g)


# T5: the saved tables agree with the numbers in the report
def test_reported_numbers():
    # read the table with one row for every single test (every fold) of the cross-validation
    cv = pd.read_csv(TABLES / "cv_folds.csv")
    # the average ROC-AUC for each pair of age group and model
    auc = cv.groupby(["group", "model"])["roc_auc"].mean()
    # the report says 1.000 for the EBM on toddlers. round(..., 3) keeps three digits after the point
    assert round(auc["toddler", "EBM"], 3) == 1.000
    # the report says 0.990 for TabPFN on adolescents
    assert round(auc["adolescent", "TabPFN"], 3) == 0.990
    # read the counts of wrong predictions. Each row is named by its age group and its model
    errors = pd.read_csv(TABLES / "errors.csv", index_col=["group", "model"])
    # the three age groups where the report says the EBM made no mistake
    for g in ["toddler", "child", "adult"]:
        # fp = false positives (false alarms), fn = false negatives (missed cases). Both must be 0 here.
        assert errors.loc[(g, "EBM"), "fp"] == 0 and errors.loc[(g, "EBM"), "fn"] == 0, g


# T6: with the same starting point, the EBM and SHAP rankings are the same
def test_ebm_equals_shap():
    # read the table that compares the explanations of different methods
    agreement = pd.read_csv(TABLES / "explanation_agreement.csv")
    # keep only the rows that compare the EBM's own scores with the SHAP values
    same = agreement[agreement.pair == "EBM vs SHAP"]
    # spearman is a number that says how alike two rankings are. 1 means exactly the same order.
    # "top-5 overlap" counts how many of the five most important answers are the same in both.
    assert (same["spearman"] > 0.999).all() and (same["top-5 overlap"] == 5).all()


# T7: the app gives the right point for an answer
def test_app_scoring():
    # adult question 1 is an "agree" question, so "Slightly agree" must give 1 point
    assert score_answer("adult", 1, "Slightly agree") == 1
    # and "Definitely disagree" must give 0 points
    assert score_answer("adult", 1, "Definitely disagree") == 0
    # toddler question 10: the first three answers give 1 point, so "Many times a day" must give 1
    assert score_answer("toddler", 10, "Many times a day") == 1
    # toddler question 1: only the last three answers give 1 point, so "Always" must give 0
    assert score_answer("toddler", 1, "Always") == 0


# T8: the saved models load and give a sensible number
def test_models_predict():
    # do the same check for each of the four age groups
    for g in GROUPS:
        # load the saved model of this group
        bundle = joblib.load(ROOT / "app" / "models" / f"{g}.joblib")
        # Take one saved training row as an example person. iloc[[0]] takes the first row and keeps it
        # as a table. copy() makes our own copy, so the saved rows are not changed.
        person = bundle["background"].iloc[[0]].copy()
        # set all ten answers of this person to 1 (every answer points towards traits)
        person[QUESTIONS] = 1
        # predict_proba gives the model output between 0 and 1. [0, 1] means first row, second number ("yes").
        # Example: 0.92 means the model is quite sure the answers belong to the group above the cut-off.
        high = bundle["model"].predict_proba(person)[0, 1]
        # now set all ten answers to 0 (no answer points towards traits)
        person[QUESTIONS] = 0
        # ask the model again for this second person
        low = bundle["model"].predict_proba(person)[0, 1]
        # ten answers of 1 must give a high number, ten answers of 0 a low number
        # "high > 0.5 > low" checks two things at once: high is above 0.5, and low is below 0.5.
        assert high > 0.5 > low, g


# T9: every page of the web app opens without an error
def test_app_pages():
    # AppTest runs a Streamlit page inside Python, without a browser. Example:
    # AppTest.from_file("Home.py").run() opens the home page like a user would. It is imported here,
    # inside the function, because only this check needs it.
    from streamlit.testing.v1 import AppTest
    # the four pages of the app
    for page in ["Home.py", "pages/1_Screening.py", "pages/2_Model_Performance.py", "pages/3_About.py"]:
        # Open the page and run it. default_timeout=180 gives the page up to 180 seconds to finish.
        app = AppTest.from_file(str(ROOT / "app" / page), default_timeout=180).run()
        # app.exception holds the errors that the page showed. It must be empty.
        assert not app.exception, page


# This part runs only when the file is started directly, not when another file imports it.
if __name__ == "__main__":
    # globals() is a dictionary of everything that has a name in this file.
    # Here we collect all functions whose name starts with "test_". These are the nine checks.
    tests = [value for name, value in list(globals().items()) if name.startswith("test_")]
    # a counter for the checks that fail
    failed = 0
    # run the checks one after the other
    for test in tests:
        # "try" runs code that may fail. If it fails, Python jumps to the "except" part and does not stop.
        try:
            # run this check
            test()
            # no error came, so print "pass" and the name of the check. __name__ is the name of the function
            print("pass ", test.__name__)
        # this part runs only when an assert in the check was not true
        except AssertionError as error:
            # count one more failed check
            failed += 1
            # print "FAIL", the name of the check and the extra information from the assert
            print("FAIL ", test.__name__, error)
    # print how many checks passed. Example: "9 of 9 checks passed"
    print(f"{len(tests) - failed} of {len(tests)} checks passed")
    # sys.exit ends the program with a number. 0 means all good, 1 means at least one check failed.
    sys.exit(1 if failed else 0)
