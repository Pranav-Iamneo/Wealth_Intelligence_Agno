# 💎 Wealth Intelligence System

> AI-powered wealth management platform for ultra-high-net-worth individuals and families

A sophisticated multi-agent AI system built with **Google Gemini 2.0 Flash** and the **Agno framework** to provide comprehensive wealth analysis, strategy development, preservation planning, and legacy management.

---

## 🌟 Features

### Multi-Agent AI Architecture
- **Wealth Assessment Agent** - Comprehensive portfolio analysis and benchmarking
- **Wealth Strategy Agent** - Growth optimization and tax-efficient strategies
- **Wealth Preservation Agent** - Risk management and asset protection
- **Legacy Planning Agent** - Estate planning and philanthropic strategies

### Three User Interfaces
1. **Streamlit Web UI** - Interactive dashboard with visualizations
2. **FastAPI REST API** - Programmatic access for integrations
3. **Command Line Interface** - Terminal-based interaction

### Advanced Capabilities
- ✅ Multi-generational wealth planning
- ✅ Tax optimization strategies
- ✅ Concentration risk analysis
- ✅ Estate and succession planning
- ✅ Human-in-the-loop approval workflows
- ✅ Client feedback tracking
- ✅ Comprehensive reporting

---

## 📋 Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [Usage Guide](#usage-guide)
- [API Reference](#api-reference)
- [Database Schema](#database-schema)
- [Testing](#testing)
- [Configuration](#configuration)
- [Project Structure](#project-structure)

---

## 🚀 Installation

### Prerequisites
- Python 3.11 or higher
- Google Gemini API key ([Get one here](https://ai.google.dev/))

### Step 1: Clone or Navigate to Project
```bash
cd wealth_intelligence/Project
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Environment
```bash
# Copy .env template and add your API key
cp .env .env.local

# Edit .env and add your Gemini API key
GEMINI_API_KEY=your_api_key_here
```

### Step 4: Initialize Database
```bash
python -c "from utils.database import initialize_wealth_database; initialize_wealth_database()"
```

---

## ⚡ Quick Start

### Launch Streamlit Web Interface (Recommended)
```bash
streamlit run main.py
```
Then open http://localhost:8501 in your browser.

### Launch FastAPI Server
```bash
python main.py --mode api
```
API available at http://localhost:8085

### Launch CLI
```bash
python main.py --mode cli
```

---

## 🏗️ Architecture

### Multi-Layer Architecture

```
┌─────────────────────────────────────────────────────────┐
│  PRESENTATION LAYER                                     │
│  ├─ Streamlit Web UI (8 Pages)                          │
│  ├─ FastAPI REST API                                    │
│  └─ CLI Interface                                       │
├─────────────────────────────────────────────────────────┤
│  BUSINESS LOGIC LAYER                                   │
│  ├─ WealthOrchestrator (Multi-Agent Coordinator)       │
│  ├─ ApprovalManager (Human Oversight)                   │
│  └─ FeedbackHandler (Client Feedback)                   │
├─────────────────────────────────────────────────────────┤
│  AI AGENT LAYER (Powered by Gemini 2.0 Flash)          │
│  ├─ Wealth Assessment Agent                             │
│  ├─ Wealth Strategy Agent                               │
│  ├─ Wealth Preservation Agent                           │
│  └─ Legacy Planning Agent                               │
├─────────────────────────────────────────────────────────┤
│  UTILITY LAYER                                          │
│  ├─ Database Operations (SQLite)                        │
│  ├─ Validators (Input Validation)                       │
│  └─ Logger (JSON Logging)                               │
├─────────────────────────────────────────────────────────┤
│  DATA LAYER                                             │
│  └─ SQLite Database (9 Tables)                          │
└─────────────────────────────────────────────────────────┘
```

### AI Agents

**1. Wealth Assessment Agent**
- Total wealth evaluation across all asset classes
- Concentration risk analysis
- Performance benchmarking
- Risk-adjusted return calculation

**2. Wealth Strategy Agent**
- Asset allocation optimization
- Tax-efficient structuring
- Alternative investment recommendations
- Liquidity management strategies

**3. Wealth Preservation Agent**
- Asset protection analysis
- Insurance coverage review
- Business succession risk mitigation
- Hedging and downside protection

**4. Legacy Planning Agent**
- Estate planning structures
- Wealth transfer strategies
- Succession planning roadmaps
- Philanthropic giving strategies

---

## 📖 Usage Guide

### Web Interface Navigation

**Dashboard**
- Net worth overview and metrics
- Asset allocation visualization
- Top holdings analysis
- Wealth goals progress tracking

**Wealth Assessment**
- Generate comprehensive portfolio analysis
- Review asset concentration
- Benchmark against peers
- Identify strengths and vulnerabilities

**Growth Strategy**
- Develop customized wealth growth plan
- Receive asset allocation recommendations
- Get tax optimization strategies
- Submit strategies for advisor approval

**Wealth Preservation**
- Analyze protection needs
- Review insurance coverage
- Identify risk exposures
- Get risk mitigation recommendations

**Legacy Planning**
- Create estate planning strategy
- Design wealth transfer plan
- Develop business succession roadmap
- Build philanthropic framework

**Comprehensive Review**
- Run all 4 AI agents in sequence
- Generate complete wealth analysis
- Review all recommendations together
- Export comprehensive report

### API Usage Examples

**Wealth Assessment**
```bash
curl -X POST http://localhost:8085/assess-wealth \
  -H "Content-Type: application/json" \
  -d '{"client_id": "WC001"}'
```

**Strategy Development**
```bash
curl -X POST http://localhost:8085/develop-strategy \
  -H "Content-Type: application/json" \
  -d '{"client_id": "WC001"}'
```

### CLI Usage

```bash
python main.py --mode cli

# Follow menu prompts:
# 1. Wealth Assessment
# 2. Growth Strategy
# 3. Preservation Analysis
# 4. Legacy Planning
# 5. Comprehensive Review
# 6. Exit
```

---

## 🔌 API Reference

### Endpoints

#### `GET /`
Health check endpoint
```json
{
  "message": "Wealth Intelligence API",
  "version": "1.0.0"
}
```

#### `POST /assess-wealth`
Generate wealth assessment
- **Request Body**: `{"client_id": "string"}`
- **Response**: `{"client_id": "string", "assessment": "string"}`

#### `POST /develop-strategy`
Create wealth strategy
- **Request Body**: `{"client_id": "string"}`
- **Response**: `{"client_id": "string", "strategy": "string"}`

---

## 🗄️ Database Schema

### Core Tables

**clients**
- Client profiles and basic information
- Net worth, risk tolerance, wealth tier

**wealth_holdings**
- Comprehensive asset tracking
- Real estate, businesses, collectibles, etc.

**investment_portfolios**
- Traditional investments
- Stocks, bonds, funds, alternatives

**wealth_goals**
- Long-term wealth objectives
- Target amounts and timelines

**wealth_transactions**
- Wealth movement tracking
- Acquisitions, dispositions, transfers

**risk_assessments**
- Risk analysis results
- Concentration, liquidity, market risk

**estate_plans**
- Estate planning structures
- Trust details, succession plans

**wealth_advisors**
- Professional relationships
- Advisor information and specializations

**client_advisors**
- Client-advisor mapping
- Relationship types and status

**approval_requests** (created dynamically)
- Approval workflow tracking
- Pending recommendations

**client_feedback** (created dynamically)
- Client feedback collection
- Ratings and comments

**recommendation_implementation** (created dynamically)
- Implementation tracking
- Outcomes and lessons learned

---

## 🧪 Testing

### Run Test Suite

```bash
cd pytest
pytest tests.py -v
```

### Run Tests with HTML Report

```bash
cd pytest
bash run.sh

# View test_report.html in browser
```

### Test Coverage

- ✅ Sample data validation (4 tests)
- ✅ Input validators (4 tests)
- ✅ Wealth calculations (4 tests)
- ✅ Risk analysis (3 tests)
- ✅ Database operations (2 tests)
- ✅ Orchestrator functions (4 tests)
- ✅ Scenario analysis (3 tests)

**Total: 24 comprehensive tests**

---

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# AI Configuration
GEMINI_API_KEY=your_api_key_here

# Server Configuration
API_HOST=localhost
API_PORT=8085

# Database Configuration
DATABASE=wealth.db

# Application Settings
DEBUG=False
LOG_LEVEL=INFO

# Wealth-specific Settings
DEFAULT_CURRENCY=USD
RISK_FREE_RATE=0.04
MARKET_RETURN=0.10
```

### Configuration Class (config.py)

All settings are centralized in the `Settings` class:
- Loads from environment variables
- Provides defaults for all values
- Validation on startup

---

## 📁 Project Structure

```
wealth_intelligence/
├── Project/
│   ├── agents/                      # AI Agent Layer
│   │   ├── __init__.py
│   │   ├── wealth_assessment_agent.py
│   │   ├── wealth_strategy_agent.py
│   │   ├── wealth_preservation_agent.py
│   │   ├── legacy_planning_agent.py
│   │   └── orchestrator.py
│   │
│   ├── utils/                       # Utility Layer
│   │   ├── __init__.py
│   │   ├── database.py              # Database operations
│   │   ├── logger.py                # Logging configuration
│   │   └── validators.py            # Input validation
│   │
│   ├── human_intervention/          # Human-in-Loop
│   │   ├── __init__.py
│   │   ├── approval_manager.py      # Approval workflows
│   │   └── feedback_handler.py      # Feedback collection
│   │
│   ├── main.py                      # Main application
│   ├── config.py                    # Configuration
│   ├── requirements.txt             # Dependencies
│   └── .env                         # Environment variables
│
├── pytest/
│   ├── tests.py                     # Test suite
│   └── run.sh                       # Test runner
│
└── README.md                        # This file
```

---

## 🎯 Sample Clients

### WC001 - Alexander Wellington
- **Net Worth**: $45M
- **Profile**: 52-year-old married with 3 children
- **Focus**: Business succession, estate planning
- **Risk Tolerance**: Moderate
- **Key Holdings**: Family business (40%), real estate, equities

### WC002 - Victoria Harrington
- **Net Worth**: $72M
- **Profile**: 48-year-old divorced with 2 children
- **Focus**: Aggressive growth, impact investing
- **Risk Tolerance**: Aggressive
- **Key Holdings**: Tech stocks, PE funds, hedge funds

---

## 🛠️ Technology Stack

| Component | Technology |
|-----------|-----------|
| AI/LLM | Google Gemini 2.0 Flash |
| Framework | Agno >=0.1.0 |
| Web UI | Streamlit >=1.28.0 |
| API | FastAPI >=0.104.0 |
| Server | Uvicorn >=0.24.0 |
| Database | SQLite 3 |
| Testing | Pytest >=7.4.0 |
| Visualization | Plotly >=5.17.0 |
| Language | Python 3.11+ |

---

## 🔐 Security Considerations

- API keys stored in environment variables
- Input validation on all user data
- SQL injection protection via parameterized queries
- Human approval required for critical recommendations
- Audit trail via database logging

---

## 📊 Key Metrics

- **4** Specialized AI agents
- **9** Core database tables
- **8** Streamlit UI pages
- **24** Comprehensive tests
- **3** User interfaces (Web, API, CLI)
- **2** Sample client profiles

---

## 🚧 Future Enhancements

- [ ] Real-time market data integration
- [ ] Multi-currency support
- [ ] Advanced portfolio optimization algorithms
- [ ] Machine learning for predictive analytics
- [ ] Mobile application
- [ ] Integration with financial institutions
- [ ] Advanced data visualization and reporting
- [ ] Multi-language support

---

## 📝 License

This project is part of the Agno framework examples.

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add/update tests
5. Submit a pull request

---

## 💡 Support

For issues, questions, or suggestions:
- Create an issue in the repository
- Review existing documentation
- Check test cases for usage examples

---

## 🙏 Acknowledgments

- **Agno Framework** - Multi-agent orchestration
- **Google Gemini** - AI/LLM capabilities
- **Streamlit** - Rapid UI development
- **FastAPI** - Modern API framework

---

**Built with ❤️ for wealth management professionals and ultra-high-net-worth families**
