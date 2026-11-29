import pandas as pd
import os

# Load SciQ dataset
df = pd.read_csv("dataset/sciq_dataset.csv")

# Select 10 passages
evaluation_df = df.head(10).copy()

# Create evaluation template
result = pd.DataFrame({
    "id": range(1, len(evaluation_df) + 1),
    "source_text": evaluation_df["support"],
    "reference_summary": "",
    "expected_keywords": ""
})

# Create results directory
os.makedirs("dataset", exist_ok=True)

# Save annotation template
result.to_csv(
    "dataset/evaluation_dataset.csv",
    index=False
)

print("Evaluation dataset template created!")
print("Total passages:", len(result))
print("\nFile: dataset/evaluation_dataset.csv")
print("\nFirst passage:")
print(result.iloc[0]["source_text"])