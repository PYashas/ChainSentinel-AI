# 🛡️ ChainSentinel AI

### AI-Assisted Blockchain Transaction Risk Monitoring & Investigation

ChainSentinel AI is a Python-based cybersecurity project that monitors Ethereum Sepolia testnet transactions, analyses blockchain activity using rule-based detection, and generates AI-assisted investigation reports using Google Gemini.

The project demonstrates how blockchain data collection, security analytics, and generative AI can work together in a single investigation workflow.

## 🚀 Key Features

- **Blockchain Monitoring:** Retrieve Ethereum Sepolia transactions and transaction receipts using Web3.py.
- **Historical Data Collection:** Collect transaction records from recent blocks.
- **Wallet Behaviour Analysis:** Analyse sender frequency, transaction values, gas usage and failed executions.
- **Risk Detection Engine:** Apply transparent heuristic rules to prioritise transactions for review.
- **Interactive Dashboard:** Visualise transaction data and review priorities with Streamlit.
- **AI Investigation Assistant:** Generate evidence-grounded explanations and recommended investigation steps using Gemini.
- **CSV Reporting:** Export transaction analysis results for further investigation.

## 🏗️ System Architecture

Ethereum Sepolia Testnet
          |
          v
   Python + Web3.py
          |
          v
  Transaction Collection
          |
          v
   CSV Data Processing
          |
          v
  Pandas + Risk Engine
          |
          v
   Streamlit Dashboard
          |
          v
   Select Transaction
          |
          v
     Gemini API
          |
          v
  AI Investigation Report

  Simpler one:

  ```mermaid
flowchart TD
    A["Ethereum Sepolia Testnet"] --> B["Web3.py Block Collector"]
    B --> C["Historical Transactions CSV"]
    C --> D["Wallet Analyzer"]
    C --> E["Rule-Based Risk Engine"]
    D --> F["Wallet Summary CSV"]
    E --> G["Risk Report CSV"]
    G --> H["Streamlit Dashboard"]
    H --> I["Select Transaction"]
    I --> J["Gemini API"]
    J --> K["AI Investigation Report"]
```
  
```

## 📸 Application Screenshots

### Blockchain Monitoring Dashboard

ChainSentinel AI displays Ethereum Sepolia transaction statistics, review-priority distributions, and an interactive transaction investigation table.

![ChainSentinel AI Dashboard](assets/dashboard-overview.png)

### AI Transaction Investigator

Select a blockchain transaction, inspect its risk indicators, and request an AI-assisted investigation report using Google Gemini.

![AI Transaction Investigator](assets/ai-investigator.png)

**Note:** AI investigations depend on Gemini API availability and usage quotas. Risk scores are heuristic indicators, not proof of malicious activity.


## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Web3.py | Ethereum blockchain connectivity |
| Pandas | Data processing and analysis |
| Streamlit | Interactive web dashboard |
| Google Gemini API | AI-assisted investigation |
| python-dotenv | Environment-variable configuration |
| Git & GitHub | Version control |

## 🔎 Risk Detection Rules

| Detection indicator | Score |
|---|---:|
| Failed transaction | +30 |
| Gas usage above 200,000 | +20 |
| Native ETH transfer above 10 ETH | +20 |
| Sender appears at least five times in the sampled data | +20 |

**Review priority thresholds:**

- High: score ≥ 50
- Medium: score 20–49
- Low: score below 20

These scores represent heuristic review priorities, not verified probabilities of fraud.

## 💻 Installation

Clone the repository:

```bash
git clone https://github.com/PYashas/ChainSentinel-AI.git
cd ChainSentinel-AI
```

Install the dependencies in an appropriate Python environment:

```bash
python -m pip install -r requirements.txt
```

Create a `.env` file in the project directory:

```dotenv
GEMINI_API_KEY=your_api_key_here
```

Never commit your actual API key to GitHub.

## ▶️ Running the Application

Collect historical blockchain transactions:

```bash
python block_collector.py
```

Generate the transaction risk report:

```bash
python risk_engine.py
```

Launch the dashboard:

```bash
python -m streamlit run dashboard.py --server.address 127.0.0.1
```

Open the local Streamlit URL displayed in your terminal.

Select a transaction and click **Investigate with AI** to request an AI-generated investigation report.

Gemini API access, model availability and usage quotas are required for the AI feature.

## 🤖 AI Investigation Capabilities

The Gemini integration can generate:

1. Transaction summaries.
2. Explanations of triggered detection rules.
3. Suggested investigation steps.
4. Additional evidence requirements.
5. Assessments with explicit limitations.

AI-generated explanations are investigative aids and require independent verification.

## 🔮 Future Enhancements

- Persistent blockchain transaction storage
- ERC-20 token transfer monitoring
- Expanded wallet behaviour analysis
- Automated monitoring and notifications
- AI investigation report downloads
- API error handling and retry improvements
- Unit tests and reproducible deployment

## ⚠️ Disclaimer

ChainSentinel AI is an educational cybersecurity and AI engineering project. It uses Ethereum Sepolia testnet data and rule-based heuristics. The application does not establish criminal intent, confirm fraud, or provide production-grade threat detection.