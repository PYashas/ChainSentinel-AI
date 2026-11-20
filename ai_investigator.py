
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from google import genai

# Locate our project folder
PROJECT_DIR = Path(__file__).resolve().parent

# Load Gemini API key from .env
load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Load our blockchain risk report
report_file = PROJECT_DIR / "data" / "risk_report.csv"

if not report_file.exists():
    raise FileNotFoundError(
        "risk_report.csv not found. Run risk_engine.py first."
    )

df = pd.read_csv(report_file)

if df.empty:
    raise ValueError("Risk report contains no transactions.")

# Select the highest-scoring transaction
tx = df.sort_values(
    "risk_score",
    ascending=False
).iloc[0]

# Prepare the investigation request
prompt = f"""
You are a blockchain cybersecurity investigation assistant.

Analyse this Ethereum Sepolia testnet transaction.

Transaction hash: {tx['transaction_hash']}
Sender address: {tx['from_address']}
Receiver address: {tx['to_address']}
ETH value: {tx['amount_eth']}
Gas used: {tx['gas_used']}
Execution status: {tx['status']}
Risk score: {tx['risk_score']}
Detection reasons: {tx['risk_reasons']}

Provide:
1. A simple transaction summary.
2. Explanation of triggered detection rules.
3. Three recommended investigation steps.
4. Additional evidence needed.

Rules:
- Use only the provided data.
- Do not invent identities or transaction history.
- Do not claim a wallet is criminal.
- Clearly distinguish observations from hypotheses.
"""

# Ask Gemini to generate an investigation report
response = client.models.generate_content(
model="gemini-3.5-flash-lite",
    contents=prompt
)

print("\nCHAIN SENTINEL AI — INVESTIGATION REPORT")
print("=" * 55)
print(response.text or "No text response returned.")
