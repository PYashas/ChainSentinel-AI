
from web3 import Web3
import pandas as pd
from pathlib import Path

# 1. Connect to Ethereum Sepolia
RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com"

web3 = Web3(
    Web3.HTTPProvider(
        RPC_URL,
        request_kwargs={"timeout": 30}
    )
)

if not web3.is_connected():
    raise ConnectionError("Ethereum connection failed!")

print("Connected to Ethereum Sepolia!")
print("Chain ID:", web3.eth.chain_id)

# 2. Get the latest block
block = web3.eth.get_block("latest")

print("\nLatest block:", block.number)
print("Transactions in block:", len(block.transactions))

# 3. Read up to five transactions
transactions = []

for tx_hash in block.transactions[:5]:

    tx = web3.eth.get_transaction(tx_hash)
    receipt = web3.eth.get_transaction_receipt(tx_hash)

    tx_data = {
        "block_number": block.number,
        "transaction_hash": tx.hash.to_0x_hex(),
        "from_address": tx["from"],
        "to_address": tx["to"],
        "amount_eth": float(
            web3.from_wei(tx["value"], "ether")
        ),
        "gas_used": receipt["gasUsed"],
        "status": "Success" if receipt["status"] == 1 else "Failed"
    }

    transactions.append(tx_data)

# 4. Display results
if transactions:
    df = pd.DataFrame(transactions)

    print("\n--- Transaction Analysis ---")
    print(df.to_string(index=False))

    # 5. Save transactions to CSV
    output_folder = Path("data")
    output_folder.mkdir(exist_ok=True)

    output_file = output_folder / "transactions.csv"

    df.to_csv(output_file, index=False)

    print("\nSaved to:", output_file.resolve())

else:
    print("\nNo transactions in this block. Run again later.")
