from datasets import load_dataset
import pandas as pd
import os

print("Downloading SciQ dataset...")

dataset = load_dataset("allenai/sciq", split="train")

df = dataset.to_pandas()

# Remove records without supporting passages
df = df[df["support"].notna()]
df = df[df["support"].str.len() >= 150]

# Select 150 records
df = df.head(150)

os.makedirs("dataset", exist_ok=True)

df.to_csv("dataset/sciq_dataset.csv", index=False)

print("\nSciQ dataset prepared successfully!")
print("Total records:", len(df))
print("\nColumns:", df.columns.tolist())

print("\nSample study material:")
print(df.iloc[0]["support"])

print("\nSample question:")
print(df.iloc[0]["question"])


print("\nCorrect answer:")
print(df.iloc[0]["correct_answer"])