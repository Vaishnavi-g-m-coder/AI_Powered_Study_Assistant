import pandas as pd
import os
import time

from ai_service import generate_summary, extract_keywords
from evaluation import calculate_rouge, calculate_keyword_metrics


# --------------------------------
# CONFIGURATION
# --------------------------------

DATASET_PATH = "dataset/evaluation_dataset.csv"
RESULTS_PATH = "results/evaluation_results.csv"

LIMIT = None


# --------------------------------
# LOAD DATASET
# --------------------------------

print("\nLoading evaluation dataset...")

df = pd.read_csv(DATASET_PATH)

if LIMIT is not None:
    df = df.head(LIMIT)

print("Total records selected:", len(df))

os.makedirs("results", exist_ok=True)


# --------------------------------
# LOAD PREVIOUS RESULTS
# --------------------------------

results = []

successful_ids = set()

if os.path.exists(RESULTS_PATH):

    previous_results = pd.read_csv(RESULTS_PATH)

    if "status" in previous_results.columns:

        successful_results = previous_results[
            previous_results["status"] == "Success"
        ]

        results = successful_results.to_dict("records")

        successful_ids = {
            str(record["id"]) for record in results
        }

print("Previously completed records:", len(successful_ids))


# --------------------------------
# EVALUATE RECORDS
# --------------------------------

for index, row in df.iterrows():

    record_id = str(row["id"])

    if record_id in successful_ids:

        print("\nRecord", record_id, "already evaluated. Skipping...")
        continue

    print("\n--------------------------------")
    print("Evaluating record:", record_id)
    print("--------------------------------")

    source_text = str(row["source_text"])
    reference_summary = str(row["reference_summary"])

    expected_keywords = [
        keyword.strip()
        for keyword in str(row["expected_keywords"]).split(",")
        if keyword.strip()
    ]

    try:

        print("Generating summary...")

        generated_summary = generate_summary(source_text)

        print("Extracting keywords...")

        generated_keywords = extract_keywords(source_text)

        predicted_keywords = [
            keyword.strip()
            for keyword in generated_keywords.split(",")
            if keyword.strip()
        ]

        rouge_results = calculate_rouge(
            reference_summary,
            generated_summary
        )

        keyword_results = calculate_keyword_metrics(
            expected_keywords,
            predicted_keywords
        )

        record = {
            "id": row["id"],
            "generated_summary": generated_summary,
            "generated_keywords": generated_keywords,
            "ROUGE-1": rouge_results["ROUGE-1"],
            "ROUGE-2": rouge_results["ROUGE-2"],
            "ROUGE-L": rouge_results["ROUGE-L"],
            "Precision": keyword_results["Precision"],
            "Recall": keyword_results["Recall"],
            "F1 Score": keyword_results["F1 Score"],
            "status": "Success"
        }

        print("ROUGE-1:", rouge_results["ROUGE-1"])
        print("ROUGE-2:", rouge_results["ROUGE-2"])
        print("ROUGE-L:", rouge_results["ROUGE-L"])
        print("Precision:", keyword_results["Precision"])
        print("Recall:", keyword_results["Recall"])
        print("F1 Score:", keyword_results["F1 Score"])

        successful_ids.add(record_id)

    except Exception as e:

        print("Evaluation failed:", e)

        record = {
            "id": row["id"],
            "status": f"Failed: {str(e)}"
        }

    results.append(record)

    # Save all results after each record
    pd.DataFrame(results).to_csv(
        RESULTS_PATH,
        index=False
    )

    # Wait between records to reduce rate-limit errors
    time.sleep(5)


# --------------------------------
# CALCULATE FINAL AVERAGES
# --------------------------------

results_df = pd.DataFrame(results)

successful_results = results_df[
    results_df["status"] == "Success"
]

if not successful_results.empty:

    metric_columns = [
        "ROUGE-1",
        "ROUGE-2",
        "ROUGE-L",
        "Precision",
        "Recall",
        "F1 Score"
    ]

    average_metrics = successful_results[
        metric_columns
    ].mean().round(4)

    print("\n================================")
    print("FINAL EVALUATION RESULTS")
    print("================================")

    for metric, score in average_metrics.items():
        print(metric, ":", score)

    average_metrics.to_csv(
        "results/average_metrics.csv",
        header=["Average Score"]
    )

    print("\nAverage metrics saved successfully!")

else:

    print("\nNo records were successfully evaluated.")


print("\nSuccessfully evaluated records:", len(successful_results))
print("Total records:", len(df))

print("\nEvaluation process completed!")
print("Results saved in:", RESULTS_PATH)