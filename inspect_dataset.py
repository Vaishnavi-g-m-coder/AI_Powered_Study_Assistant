import pandas as pd

# Load dataset
df = pd.read_csv("dataset/study_dataset.csv")

print("DATASET INFORMATION")
print("-------------------")

print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\nMissing values:")
print(df.isnull().sum())

print("\nSubject distribution:")
print(df["subject"].value_counts())

print("\nLanguage distribution:")
print(df["language"].value_counts())

print("\nSample study material:")
print(df.loc[0, "source_text"])

print("\nReference summary:")
print(df.loc[0, "summary"])

print("\nReference question:")
print(df.loc[0, "question"])

print("\nReference answer:")
print(df.loc[0, "answer"])