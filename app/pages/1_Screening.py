# Path helps to write the place of a file or folder in a way that works on every computer.
from pathlib import Path

# joblib saves Python objects to a file and loads them again. Here it loads the saved models.
import joblib
# matplotlib draws charts. We call it "plt" for short.
import matplotlib.pyplot as plt
# pandas works with tables of data. We call it "pd" for short. A table in pandas is called a DataFrame.
import pandas as pd
# shap is the library that explains the output of a model. It shows which answers pushed it up or down.
import shap
# streamlit builds the web page from this file. We call it "st" for short.
import streamlit as st

# From our own file questions.py, take the settings of the age groups and the two helper functions.
from questions import GROUPS, question_list, score_answer

# set_page_config sets the basic settings of the page. page_title is the text on the browser tab.
# layout="centered" keeps everything in a narrow middle column.
st.set_page_config(page_title="Screening", layout="centered")

# folder with the saved models, one file for each age group
# __file__ is this file. parents[1] goes up two steps, to the folder of the app. "models" is inside it.
MODELS = Path(__file__).parents[1] / "models"

# names shown in the chart for the personal details
# The model uses short column names. This dictionary gives a friendly name for each one.
# Example: the column "male" is shown as "Sex (male)" in the chart.
LABELS = {"age": "Age", "male": "Sex (male)", "jaundice": "Born with jaundice",
          "family_asd": "Family member with autism"}


# st.cache_resource loads the model one time only and keeps it in memory, so the page is fast after
# the first visit. The line with @ puts this behaviour on the function below it.
# load_bundle gives back the saved "bundle" (the model and what belongs to it) of one age group.
@st.cache_resource
def load_bundle(group):
    # joblib.load reads a saved file and gives back the Python object inside it.
    # Example: for "adult" it opens adult.joblib. The file holds a dictionary with the trained model,
    # the names of its input columns, the model name and a few rows of training data.
    return joblib.load(MODELS / f"{group}.joblib")


# SHAP = SHapley Additive exPlanations. It tells how much each answer moved the model's number.
# Example: the model says 80%, the average is 50%, and Q1 gets +10% of that difference
# The function explain gives back one number for each input of this person.
# A number above 0 pushed the model output up. A number below 0 pushed it down.
def explain(bundle, row):
    # the names of the input columns, in the order the model expects them. Example: "A1" to "A10", then "age"
    features = bundle["features"]
    # the trained model itself (an EBM or a Logistic Regression, depending on the age group)
    model = bundle["model"]

    # A small helper function for SHAP. SHAP gives it rows of numbers and wants the model output back.
    def predict(data):
        # First put the numbers into a DataFrame (a table with named columns). The model wants the names.
        # predict_proba gives two numbers for each row, both between 0 and 1: one for "no" and one for "yes".
        # [:, 1] keeps the "yes" number of every row.
        # Example: 0.92 means the model is quite sure the answers belong to the group above the cut-off.
        return model.predict_proba(pd.DataFrame(data, columns=features))[:, 1]

    # background = a few rows of training data that SHAP compares this person with
    # shap.Explainer builds the tool that works out the push of each answer.
    # seed=42 fixes the random numbers, so the same answers always give the same chart.
    explainer = shap.Explainer(predict, bundle["background"], seed=42)
    # explainer(row) works out the SHAP values for this person. .values[0] takes the numbers of the first
    # (and only) row. pd.Series puts a name next to each number. Example: A1 -> 0.10, age -> -0.02.
    return pd.Series(explainer(row).values[0], index=features)


# st.title shows the main heading at the top of the page.
st.title("Screening")

# st.selectbox shows a drop-down list, and the user picks one item from it.
# list(GROUPS) gives the four short names: "toddler", "child", "adolescent", "adult".
# format_func changes what the user sees. "lambda g: ..." is a very small function without a name.
# Example: the short name "adult" is shown as "Adult (18+ years)".
group = st.selectbox("Who is being screened?", list(GROUPS), format_func=lambda g: GROUPS[g]["label"])
# questionnaire name, age range and cut-off for the chosen group
info = GROUPS[group]
# the ten questions of this group, each one with its list of possible answers
questions = question_list(group)

