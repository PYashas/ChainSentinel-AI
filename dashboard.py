
import streamlit as st
import pandas as pd
from pathlib import Path
import os
from dotenv import load_dotenv
from google import genai
import time

st.set_page_config(
    page_title="ChainSentinel AI",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ ChainSentinel AI")
st.subheader("Blockchain Transaction Risk Monitoring")


base_dir = Path(__file__).resolve().parent

local_data = base_dir / "data" / "risk_report.csv"
demo_data = base_dir / "demo_data" / "risk_report.csv"

file_path = local_data if local_data.exists() else demo_data
if file_path == demo_data:
    st.info(
        "Demo Mode: Displaying a historical Ethereum "
        "Sepolia testnet transaction snapshot."
    )
else:
    st.caption("Data source: Local transaction risk report.")

st.caption(
    "Risk scores indicate investigation priority, "
    "not confirmed fraud or malicious activity."
)


if not file_path.exists():
    st.error("Risk report not found. Run risk_engine.py first.")
    st.stop()

df = pd.read_csv(file_path)

# Dashboard metrics
total = len(df)
high = (df["review_priority"] == "High").sum()
medium = (df["review_priority"] == "Medium").sum()
low = (df["review_priority"] == "Low").sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Transactions", total)
col2.metric("High Priority", high)
col3.metric("Medium Priority", medium)
col4.metric("Low Priority", low)

st.divider()

# Priority distribution
st.subheader("Review Priority Distribution")

priority_counts = (
    df["review_priority"]
    .value_counts()
    .reindex(["Low", "Medium", "High"], fill_value=0)
)

st.bar_chart(priority_counts)

# Interactive filtering
st.subheader("Transaction Investigation")

selected = st.multiselect(
    "Filter by review priority",
    ["High", "Medium", "Low"],
    default=["High", "Medium", "Low"]
)

filtered_df = df[
    df["review_priority"].isin(selected)
]

st.dataframe(
    filtered_df,
    width="stretch",
    hide_index=True
)

# Download report
st.download_button(
    "Download Filtered Report",
    data=filtered_df.to_csv(index=False),
    file_name="chainsentinel_filtered_report.csv",
    mime="text/csv"
)

st.caption(
    "Educational demonstration. Review scores are "
    "heuristic indicators, not evidence of criminal activity."
)


# ==========================================
# CHAIN SENTINEL AI - AI INVESTIGATOR
# ==========================================

st.divider()

st.subheader("🤖 AI Transaction Investigator")

st.write(
    "Select a blockchain transaction and ask Gemini "
    "to generate an investigation report."
)

# Load Gemini API key
project_dir = Path(__file__).resolve().parent

load_dotenv(project_dir / ".env")

api_key = os.getenv("GEMINI_API_KEY")
ai_enabled = os.getenv(
    "ENABLE_LIVE_AI", "false"
).strip().lower() == "true"

if not ai_enabled:
    st.info(
        "Live AI investigations are currently disabled. "
        "You can still explore blockchain risk reports."
    )

elif not api_key:
    st.warning(
        "AI investigations are temporarily unavailable. "
        "Other dashboard features remain operational."
    )

elif df.empty:
    st.warning("No transactions available for investigation.")

else:

    # Step 1: Select a transaction
    selected_hash = st.selectbox(
        "Select Transaction Hash",
        options=df["transaction_hash"].dropna().unique()
    )

    # Step 2: Find the selected transaction
    selected_tx = df[
        df["transaction_hash"] == selected_hash
    ].iloc[0]

    # Step 3: Display transaction details
    st.write("### Selected Transaction")

    st.write(
        "**Review Priority:**",
        selected_tx["review_priority"]
    )

    st.write(
        "**Risk Score:**",
        selected_tx["risk_score"]
    )

    st.write(
        "**Detection Reasons:**",
        selected_tx["risk_reasons"]
    )

    # Step 4: AI investigation button
    if "last_ai_request" not in st.session_state:
        st.session_state.last_ai_request = 0.0

    cooldown = 30

    elapsed = time.monotonic() - (
        st.session_state.last_ai_request
    )

    if st.button("🔍 Investigate with AI"):

        if elapsed < cooldown:
            st.warning(
                "Please wait 30 seconds between "
                "AI investigation requests."
            )
            st.stop()

        st.session_state.last_ai_request = (
            time.monotonic()
        )

        with st.spinner("Gemini is analysing the transaction..."):

            try:

                client = genai.Client(api_key=api_key)

                prompt = f"""
You are a blockchain cybersecurity investigation assistant.

Analyse this Ethereum Sepolia testnet transaction.

Transaction Hash: {selected_tx['transaction_hash']}
Sender: {selected_tx['from_address']}
Receiver: {selected_tx['to_address']}
ETH Value: {selected_tx['amount_eth']}
Gas Used: {selected_tx['gas_used']}
Execution Status: {selected_tx['status']}
Risk Score: {selected_tx['risk_score']}
Review Priority: {selected_tx['review_priority']}
Detection Reasons: {selected_tx['risk_reasons']}

- Preserve the supplied review priority exactly.
- Do not independently reclassify the risk score.
- Treat risk scores as heuristic indicators,
  not probabilities of fraud.
- Do not make definitive claims about financial
  losses without supporting evidence.

Provide the following:

1. Simple transaction summary.
2. Explanation of triggered risk rules.
3. Three recommended investigation steps.
4. Additional evidence required.
5. Final assessment with limitations.

Important:
- Use only the supplied transaction data.
- Do not invent wallet identities.
- Do not claim the transaction is fraudulent.
- Clearly separate observations from hypotheses.
"""

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.success("AI investigation completed!")

                st.markdown(
                    response.text or "No response returned."
                )


            except Exception as error:

                status_code = str(
                    getattr(error, "code", "")
                )

                if status_code == "429":
                    st.warning(
                        "AI request limit reached. "
                        "Please try again later."
                    )

                elif status_code in ("401", "403"):
                    st.error(
                        "AI authentication or access failed."
                    )

                elif status_code in ("500", "502", "503", "504"):
                    st.warning(
                        "AI service is temporarily unavailable. "
                        "Please try again later."
                    )

                else:
                    st.error(
                        "AI investigation could not be completed."
                    )

st.caption(
    "AI-generated explanations are investigative aids, "
    "not proof of malicious blockchain activity."
)
