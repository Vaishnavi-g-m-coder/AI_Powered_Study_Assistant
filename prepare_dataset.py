from datasets import load_dataset
import pandas as pd
import os

print("Downloading educational dataset...")

dataset = load_dataset(
    "haoxianc/hajraamir21_ai-flashcards-300k-qa-for-edtech-and-nlp"
)

print("Available splits:", dataset.keys())

# Load training split
data = dataset["train"]

# Convert to Pandas DataFrame
df = data.to_pandas()

# Display available columns
print("\nDataset columns:")
print(df.columns.tolist())

# Display first five records
print("\nFirst five records:")
print(df.head())

# Save dataset
os.makedirs("dataset", exist_ok=True)

df.head(150).to_csv(
    "dataset/study_dataset.csv",
    index=False
)

print("\nDataset saved successfully!")
print("Total records saved:", min(150, len(df)))