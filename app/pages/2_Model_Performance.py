# Path helps to write the place of a file or folder in a way that works on every computer.
from pathlib import Path

# pandas works with tables of data. We call it "pd" for short. A table in pandas is called a DataFrame.
import pandas as pd
# streamlit builds the web page from this file. We call it "st" for short.
import streamlit as st

# set_page_config sets the basic settings of the page. page_title is the text on the browser tab.
# layout="wide" uses the full width of the screen, which is good for wide tables.
st.set_page_config(page_title="Model Performance", layout="wide")

# result files made by the notebooks (03, 05, 06, 08 and 09)
# __file__ is this file. parents[1] goes up two steps, to the folder of the app. "data" is inside it.
DATA = Path(__file__).parents[1] / "data"
# the short names of the four age groups
GROUPS = ["toddler", "child", "adolescent", "adult"]

# cv_summary.csv has two header rows (metric name, then mean or std)
# pd.read_csv reads a CSV file (a text file with a table in it) and gives back a DataFrame.
# header=[0, 1] says the first two rows are column names. index_col=[0, 1] uses the first two
# columns as row names. This table holds the cross-validation results of every model.
cv = pd.read_csv(DATA / "cv_summary.csv", header=[0, 1], index_col=[0, 1])
# results of the test where a model is trained on one data source and tested on another
cross = pd.read_csv(DATA / "cross_source.csv")
# the model chosen for each age group. index_col="group" uses the column "group" as row names
chosen = pd.read_csv(DATA / "chosen_models.csv", index_col="group")
# how many records were removed in cleaning. index_col=0 uses the first column as row names
cleaning = pd.read_csv(DATA / "cleaning_steps.csv", index_col=0)
# counts of wrong and right predictions. Each row is named by its age group and its model
errors = pd.read_csv(DATA / "errors.csv", index_col=["group", "model"])
# Brier score and ECE with and without SMOTENC. Each row is named by its age group and its model
smotenc = pd.read_csv(DATA / "smotenc_calibration.csv", index_col=["group", "model"])

# st.title shows the main heading at the top of the page.
st.title("Model Performance")
# st.markdown shows formatted text. Example: **word** is shown in bold and *word* in slanted letters.
# This text explains how the models were tested (cross-validation: 5 parts, repeated 3 times).
st.markdown("""
This page shows how well the models did when they were tested. Six models were compared for each age group.

**How they were tested.** The data was cut into 5 parts. A model learned from 4 parts and was tested on
the part it had not seen. This was done for every part, and the whole thing was repeated 3 times, so
each model was tested 15 times. This is called *cross-validation*. The total questionnaire score was
not given to the models, only the ten answers and the personal details.
""")

# st.expander makes a box that is closed at the start. The user clicks on it to open it and read more.
with st.expander("What the numbers mean"):
    # show the list that explains every measure (accuracy, precision, recall and so on) inside the box
    st.markdown("""
All of these go from 0 to 1. Higher is better, except for the Brier score.

* **accuracy** – share of people the model got right. Example: 95 right out of 100 = 0.95.
* **precision** – of the people the model marked as "ASD traits", how many really were. Example: it marks 10, and 8 are correct = 0.8.
* **recall** – of the people who really had "ASD traits", how many the model found. Example: 10 such people, the model finds 9 = 0.9. In screening this matters most, because a missed case gets no follow-up.
* **f1** – one number that mixes precision and recall. It is only high when both are high.
* **roc_auc** – how well the model puts people with traits above people without. 1.0 is perfect, 0.5 is the same as guessing.
* **brier** – how far the model's percentages are from the truth. **Lower is better**, 0 is perfect.
* **± value** – how much the result changed between the 15 tests. A small value means stable results.

* **ECE** – Expected Calibration Error. The average gap between the model's percentage and what really happens. Example: the model says 80% for ten people and six of them are positive. The gap is 0.20. **Lower is better**, 0 is perfect.
* **false positive (fp)** – the model says "ASD traits", but the questionnaire result is "no". A false alarm.
* **false negative (fn)** – the model says "no", but the questionnaire result is "ASD traits". A missed case.

Other words on this page:

* **SMOTE** – Synthetic Minority Over-sampling Technique. It makes extra, similar records for the smaller class, until both classes have the same number of records. Example: 100 "no" and 40 "yes" records become 100 and 100.
* **SMOTENC** – SMOTE for Nominal and Continuous data. It is SMOTE for yes/no answers. It keeps every answer as 0 or 1. In this project it is used in every round of training, for every age group. It is never used on the test data.
* **EBM** – Explainable Boosting Machine, a model whose reasoning can be read directly.
* **TabPFN** – Tabular Prior-data Fitted Network, a ready-trained model for small tables.
""")

