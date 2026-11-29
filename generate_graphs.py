import pandas as pd
import matplotlib.pyplot as plt
import os

# Create folder for graphs
os.makedirs("results/graphs", exist_ok=True)

# Load evaluation results
df = pd.read_csv("results/evaluation_results.csv")

# Keep only successfully evaluated records
df = df[df["status"] == "Success"]

# --------------------------------
# GRAPH 1: ROUGE SCORE COMPARISON
# --------------------------------

rouge_metrics = ["ROUGE-1", "ROUGE-2", "ROUGE-L"]

rouge_scores = [
    df[metric].mean()
    for metric in rouge_metrics
]

plt.figure(figsize=(8, 5))

plt.bar(rouge_metrics, rouge_scores)

plt.title("ROUGE Score Comparison")
plt.xlabel("Evaluation Metrics")
plt.ylabel("Average Score")
plt.ylim(0, 1)

plt.savefig("results/graphs/rouge_comparison.png")
plt.show()

# --------------------------------
# GRAPH 2: KEYWORD EVALUATION
# --------------------------------

keyword_metrics = ["Precision", "Recall", "F1 Score"]

keyword_scores = [
    df[metric].mean()
    for metric in keyword_metrics
]

plt.figure(figsize=(8, 5))

plt.bar(keyword_metrics, keyword_scores)

plt.title("Keyword Extraction Performance")
plt.xlabel("Evaluation Metrics")
plt.ylabel("Average Score")
plt.ylim(0, 1)

plt.savefig("results/graphs/keyword_performance.png")
plt.show()

# --------------------------------
# GRAPH 3: INDIVIDUAL RECORD PERFORMANCE
# --------------------------------

plt.figure(figsize=(10, 5))

plt.plot(df["id"], df["ROUGE-1"], marker="o", label="ROUGE-1")
plt.plot(df["id"], df["ROUGE-2"], marker="o", label="ROUGE-2")
plt.plot(df["id"], df["ROUGE-L"], marker="o", label="ROUGE-L")

plt.title("ROUGE Performance Across Study Passages")
plt.xlabel("Dataset Record ID")
plt.ylabel("Score")
plt.ylim(0, 1)

plt.legend()
plt.grid(True)

plt.savefig("results/graphs/individual_rouge_performance.png")
plt.show()

print("\nAll performance graphs generated successfully!")

print("\nSaved files:")
print("1. results/graphs/rouge_comparison.png")
print("2. results/graphs/keyword_performance.png")
print("3. results/graphs/individual_rouge_performance.png")