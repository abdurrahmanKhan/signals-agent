# SignalLens — Event Intelligence Agent

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Built with Google ADK](https://img.shields.io/badge/Built%20with-Google%20ADK-orange)](https://cloud.google.com/documentation/ai-sdk)

**SignalLens** is an AI-powered event intelligence agent that analyzes global event data from the [GDELT dataset](https://www.gdeltproject.org/) in BigQuery. It detects emerging signals like unusual activity spikes, conflict trends, cooperation increases, and sentiment changes through natural language queries.

## ✨ Key Features

- 🗣️ **Natural Language Queries** – Ask about global events in plain English
- 🔍 **Anomaly Detection** – Identify unusual activity spikes automatically
- 🎯 **Specialized Signals** – Detect conflict escalation, cooperation growth, and sentiment shifts
- 🛡️ **Safe SQL Execution** – Parameterized queries prevent injection attacks
- 🤖 **AI-Powered Insights** – Gemini generates concise, analytical explanations
- 📊 **BigQuery Integration** – Query real-world public event dataset
- ☁️ **Cloud-Ready** – Docker support for easy deployment

## 🏗️ Architecture

```
User Query (Natural Language)
        ↓
   ADK Agent (Gemini 2.5)
        ↓
  MCP Toolbox (tools.yaml)
        ↓
   BigQuery SQL Execution
        ↓
  Structured Event Results
        ↓
  AI-Enhanced Explanation
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Google Cloud Project with BigQuery enabled
- Google Cloud credentials configured
- ADK CLI installed

### Installation

1. **Clone and navigate to the project:**
   ```bash
   git clone https://github.com/yourusername/signalens-agent.git
   cd signalens-agent
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration:
   # - GOOGLE_CLOUD_PROJECT: Your GCP project ID
   # - TOOLBOX_URL: Your MCP Toolbox deployment URL (or http://127.0.0.1:5000 for local)
   # - GOOGLE_CLOUD_LOCATION: BigQuery location (e.g., us-central1)
   ```

### Running the Agent

**Option 1: Local Development**

Terminal 1 - Start the MCP Toolbox:
```bash
cd signalens
./toolbox --tools-file tools.yaml
```

Terminal 2 - Run the ADK agent:
```bash
adk run signalens/
```

**Option 2: Docker**

```bash
docker build -t signalens-agent .
docker run --env-file .env -p 8080:8080 signalens-agent
```

Access the API at `http://localhost:8080`

## 📝 Usage Examples

Ask the agent about global events using natural language:

```
❓ "What unusual global signals appeared in the last 24 hours?"
↳ Returns top 5 countries with largest activity spikes

❓ "Which countries saw the biggest rise in conflict-related events in the last 3 days?"
↳ Analyzes conflict events (QuadClass 3-4)

❓ "Where is cooperation increasing this week?"
↳ Detects cooperation growth (QuadClass 1-2)

❓ "Which countries became more negative in tone over the past 7 days?"
↳ Identifies sentiment deterioration trends
```

## 📊 Supported Signals

| Signal | Query Type | Metric | Description |
|--------|-----------|--------|-------------|
| **Volume Spikes** | `detect-volume-spikes` | Event count ↑ | Unusual increases in overall activity |
| **Conflict Escalation** | `detect-conflict-spikes` | QuadClass 3-4 | Armed conflict and violence events |
| **Cooperation Growth** | `detect-cooperation-spikes` | QuadClass 1-2 | Diplomatic and collaborative events |
| **Tone Shift** | `detect-tone-shift` | Sentiment score ↓ | Worsening sentiment trends |

## 🔧 Configuration

### Environment Variables

```env
# Required
GOOGLE_CLOUD_PROJECT=your-gcp-project-id
TOOLBOX_URL=http://127.0.0.1:5000  # or your Cloud Run deployment URL

# Optional
GOOGLE_CLOUD_LOCATION=us-central1
```

### Agent Configuration

The agent is configured in [signalens/agent.py](signalens/agent.py):
- **Model:** Gemini 2.5 Flash
- **Tool Rules:** Automatic routing to appropriate detection tools
- **Output Format:** Structured summaries with key metrics

## 📂 Project Structure

```
signalens-agent/
├── signalens/
│   ├── __init__.py           # Package exports
│   ├── agent.py              # Main ADK agent configuration
│   └── tools.py              # MCP Toolbox initialization
├── tools.yaml                # MCP tool definitions & SQL queries
├── requirements.txt          # Python dependencies
├── Dockerfile                # Container configuration
├── .env.example              # Environment template
└── README.md                 # This file
```

## 🔍 How It Works

1. **User Query** – Submit a natural language question about global events
2. **Agent Routing** – Gemini determines which signal detection tool to use
3. **Parameterized SQL** – Tools.yaml defines safe, parameterized BigQuery queries
4. **Data Analysis** – Queries run on GDELT dataset with anomaly detection
5. **Result Formatting** – Structured results with countries, metrics, and change percentages
6. **AI Explanation** – Gemini generates concise, analytical insights

## 📚 Data Source

- **Dataset:** [GDELT Global Event Database](https://www.gdeltproject.org/)
- **Location:** `gdelt-bq.gdeltv2.events_partitioned` in BigQuery
- **Coverage:** Real-time global event data
- **Countries:** Represented as ISO-3 country codes

## ⚠️ Important Notes

- **GDELT Codes:** Country outputs appear as ISO-3 country codes (not names by default)
- **BigQuery Costs:** Queries are optimized but monitor your GCP billing
- **Baseline Period:** Default 7-day baseline for anomalies (configurable)
- **Data Freshness:** Updates daily with ~24-hour latency

## 🛠️ Development

### Adding New Detection Tools

1. Create a new tool definition in [tools.yaml](tools.yaml):
   ```yaml
   kind: tools
   name: detect-your-signal
   type: bigquery-sql
   description: Your description
   parameters: [...]
   statement: |
     SELECT ... FROM gdelt-bq.gdeltv2.events_partitioned ...
   ```

2. Update agent instructions in [signalens/agent.py](signalens/agent.py)

3. Test by querying the agent with relevant keywords


## 🐛 Troubleshooting

| Issue | Solution |
|-------|----------|
| `TOOLBOX_URL not configured` | Set `TOOLBOX_URL` in `.env` or ensure toolbox is running on `http://127.0.0.1:5000` |
| `BigQuery permission denied` | Verify GCP credentials: `gcloud auth application-default login` |
| `No results returned` | Verify GDELT data availability for the date range queried |
| `Slow queries` | BigQuery may be scanning large partitions; results improve after initial runs |

## 📄 License

This project is licensed under the MIT License – see [LICENSE](LICENSE) file for details.

## 📧 Contact

Questions or suggestions? Open an issue or reach out!

---

**Built with:** Google ADK • Gemini 2.5 • BigQuery • Python 3.11+