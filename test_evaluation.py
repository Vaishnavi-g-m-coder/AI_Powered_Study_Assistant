from evaluation import (
    calculate_rouge,
    calculate_keyword_metrics,
    calculate_quiz_accuracy
)


# --------------------------------
# TEST 1: ROUGE
# --------------------------------

reference_summary = """
Mesophiles grow best between 25 and 40 degrees Celsius.
They are commonly found in humans and animals.
"""

generated_summary = """
Mesophiles grow in moderate temperatures between
25 and 40 degrees Celsius.
"""

rouge_results = calculate_rouge(
    reference_summary,
    generated_summary
)

print("\nSUMMARY EVALUATION")
print("------------------")

for metric, score in rouge_results.items():
    print(metric, ":", score)


# --------------------------------
# TEST 2: KEYWORD METRICS
# --------------------------------

expected_keywords = [
    "Mesophiles",
    "Moderate temperature",
    "Human body temperature",
    "Food preparation"
]

predicted_keywords = [
    "Mesophiles",
    "Moderate temperature",
    "Pathogenic",
    "Food preparation"
]

keyword_results = calculate_keyword_metrics(
    expected_keywords,
    predicted_keywords
)

print("\nKEYWORD EVALUATION")
print("------------------")

for metric, score in keyword_results.items():
    print(metric, ":", score)


# --------------------------------
# TEST 3: QUIZ ACCURACY
# --------------------------------

correct_answers = [
    "25°C to 40°C",
    "37°C",
    "Mesophilic organisms"
]

submitted_answers = [
    "25°C to 40°C",
    "37°C",
    "Mesophilic organisms"
]

quiz_accuracy = calculate_quiz_accuracy(
    correct_answers,
    submitted_answers
)

print("\nQUIZ EVALUATION")
print("----------------")

print("Quiz Accuracy:", quiz_accuracy)
print("Quiz Accuracy Percentage:", quiz_accuracy * 100, "%")