# ChainSentinel AI

**AI-Assisted Blockchain Transaction Risk Monitoring and Investigation**

ChainSentinel AI is an educational cybersecurity project that collects Ethereum Sepolia testnet transactions, analyses wallet activity, assigns rule-based review priorities, and uses Google's Gemini API to generate investigation explanations.

## Features

- Ethereum Sepolia blockchain data collection using Web3.py
- Historical transaction collection and CSV exports
- Wallet activity analysis using Pandas
- Rule-based transaction risk scoring
- Interactive Streamlit monitoring dashboard
- Gemini-powered transaction investigation explanations
- Downloadable transaction reports

## Technology Stack

- Python
- Web3.py
- Pandas
- Streamlit
- Google Gemini API
- python-dotenv
- Git and GitHub

## Project Workflow

1. Collect blockchain transactions from Ethereum Sepolia.
2. Process transaction data and wallet activity.
3. Apply predefined risk-scoring rules.
4. Display transaction review priorities in Streamlit.
5. Select a transaction for AI-assisted investigation.
6. Review the generated explanation and recommended investigation steps.

## Risk Detection

The demonstration risk engine uses the following indicators:

| Indicator | Score |
|---|---:|
| Failed transaction | +30 |
| Gas used above 200,000 | +20 |
| Native ETH value above 10 ETH | +20 |
| Sender appears at least five times in the sampled data | +20 |

Review priorities:

- High: score of 50 or above
- Medium: score of 20–49
- Low: score below 20

These are heuristic scores, not probabilities of fraud.

## Local Setup

Create a Python environment and install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project directory:

```dotenv
GEMINI_API_KEY=your_api_key_here
```

Run the blockchain collector and risk engine to generate local transaction data, then launch the dashboard:

```bash
python block_collector.py
python risk_engine.py
python -m streamlit run dashboard.py --server.address 127.0.0.1
```

The AI investigation feature requires a valid Gemini API key and access to the configured model. API availability and quotas may vary.

## Limitations

- Uses Ethereum Sepolia testnet rather than mainnet.
- Risk scores are educational heuristics, not validated fraud predictions.
- Frequent sender activity and failed transactions can be normal blockchain behaviour.
- AI-generated reports require human review and independent verification.
- The project is not a production-ready fraud detection or compliance system.

## Future Improvements

- Persistent historical transaction storage
- Improved wallet behaviour analytics
- ERC-20 token transfer analysis
- AI report downloads
- Robust API retry and error handling
- Additional blockchain security detection rules

## Disclaimer

ChainSentinel AI is an educational research and portfolio project. Its outputs should not be used as evidence of criminal activity or as a substitute for professional investigation.