# st.subheader shows a smaller heading. It starts a new part of the page.
st.subheader("Records in each dataset")
# explain what the cleaning table below shows
st.markdown("""
The table shows how many records each dataset had, how many were removed in cleaning and why. Exact copies
of another record were removed. Records with no age, or with an age outside the range of the questionnaire,
were also removed. No record was removed for any other reason.

The last two datasets were used only for the test on a second source.
""")
# st.dataframe shows a table that the user can scroll and sort. rename changes row names (index)
# and column names to clearer ones. width="stretch" makes the table as wide as the page.
# Example: the row "toddler_saudi" is shown as "toddler (Saudi)".
st.dataframe(cleaning.rename(index={"toddler_saudi": "toddler (Saudi)", "adult_kaggle": "adult (Kaggle)"}, columns={
    # in each pair, the old column name is on the left of the colon and the new name is on the right
    "rows before": "records before", "duplicates": "removed: duplicates", "age missing": "removed: no age",
    "age out of range": "removed: age out of range", "rows after": "records after",
    "ASD traits %": "ASD traits (%)"}), width="stretch")

# heading of the part about the chosen models
st.subheader("Model used by this app")
# one sentence that explains the table below
st.markdown("For each age group the app uses the model that did best in the tests above.")
# round(3) keeps three digits after the point. Example: 0.98765 becomes 0.988.
st.dataframe(chosen.round(3), width="stretch")
# st.caption shows small grey text. Here it says why TabPFN is not used in the app.
st.caption("TabPFN was compared in the study but is not deployed, because it needs PyTorch "
           "and large model weights.")

# heading of the part with the cross-validation results
st.subheader("Cross-validation results")
# st.radio shows options, and the user picks one. Here the user picks the age group to look at.
# horizontal=True puts the four options next to each other in one row.
group = st.radio("Age group", GROUPS, horizontal=True)
# .loc picks rows by their name. Example: cv.loc["adult"] keeps only the rows of the adult group.
table = cv.loc[group]
# split the table into the averages and the spreads
# xs takes out the columns that have "mean" in the second header row.
# axis=1 means "look at the columns". level=1 means "the second header row".
means = table.xs("mean", axis=1, level=1)
# The same for "std". std is the standard deviation: how much the results differ between the tests.
stds = table.xs("std", axis=1, level=1)
# one sentence that explains the table below
st.markdown("Average over the 15 tests, with the spread after the ± sign.")
# Make one text for every cell: the average, then the plus-minus sign, then the spread.
# Example: 0.987 and 0.012 are shown together in one cell. astype(str) changes a number into text,
# and + joins the pieces of text together.
st.dataframe((means.round(3).astype(str) + " ± " + stds.round(3).astype(str)), width="stretch")
# st.bar_chart draws a bar chart from a table. Only three measures are shown: roc_auc, recall and f1.
st.bar_chart(means[["roc_auc", "recall", "f1"]])

# heading of the part about wrong predictions
st.subheader("Wrong predictions")
# explain how the wrong predictions are counted
st.markdown("""
The table counts the wrong predictions of each model for the age group chosen above. The counts are added
up over the 15 tests, so each record is counted 3 times.

A model with 0 false positives and 0 false negatives made no mistake at all.
""")
# fp = false alarms, fn = missed cases
# .loc[group, [...]] picks the rows of the chosen age group and the four columns in the list.
# tp = true positives (found cases), tn = true negatives (correct "no"). rename gives clearer names.
st.dataframe(errors.loc[group, ["fp", "fn", "tp", "tn"]].rename(columns={
    "fp": "false positives (fp)", "fn": "false negatives (fn)", "tp": "true positives", "tn": "true negatives"}),
    width="stretch")

