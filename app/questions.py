# The questions and how each answer is scored.
# Q-CHAT-10 = Quantitative Checklist for Autism in Toddlers (10 questions).
# AQ-10 = Autism Spectrum Quotient, short form with 10 questions (child, adolescent, adult).
# Both are from Allison, Auyeung & Baron-Cohen (2012).
# Each answer becomes 0 or 1, in the same way as in the ASDTests datasets.

# the four answers of every AQ-10 question
# A list is written with [ ] and keeps its order. Python counts from 0.
# Example: AQ_OPTIONS[0] is "Definitely agree" and AQ_OPTIONS[3] is "Definitely disagree".
AQ_OPTIONS = ["Definitely agree", "Slightly agree", "Slightly disagree", "Definitely disagree"]

# answer lists used by the toddler questions
# FREQUENCY: five answers for the questions that ask how often the child does something.
FREQUENCY = ["Many times a day", "A few times a day", "A few times a week", "Less than once a week", "Never"]
# ALWAYS_NEVER: five answers from "Always" to "Never". Toddler questions 1 and 7 use them.
ALWAYS_NEVER = ["Always", "Usually", "Sometimes", "Rarely", "Never"]

# cutoff: a score higher than this means "ASD traits".
# agree_items: the questions where "agree" gives 1 point. For the other questions "disagree" gives 1 point.
# GROUPS is a dictionary: a set of names with a value for each name, written with { }.
# Example: GROUPS["adult"]["cutoff"] is 6. There is one entry for each of the four age groups.
GROUPS = {
    # The toddler group. Each toddler question has its own answers, so the answers are stored with the question.
    "toddler": {
        # the name of the group that the user sees in the drop-down list
        "label": "Toddler (12–36 months)",
        # the name of the questionnaire for this group
        "questionnaire": "Q-CHAT-10",
        # the age of a toddler is asked in months, not in years
        "age_unit": "months",
        # the lowest and the highest age that the app accepts. Example: (12, 36) means from 12 to 36 months
        "age_range": (12, 36),
        # cut-off: the score where the result changes. Example: a toddler score of 4 is above 3, so the app
        # says a full assessment may be useful. A score of 3 is not above the cut-off.
        "cutoff": 3,
        # the ten toddler questions. Each one is a pair in round brackets: (question text, list of answers)
        "questions": [
            ("Does your child look at you when you call his/her name?", ALWAYS_NEVER),
            # this question has its own five answers, so the list is written here
            ("How easy is it for you to get eye contact with your child?",
             ["Very easy", "Quite easy", "Quite difficult", "Very difficult", "Impossible"]),
            ("Does your child point to indicate that s/he wants something? (e.g. a toy that is out of reach)", FREQUENCY),
            ("Does your child point to share interest with you? (e.g. pointing at an interesting sight)", FREQUENCY),
            ("Does your child pretend? (e.g. care for dolls, talk on a toy phone)", FREQUENCY),
            ("Does your child follow where you're looking?", FREQUENCY),
            # a long question text, written in two pieces. Python joins the two pieces into one text
            ("If you or someone else in the family is visibly upset, does your child show signs of "
             "wanting to comfort them? (e.g. stroking hair, hugging them)", ALWAYS_NEVER),
            # this question also has its own five answers
            ("Would you describe your child's first words as:",
             ["Very typical", "Quite typical", "Slightly unusual", "Very unusual", "My child doesn't speak"]),
            ("Does your child use simple gestures? (e.g. wave goodbye)", FREQUENCY),
            # question 10 is scored the other way round: the first three answers give 1 point
            ("Does your child stare at nothing with no apparent purpose?", FREQUENCY),
        ],
    },
    # The child group. All AQ-10 questions use the same four answers (AQ_OPTIONS), so only the text is stored.
    "child": {
        # the name shown to the user
        "label": "Child (4–11 years)",
        # the name of the questionnaire
        "questionnaire": "AQ-10 Child",
        # the age is asked in years
        "age_unit": "years",
        # the app accepts ages from 4 to 11 years for this group
        "age_range": (4, 11),
        # a score above 6 (so 7 or more) is above the cut-off
        "cutoff": 6,
        # scoring rule: in questions 1, 5, 7 and 10 an "agree" answer gives 1 point.
        # In the other six questions (2, 3, 4, 6, 8, 9) a "disagree" answer gives 1 point.
        "agree_items": [1, 5, 7, 10],
        # the ten question texts for a child. A parent or carer answers them
        "questions": [
            "S/he often notices small sounds when others do not.",
            "S/he usually concentrates more on the whole picture, rather than the small details.",
            "In a social group, s/he can easily keep track of several different people's conversations.",
            "S/he finds it easy to go back and forth between different activities.",
            "S/he doesn't know how to keep a conversation going with his/her peers.",
            "S/he is good at social chit-chat.",
            "When s/he is read a story, s/he finds it difficult to work out the character's intentions or feelings.",
            "When s/he was in preschool, s/he used to enjoy playing games involving pretending with other children.",
            "S/he finds it easy to work out what someone is thinking or feeling just by looking at their face.",
            "S/he finds it hard to make new friends.",
        ],
    },
    # The adolescent group. It is built in the same way as the child group.
    "adolescent": {
        # the name shown to the user
        "label": "Adolescent (12–16 years)",
        # the name of the questionnaire
        "questionnaire": "AQ-10 Adolescent",
        # the age is asked in years
        "age_unit": "years",
        # the app accepts ages from 12 to 16 years for this group
        "age_range": (12, 16),
        # a score above 6 (so 7 or more) is above the cut-off
        "cutoff": 6,
        # scoring rule: in questions 1, 5, 8 and 10 an "agree" answer gives 1 point.
        # In the other six questions (2, 3, 4, 6, 7, 9) a "disagree" answer gives 1 point.
        "agree_items": [1, 5, 8, 10],
        # the ten question texts for an adolescent. A parent or carer answers them
        "questions": [
            "S/he notices patterns in things all the time.",
            "S/he usually concentrates more on the whole picture, rather than the small details.",
            "In a social group, s/he can easily keep track of several different people's conversations.",
            "If there is an interruption, s/he can switch back to what s/he was doing very quickly.",
            "S/he frequently finds that s/he doesn't know how to keep a conversation going.",
            "S/he is good at social chit-chat.",
            "When s/he was younger, s/he used to enjoy playing games involving pretending with other children.",
            "S/he finds it difficult to imagine what it would be like to be someone else.",
            "S/he finds social situations easy.",
            "S/he finds it hard to make new friends.",
        ],
    },
    # The adult group. Here the person answers about himself or herself, so the texts start with "I".
    "adult": {
        # the name shown to the user
        "label": "Adult (18+ years)",
        # the name of the questionnaire
        "questionnaire": "AQ-10 Adult",
        # the age is asked in years
        "age_unit": "years",
        # the app accepts ages from 17 to 100 years for this group
        "age_range": (17, 100),
        # a score above 6 (so 7 or more) is above the cut-off
        "cutoff": 6,
        # scoring rule: in questions 1, 7, 8 and 10 an "agree" answer gives 1 point.
        # In the other six questions (2, 3, 4, 5, 6, 9) a "disagree" answer gives 1 point.
        "agree_items": [1, 7, 8, 10],
        # the ten question texts for an adult
        "questions": [
            "I often notice small sounds when others do not.",
            "I usually concentrate more on the whole picture, rather than the small details.",
            "I find it easy to do more than one thing at once.",
            "If there is an interruption, I can switch back to what I was doing very quickly.",
            "I find it easy to 'read between the lines' when someone is talking to me.",
            "I know how to tell if someone listening to me is getting bored.",
            "When I'm reading a story I find it difficult to work out the characters' intentions.",
            "I like to collect information about categories of things (e.g. types of car, bird, train, plant).",
            "I find it easy to work out what someone is thinking or feeling just by looking at their face.",
            "I find it difficult to work out people's intentions.",
        ],
    },
}


