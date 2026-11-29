import pandas as pd
from ai_service import generate_quiz

# Load SciQ dataset
df = pd.read_csv("dataset/sciq_dataset.csv")

# Select study material
study_text = df.iloc[0]["support"]

print("GENERATING QUIZ...\n")

quiz = generate_quiz(study_text, num_questions=5)

for index, item in enumerate(quiz["questions"], start=1):

    print(f"\nQuestion {index}:")
    print(item["question"])

    print("\nOptions:")

    for option in item["options"]:
        print("-", option)

    print("\nCorrect Answer:")
    print(item["correct_answer"])

    print("\nExplanation:")
    print(item["explanation"])

    print("-" * 50)