# heading of the part about SMOTENC
st.subheader("Does SMOTENC change the results?")
# explain why the models were also trained without SMOTENC, and what the result was
st.markdown("""
SMOTENC makes the two classes the same size in training (50% and 50%). The real share of positive cases is
different, for example 27% for adults and 71% for toddlers. So SMOTENC could change the percentages that a
model gives. To check this, all six models were trained again **without** SMOTENC, on the same 15 tests.

The table shows the Brier score and the ECE for the age group chosen above, with and without SMOTENC.
The numbers are almost the same. So the differences between the models do not come from SMOTENC.
""")
# Show Brier score and ECE for the chosen age group, with and without SMOTENC, with three digits
# after the point. rename gives the columns clearer names.
st.dataframe(smotenc.loc[group, ["brier with", "brier without", "ece with", "ece without"]].round(3).rename(columns={
    "brier with": "Brier, with SMOTENC", "brier without": "Brier, without SMOTENC",
    "ece with": "ECE, with SMOTENC", "ece without": "ECE, without SMOTENC"}), width="stretch")

# heading of the part about the test on a second data source
st.subheader("Trained on one source, tested on another")
# explain the test and why its results must be read with care
st.markdown("""
Here a model learns from one dataset and is tested on a second dataset for the same age group. The numbers
are ROC-AUC (1.0 is perfect).

Toddlers: Thabtah (ASDTests) ↔ Saudi Arabia. Adults: UCI ↔ Kaggle.

Please read these results with care:

* The two toddler datasets use the same scoring rule. A model that has learned the rule on one works on the
  other. So a high number here is expected.
* The Kaggle adult data is **synthetic**. It was made by a computer from the UCI adult data, so it is not a
  really new source. Its labels follow the scoring rule in only about 80% of the records.
""")
# one row for each train and test pair, one column for each model
# pivot_table changes a long table into a wide one. Example: one row is "train = UCI, test = Kaggle".
# There is one column for each model, and the cells hold the ROC-AUC. sort=False keeps the file order.
st.dataframe(cross.pivot_table(index=["train", "test"], columns="model", values="roc_auc", sort=False).round(3),
             width="stretch")

# st.info shows the text in a blue box. It explains why so many numbers are close to 1.0.
st.info("Why are so many numbers close to 1.0? In the main datasets the label was made by the questionnaire's "
        "own scoring rule (score above the cut-off). A model only has to learn to add up the answers, so "
        "very high results are expected. See **About** for what this means.")

# heading of the part about the harder tests
st.subheader("Harder settings: fewer questions and noisy answers")
# explain the two harder tests: fewer questions and noisy answers
st.markdown("""
With all ten answers a model can simply learn the scoring rule, so the results above do not show which
model is really better. Two harder tests were added:

* **Fewer questions.** The model gets only the 4, 6 or 8 most useful questions and must still predict the
  result of the full questionnaire.
* **Noisy answers.** 5%, 10% or 20% of the answers are changed at random before testing (a 0 becomes a 1,
  or a 1 becomes a 0). This is like a parent who misreads a question.

The tables show the average over 10 tests.
""")
# read the results of the harder tests
harder = pd.read_csv(DATA / "harder_settings.csv")
# The user picks the measure to show. format_func changes what the user sees.
# "lambda m: ..." is a very small function without a name. Example: "roc_auc" is shown as "ROC-AUC".
metric = st.radio("Metric", ["roc_auc", "recall"], horizontal=True, format_func=lambda m: {"roc_auc": "ROC-AUC", "recall": "Recall"}[m])
# st.columns(2) cuts the page into two columns that stand next to each other.
col1, col2 = st.columns(2)
# everything inside this "with" goes into the left column
with col1:
    # a small bold heading for the left table
    st.markdown("**Questions available**")
    # results for the chosen age group only
    # The condition in [ ] keeps only the rows where it is true. & means "and".
    # Example: setting is "questions" and group is "adult".
    q = harder[(harder.setting == "questions") & (harder.group == group)]
    # pivot makes one row for each model and one column for each number of questions (4, 6, 8).
    # The cells hold the chosen measure. rename(columns=int) writes the column names as whole numbers.
    st.dataframe(q.pivot(index="model", columns="value", values=metric).rename(columns=int), width="stretch")
# everything inside this "with" goes into the right column
with col2:
    # a small bold heading for the right table
    st.markdown("**Share of answers changed**")
    # keep only the rows of the noise test for the chosen age group
    n = harder[(harder.setting == "noise") & (harder.group == group)]
    # one row for each model and one column for each share of changed answers (5%, 10%, 20%)
    st.dataframe(n.pivot(index="model", columns="value", values=metric), width="stretch")
