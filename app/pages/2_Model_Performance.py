from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Model Performance", layout="wide")

# result files made by the notebooks (03, 05, 06, 08 and 09)
DATA = Path(__file__).parents[1] / "data"
GROUPS = ["toddler", "child", "adolescent", "adult"]

# cv_summary.csv has two header rows (metric name, then mean or std)
cv = pd.read_csv(DATA / "cv_summary.csv", header=[0, 1], index_col=[0, 1])
cross = pd.read_csv(DATA / "cross_source.csv")
chosen = pd.read_csv(DATA / "chosen_models.csv", index_col="group")
cleaning = pd.read_csv(DATA / "cleaning_steps.csv", index_col=0)
errors = pd.read_csv(DATA / "errors.csv", index_col=["group", "model"])
smotenc = pd.read_csv(DATA / "smotenc_calibration.csv", index_col=["group", "model"])

st.title("Model Performance")
st.markdown("""
This page shows how well the models did when they were tested. Six models were compared for each age group.

**How they were tested.** The data was cut into 5 parts. A model learned from 4 parts and was tested on
the part it had not seen. This was done for every part, and the whole thing was repeated 3 times, so
each model was tested 15 times. This is called *cross-validation*. The total questionnaire score was
not given to the models, only the ten answers and the personal details.
""")

with st.expander("What the numbers mean"):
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

st.subheader("Records in each dataset")
st.markdown("""
The table shows how many records each dataset had, how many were removed in cleaning and why. Exact copies
of another record were removed. Records with no age, or with an age outside the range of the questionnaire,
were also removed. No record was removed for any other reason.

The last two datasets were used only for the test on a second source.
""")
st.dataframe(cleaning.rename(index={"toddler_saudi": "toddler (Saudi)", "adult_kaggle": "adult (Kaggle)"}, columns={
    "rows before": "records before", "duplicates": "removed: duplicates", "age missing": "removed: no age",
    "age out of range": "removed: age out of range", "rows after": "records after",
    "ASD traits %": "ASD traits (%)"}), width="stretch")

st.subheader("Model used by this app")
st.markdown("For each age group the app uses the model that did best in the tests above.")
st.dataframe(chosen.round(3), width="stretch")
st.caption("TabPFN was compared in the study but is not deployed, because it needs PyTorch "
           "and large model weights.")

st.subheader("Cross-validation results")
group = st.radio("Age group", GROUPS, horizontal=True)
table = cv.loc[group]
# split the table into the averages and the spreads
means = table.xs("mean", axis=1, level=1)
stds = table.xs("std", axis=1, level=1)
st.markdown("Average over the 15 tests, with the spread after the ± sign.")
st.dataframe((means.round(3).astype(str) + " ± " + stds.round(3).astype(str)), width="stretch")
st.bar_chart(means[["roc_auc", "recall", "f1"]])

st.subheader("Wrong predictions")
st.markdown("""
The table counts the wrong predictions of each model for the age group chosen above. The counts are added
up over the 15 tests, so each record is counted 3 times.

A model with 0 false positives and 0 false negatives made no mistake at all.
""")
# fp = false alarms, fn = missed cases
st.dataframe(errors.loc[group, ["fp", "fn", "tp", "tn"]].rename(columns={
    "fp": "false positives (fp)", "fn": "false negatives (fn)", "tp": "true positives", "tn": "true negatives"}),
    width="stretch")

st.subheader("Does SMOTENC change the results?")
st.markdown("""
SMOTENC makes the two classes the same size in training (50% and 50%). The real share of positive cases is
different, for example 27% for adults and 71% for toddlers. So SMOTENC could change the percentages that a
model gives. To check this, all six models were trained again **without** SMOTENC, on the same 15 tests.

The table shows the Brier score and the ECE for the age group chosen above, with and without SMOTENC.
The numbers are almost the same. So the differences between the models do not come from SMOTENC.
""")
st.dataframe(smotenc.loc[group, ["brier with", "brier without", "ece with", "ece without"]].round(3).rename(columns={
    "brier with": "Brier, with SMOTENC", "brier without": "Brier, without SMOTENC",
    "ece with": "ECE, with SMOTENC", "ece without": "ECE, without SMOTENC"}), width="stretch")

st.subheader("Trained on one source, tested on another")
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
st.dataframe(cross.pivot_table(index=["train", "test"], columns="model", values="roc_auc", sort=False).round(3),
             width="stretch")

st.info("Why are so many numbers close to 1.0? In the main datasets the label was made by the questionnaire's "
        "own scoring rule (score above the cut-off). A model only has to learn to add up the answers, so "
        "very high results are expected. See **About** for what this means.")

st.subheader("Harder settings: fewer questions and noisy answers")
st.markdown("""
With all ten answers a model can simply learn the scoring rule, so the results above do not show which
model is really better. Two harder tests were added:

* **Fewer questions.** The model gets only the 4, 6 or 8 most useful questions and must still predict the
  result of the full questionnaire.
* **Noisy answers.** 5%, 10% or 20% of the answers are changed at random before testing (a 0 becomes a 1,
  or a 1 becomes a 0). This is like a parent who misreads a question.

The tables show the average over 10 tests.
""")
harder = pd.read_csv(DATA / "harder_settings.csv")
metric = st.radio("Metric", ["roc_auc", "recall"], horizontal=True, format_func=lambda m: {"roc_auc": "ROC-AUC", "recall": "Recall"}[m])
col1, col2 = st.columns(2)
with col1:
    st.markdown("**Questions available**")
    # results for the chosen age group only
    q = harder[(harder.setting == "questions") & (harder.group == group)]
    st.dataframe(q.pivot(index="model", columns="value", values=metric).rename(columns=int), width="stretch")
with col2:
    st.markdown("**Share of answers changed**")
    n = harder[(harder.setting == "noise") & (harder.group == group)]
    st.dataframe(n.pivot(index="model", columns="value", values=metric), width="stretch")
