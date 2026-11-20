
from web3 import Web3
import pandas as pd
from pathlib import Path

RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com"

web3 = Web3(
    Web3.HTTPProvider(
        RPC_URL,
        request_kwargs={"timeout": 30}
    )
)

if not web3.is_connected():
    raise ConnectionError("Cannot connect to Sepolia")

print("Connected to Ethereum Sepolia!")

latest_block = web3.eth.block_number

transactions = []
max_transactions = 100

# Collect from the latest 10 blocks
for block_number in range(latest_block, latest_block - 10, -1):

    print("Scanning block:", block_number)

    block = web3.eth.get_block(
        block_number,
        full_transactions=True
    )

    for tx in block.transactions:

        receipt = web3.eth.get_transaction_receipt(tx.hash)

        transactions.append({
            "block_number": block_number,
            "transaction_hash": tx.hash.to_0x_hex(),
            "from_address": tx["from"],
            "to_address": tx["to"],
            "amount_eth": float(
                web3.from_wei(tx["value"], "ether")
            ),
            "gas_used": receipt["gasUsed"],
            "status": (
                "Success" if receipt["status"] == 1
                else "Failed"
            )
        })

        if len(transactions) >= max_transactions:
            break

    if len(transactions) >= max_transactions:
        break

# Save data
if transactions:
    output_folder = Path("data")
    output_folder.mkdir(exist_ok=True)

    df = pd.DataFrame(transactions)
    output_file = output_folder / "historical_transactions.csv"

    df.to_csv(output_file, index=False)

    print("\nTransactions collected:", len(df))
    print("Unique senders:", df["from_address"].nunique())
    print("Saved to:", output_file.resolve())

else:
    print("No transactions found.")
