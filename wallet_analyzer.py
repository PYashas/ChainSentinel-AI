
import pandas as pd
from pathlib import Path

# Step 1: Locate our transaction dataset
file_path = Path("data/transactions.csv")

if not file_path.exists():
    raise FileNotFoundError(
        "Run main.py first to create transactions.csv"
    )

# Step 2: Read the CSV into Pandas
df = pd.read_csv(file_path)

print("ChainSentinel AI - Wallet Analysis")
print("Transactions loaded:", len(df))

# Step 3: Group transactions by sender
wallet_summary = (
    df.groupby("from_address")
    .agg(
        transaction_count=("transaction_hash", "count"),
        total_eth_sent=("amount_eth", "sum"),
        average_gas_used=("gas_used", "mean"),
        failed_transactions=(
            "status",
            lambda values: (values == "Failed").sum()
        )
    )
    .reset_index()
)

# Step 4: Sort wallets by transaction count
wallet_summary = wallet_summary.sort_values(
    by="transaction_count",
    ascending=False
)

# Step 5: Display the report
print("\n--- Wallet Activity Summary ---")
print(wallet_summary.to_string(index=False))

# Step 6: Save the results
output_path = Path("data/wallet_summary.csv")
wallet_summary.to_csv(output_path, index=False)

print("\nWallet summary saved to:", output_path)
