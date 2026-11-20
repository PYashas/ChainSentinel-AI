
from pathlib import Path
import pandas as pd

# Step 1: Load historical blockchain transactions
input_file = Path("data/historical_transactions.csv")

if not input_file.exists():
    raise FileNotFoundError(
        "Historical data not found. Run block_collector.py first."
    )

df = pd.read_csv(input_file)

# Step 2: Remove duplicate transaction hashes
df = df.drop_duplicates(subset=["transaction_hash"]).copy()

# Step 3: Count outgoing transactions per sender
sender_counts = df["from_address"].value_counts()

# Step 4: Define our demonstration rules
def calculate_risk(row):
    score = 0
    reasons = []

    if row["status"] == "Failed":
        score += 30
        reasons.append("Transaction execution failed")

    if row["gas_used"] > 200000:
        score += 20
        reasons.append("High gas usage")

    if row["amount_eth"] > 10:
        score += 20
        reasons.append("Large native ETH value")

    if sender_counts[row["from_address"]] >= 5:
        score += 20
        reasons.append("Frequent sender in sampled data")

    return pd.Series({
        "risk_score": min(score, 100),
        "risk_reasons": "; ".join(reasons) if reasons else "No rules triggered"
    })

# Step 5: Score each transaction
df[["risk_score", "risk_reasons"]] = df.apply(
    calculate_risk,
    axis=1
)

# Step 6: Assign review priority
def priority(score):
    if score >= 50:
        return "High"
    elif score >= 20:
        return "Medium"
    return "Low"

df["review_priority"] = df["risk_score"].apply(priority)

# Step 7: Save the report
output_file = Path("data/risk_report.csv")
df.to_csv(output_file, index=False)

# Step 8: Display results
print("\nChainSentinel AI - Risk Detection Report")
print("Transactions analysed:", len(df))

print("\nReview priority distribution:")
print(df["review_priority"].value_counts())

print("\nTop transactions for review:")
print(
    df[
        [
            "transaction_hash",
            "risk_score",
            "review_priority",
            "risk_reasons"
        ]
    ]
    .sort_values("risk_score", ascending=False)
    .head(10)
    .to_string(index=False)
)

print("\nReport saved to:", output_file.resolve())
