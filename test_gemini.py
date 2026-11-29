import pandas as pd
from ai_service import generate_summary, extract_keywords

# Load SciQ dataset
df = pd.read_csv("dataset/sciq_dataset.csv")

# Select first study passage
study_text = df.iloc[0]["support"]

print("\nORIGINAL STUDY MATERIAL:")
print(study_text)

# Generate summary
print("\nGENERATING SUMMARY...")

summary = generate_summary(study_text)

print("\nGENERATED SUMMARY:")
print(summary)

# Extract keywords
print("\nEXTRACTING KEYWORDS...")

keywords = extract_keywords(study_text)

print("\nGENERATED KEYWORDS:")
print(keywords)