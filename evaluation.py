from rouge_score import rouge_scorer


# --------------------------------
# 1. SUMMARY EVALUATION
# --------------------------------

def calculate_rouge(reference, generated):

    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    scores = scorer.score(reference, generated)

    return {
        "ROUGE-1": round(scores["rouge1"].fmeasure, 4),
        "ROUGE-2": round(scores["rouge2"].fmeasure, 4),
        "ROUGE-L": round(scores["rougeL"].fmeasure, 4)
    }


# --------------------------------
# 2. KEYWORD EVALUATION
# --------------------------------

def calculate_keyword_metrics(expected, predicted):

    expected = set(
        word.strip().lower()
        for word in expected
        if word.strip()
    )

    predicted = set(
        word.strip().lower()
        for word in predicted
        if word.strip()
    )

    true_positive = len(expected.intersection(predicted))

    false_positive = len(predicted - expected)

    false_negative = len(expected - predicted)

    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive else 0
    )

    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative else 0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if precision + recall else 0
    )

    return {
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
        "F1 Score": round(f1_score, 4)
    }


# --------------------------------
# 3. QUIZ ACCURACY
# --------------------------------

def calculate_quiz_accuracy(correct_answers, submitted_answers):

    if not correct_answers:
        return 0

    correct_count = sum(
        1
        for correct, submitted in zip(
            correct_answers, submitted_answers
        )
        if correct.strip().lower() == submitted.strip().lower()
    )

    accuracy = correct_count / len(correct_answers)

    return round(accuracy, 4)