# "def" makes a function: a piece of code with a name that can be used again and again.
# Example: question_list("adult") gives the ten adult questions, each one with its list of answers.
def question_list(group):
    # gives back a list of (question text, possible answers)
    # take the entry of this age group out of GROUPS. Example: GROUPS["child"] is the child entry
    info = GROUPS[group]
    # the toddler questions are already stored as pairs of (text, answers)
    if group == "toddler":
        # "return" ends the function and gives the value back to the code that asked for it
        return info["questions"]
    # For the other groups, put the same four answers next to every question text.
    # The form [ ... for q in ... ] makes a new list with one item for each question.
    # Example of one item: ("I often notice small sounds when others do not.", AQ_OPTIONS).
    return [(q, AQ_OPTIONS) for q in info["questions"]]


# This function is the scoring rule of the questionnaire. It gives the point (1 or 0) for one answer.
def score_answer(group, item, answer):
    # item is the question number (1 to 10). Gives 1 if the answer points towards autistic traits.
    # Example: adult question 1 is an "agree" question, so "Slightly agree" gives 1
    # the toddler questionnaire (Q-CHAT-10) has its own rule, so it is handled first
    if group == "toddler":
        # Get the five possible answers of this question. Python counts from 0, so question 1 is at place 0.
        # That is why we write item - 1. The [1] takes the second part of the pair, which is the answer list.
        options = GROUPS["toddler"]["questions"][item - 1][1]
        # index gives the place of the chosen answer in the list, counted from 0.
        # Example: in ALWAYS_NEVER, "Always" is place 0, "Sometimes" is place 2 and "Never" is place 4.
        pos = options.index(answer)
        # questions 1 to 9: the last three answers give 1 point. Question 10: the first three do
        # pos >= 2 is True or False. int() changes True into 1 and False into 0.
        # Example: question 1 with "Rarely" (place 3) gives 1 point. Question 1 with "Always" (place 0) gives 0.
        # Example: question 10 with "Many times a day" (place 0) gives 1 point. "Never" (place 4) gives 0.
        return int(pos <= 2) if item == 10 else int(pos >= 2)

    # "Definitely agree" and "Slightly agree" both count as agree
    # AQ_OPTIONS[:2] is the first two answers. "in" checks if the answer is one of them.
    # Example: "Slightly agree" gives True. "Definitely disagree" gives False.
    agree = answer in AQ_OPTIONS[:2]
    # For an "agree" question, agreeing gives 1 point. For all other questions, not agreeing gives 1 point.
    # Example: adult question 1 with "Slightly agree" gives 1. Adult question 2 with "Slightly agree" gives 0.
    return int(agree) if item in GROUPS[group]["agree_items"] else int(not agree)