# st.caption shows small grey text. The f before the quote mark lets us put a value into the text with { }.
# Example: {info['questionnaire']} becomes "AQ-10 Adult".
st.caption(f"Questionnaire: {info['questionnaire']}. Please answer every question. "
           "There are no right or wrong answers. Pick the answer that fits best.")

# a form, so the page only runs the model after the button is pressed
# st.form puts the inputs into one group. Without a form, Streamlit runs the whole page again after
# every click. With a form it waits for the button. "with" puts the next lines inside the form.
with st.form("screening"):
    # an empty list. The chosen answer of each question is added to it
    answers = []
    # Go through the questions one by one. enumerate also gives a counter, and start=1 makes it begin at 1.
    # Example: in the first round i is 1, text is the first question and options is its list of answers.
    for i, (text, options) in enumerate(questions, start=1):
        # index=None: no answer is chosen at the start
        # st.radio shows a question with options, and the user picks one. Example: "Always", "Usually",
        # "Sometimes", "Rarely", "Never". append adds the chosen answer to the end of the list.
        # key gives every question its own name, like "adult_q1". Streamlit keeps the answer under this name
        # in st.session_state. st.session_state keeps values while the page runs again.
        # Example: the answers stay when the page reloads, and the groups do not get mixed up.
        answers.append(st.radio(f"**{i}.** {text}", options, index=None, key=f"{group}_q{i}"))

    # st.divider draws a thin line across the page. It separates the questions from the personal details.
    st.divider()
    # small grey text that says why the personal details are asked
    st.caption("A few personal details. The model was trained with them, so it needs them too. "
               "They do not change the questionnaire score.")
    # Take the lowest and the highest allowed age out of the pair. Example: (4, 11) gives low = 4, high = 11.
    low, high = info["age_range"]
    # st.number_input shows a box for a number with + and - buttons. The age cannot go below min_value
    # or above max_value. value=low is the number shown at the start. step=1 means whole numbers only.
    age = st.number_input(f"Age ({info['age_unit']})", min_value=low, max_value=high, value=low, step=1)
    # Ask for the sex. horizontal=True puts the options next to each other in one row.
    sex = st.radio("Sex", ["Female", "Male"], horizontal=True)
    # Ask about jaundice. help adds a small "?" sign. The help text is shown when the mouse is on it.
    jaundice = st.radio("Born with jaundice?", ["No", "Yes"], horizontal=True,
                        help="Jaundice is yellow skin in the first days after birth. It is common in newborn babies.")
    # ask if a close family member has autism
    family = st.radio("Does an immediate family member have autism?", ["No", "Yes"], horizontal=True)

    # st.form_submit_button shows the button of the form. It gives True only right after a click,
    # and False at all other times. type="primary" gives the button the main colour, so it is easy to see.
    submitted = st.form_submit_button("Get result", type="primary")

# nothing below runs until the button is pressed
# "not submitted" is True when the button has not been pressed yet
if not submitted:
    # st.stop ends the run of the page here. Nothing below this line is shown.
    st.stop()

# every question must be answered
# None means "nothing". An unanswered question gives None. "in" checks if the list has a None in it.
if None in answers:
    # Make a list with the numbers of the unanswered questions, as text. Example: ["3", "7"].
    missing = [str(i) for i, a in enumerate(answers, start=1) if a is None]
    # st.error shows the text in a red box. join puts ", " between the numbers. Example: "3, 7".
    st.error(f"Please answer question(s) {', '.join(missing)}.")
    # stop here, so the user can answer the missing questions first
    st.stop()

