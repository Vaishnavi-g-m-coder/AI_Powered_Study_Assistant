import pandas as pd

# Load original dataset
df = pd.read_csv("dataset/study_dataset.csv")

# Keep English records only
df = df[df["language"] == "en"].copy()

# Remove duplicate study materials
df = df.drop_duplicates(subset=["source_text"])

# Remove empty or very short study materials
df = df[df["source_text"].str.len() >= 100]

# Reset index
df = df.reset_index(drop=True)

# Save cleaned dataset
df.to_csv("dataset/cleaned_dataset.csv", index=False)

print("Dataset cleaning completed!")
print("Remaining records:", len(df))

print("\nSubject distribution:")
print(df["subject"].value_counts())

print("\nSample original text:")
print(df.iloc[0]["source_text"])

print("\nSample reference summary:")
print(df.iloc[0]["summary"])