# load the saved model of this group (from the file the first time, from memory after that)
bundle = load_bundle(group)
# change each answer into 1 (points towards traits) or 0
# Example for an adult: "Slightly agree" on question 1 gives 1. The result is a list of ten 0s and 1s.
scored = [score_answer(group, i, a) for i, a in enumerate(answers, start=1)]
# one row with the same columns, in the same order, as the training data
# A DataFrame is a table with named columns. This one has a single row: the ten points, then the age,
# then three details as 1 or 0. Example: int(sex == "Male") is 1 for "Male" and 0 for "Female".
row = pd.DataFrame([scored + [age, int(sex == "Male"), int(jaundice == "Yes"), int(family == "Yes")]],
                   columns=bundle["features"])

# the model gives two numbers (no, yes). We take the second one
# predict_proba gives the model output between 0 and 1. [0, 1] means first row, second number ("yes").
# Example: 0.92 means the model is quite sure the answers belong to the group above the cut-off.
prob = bundle["model"].predict_proba(row)[0, 1]
# The questionnaire score: add up the ten points. Example: seven 1s and three 0s give a score of 7.
total = sum(scored)
# the standard rule: a score higher than the cut-off
# cut-off: the score where the result changes. Example: for adults the cut-off is 6, so a score of 7
# gives True (above) and a score of 6 gives False (not above).
above = total > info["cutoff"]

# the questionnaire score is the main result
# st.header shows the heading of a section.
st.header("Result")
# st.columns(2) cuts the page into two columns that stand next to each other.
col1, col2 = st.columns(2)
# metric shows a value as a big number with a small label above it. Left column: the score, like "7 / 10".
col1.metric(f"{info['questionnaire']} score", f"{total} / 10")
# right column: the cut-off as a big text, like "above 6"
col2.metric("Cut-off", f"above {info['cutoff']}")
# small grey text that explains how the score is counted
st.caption("The score is the number of answers that point towards autistic traits. "
           f"Each such answer is 1 point. A score above {info['cutoff']} means a full assessment may be useful.")

# if the score is above the cut-off
if above:
    # st.error shows a red box. It says the answers show signs of autistic traits and that it would be
    # worth talking to a health professional.
    st.error(f"The score is **{total}**, which is above the cut-off of {info['cutoff']}. The answers show "
             "**signs of autistic traits**. It would be worth talking to a health professional about a full assessment.")
# if the score is not above the cut-off
else:
    # st.success shows a green box. It says there are no clear signs, but concerns should still be discussed.
    st.success(f"The score is **{total}**, which is not above the cut-off of {info['cutoff']}. The answers do "
               "**not** show clear signs of autistic traits. If you still have concerns, please talk to a "
               "health professional. Screening tools can miss things.")

# the model comes second
# a smaller heading for the part about the model
st.subheader("What the model says")
# Show the model output as a big number. ":.0%" writes it as a percentage. Example: 0.92 becomes "92%".
st.metric("Model output", f"{prob:.0%}")
# Explain in words what the model's number means, and that it is not the chance of having autism.
# bundle['model_name'] is the name of the model. Example: "EBM".
st.markdown(
    f"The model ({bundle['model_name']}) has learned from past screening records. Its number shows how sure "
    "the model is that these answers belong to the group *above the cut-off*. Close to 100% means "
    "\"very sure it is above\", close to 0% means \"very sure it is not\".\n\n"
    "**It is not the chance that the person has autism.** With all ten answers the model normally "
    "agrees with the score. It is shown here to demonstrate how such a model can explain itself."
)
# 50% or more counts as "above" for the model
# "!=" means "is not equal to". Example: the model says 40% (not above) but the score is 7 (above).
# Then the two sides are different and the warning is shown.
if (prob >= 0.5) != above:
    # st.warning shows a yellow box. It tells the user to go by the score.
    st.warning("Here the model and the score do not agree. The score is the standard result, so please go by the score.")

# explanation
# heading of the part that explains the model output
st.header("Why did the model give this number?")
# tell the user how to read the chart: red bars push up, blue bars push down
st.markdown("Each bar in the chart is one of your answers. A **red** bar pushed the model's number **up**. "
            "A **blue** bar pushed it **down**. A longer bar means a bigger push. "
            "Only the eight answers with the biggest effect are shown.")
# work out the SHAP values: the push of each input on the model output for this person
contrib = explain(bundle, row)
# A1..A10 are shown as Q1..Q10
# Make a dictionary from old names to new names. f[1:] is the name without its first letter,
# so "A3" becomes "Q3". The | sign joins two dictionaries, so the names from LABELS are added.
names = {f: f"Q{f[1:]}" for f in bundle["features"] if f.startswith("A")} | LABELS
# use the new names in the list of pushes
contrib = contrib.rename(index=names)
# the eight biggest effects, the biggest at the top of the chart
# abs() takes away the minus sign, so -0.3 counts as big as 0.3. sort_values puts the biggest first.
# reindex puts the pushes into that order. [:8] keeps the first eight. [::-1] turns the order round,
# because the chart draws the first bar at the bottom.
shown = contrib.reindex(contrib.abs().sort_values(ascending=False).index)[:8][::-1]

# Make an empty chart. fig is the whole picture and ax is the area we draw in.
# figsize is the width and the height of the picture in inches.
fig, ax = plt.subplots(figsize=(6, 3.5))
# barh draws bars that lie flat. Each bar has the name of an answer and the size of its push.
# The colour is red (#d9775f) when the push is above 0, and blue (#6b9ac4) when it is not.
ax.barh(shown.index, shown.values, color=["#d9775f" if v > 0 else "#6b9ac4" for v in shown.values])
# draw a thin black line from top to bottom at 0, between the "up" side and the "down" side
ax.axvline(0, color="black", lw=0.8)
# the text under the chart that says what the bar length means
ax.set_xlabel("push on the model's number (SHAP value)")
# tight_layout fixes the spacing, so no label is cut off at the edge
plt.tight_layout()
# st.pyplot shows the matplotlib chart on the page
st.pyplot(fig)

# up to three answers that raised the number and three that lowered it. Very small effects are left out
# contrib > 0.01 keeps only the pushes up that are bigger than 0.01. They are sorted, biggest first.
# .index gives the names, [:3] keeps the first three, tolist makes a plain list. Example: ["Q5", "Q1"].
up = contrib[contrib > 0.01].sort_values(ascending=False).index[:3].tolist()
# the same for the pushes down: smaller than -0.01, the most negative first
down = contrib[contrib < -0.01].sort_values().index[:3].tolist()
# an empty list for the sentences that describe the chart
text = []
# an empty list counts as False, so this runs only if at least one answer raised the number
if up:
    # add a sentence that names these answers. Example: "... most were Q5, Q1, Q9."
    text.append(f"The answers that **raised** the model's number most were {', '.join(up)}.")
# only if at least one answer lowered the number
if down:
    # add a sentence that names these answers
    text.append(f"The answers that **lowered** it most were {', '.join(down)}.")
# join the sentences with a space between them and show them on the page
st.markdown(" ".join(text))
# small grey text that says what Q1 to Q10 and SHAP mean
st.caption("Q1 to Q10 are the ten questions above. The bar lengths are SHAP values. SHAP (SHapley Additive "
           "exPlanations) is a method that shares out the model's number between the answers.")

# st.expander makes a box that is closed at the start. The user clicks on it to see the scored answers.
with st.expander("Your scored answers"):
    # explain the last column of the table
    st.markdown("\"Counts towards traits\" says if the answer gives 1 point. The score is the number of \"yes\" rows.")
    # st.dataframe shows a table that the user can scroll and sort. Here the table has three columns:
    # the question text, the chosen answer, and "yes" or "no" for the point. The rows are named Q1 to Q10.
    st.dataframe(pd.DataFrame({"question": [t for t, _ in questions], "your answer": answers,
                               "counts towards traits": ["yes" if s else "no" for s in scored]},
                              index=[f"Q{i}" for i in range(1, 11)]))

# st.info shows the text in a blue box. It repeats that this is not a diagnosis and nothing was saved.
st.info("This tool is a research demonstration and a screening aid, **not a diagnosis**. "
        "Nothing you entered has been saved.")
