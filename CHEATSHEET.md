# 💎 Wealth Intelligence System - Command Cheatsheet

Quick reference for all commands and common tasks.

---

## 🚀 Launch Commands

```bash
# Web UI (Primary)
streamlit run main.py

# API Server
python main.py --mode api

# CLI
python main.py --mode cli
```

---

## 📦 Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python -c "from utils.database import initialize_wealth_database; initialize_wealth_database()"
```

---

## 🧪 Testing

```bash
# Run all tests
cd pytest
pytest tests.py -v

# Run tests with HTML report
bash run.sh

# Run specific test class
pytest tests.py::TestSampleData -v

# Run specific test
pytest tests.py::TestSampleData::test_client_data_wc001 -v
```

---

## 🔌 API Commands

```bash
# Start API server
python main.py --mode api

# Test health endpoint
curl http://localhost:8085/

# Wealth assessment
curl -X POST http://localhost:8085/assess-wealth \
  -H "Content-Type: application/json" \
  -d '{"client_id": "WC001"}'

# Develop strategy
curl -X POST http://localhost:8085/develop-strategy \
  -H "Content-Type: application/json" \
  -d '{"client_id": "WC001"}'

# View API docs
# Open: http://localhost:8085/docs
```

---

## 🗄️ Database Commands

```python
# Python shell commands

# Initialize database
from utils.database import initialize_wealth_database
initialize_wealth_database()

# Query clients
from utils.database import execute_query
clients = execute_query("SELECT * FROM clients")

# Insert client
from utils.database import execute_insert
execute_insert(
    "INSERT INTO clients (name, email) VALUES (?, ?)",
    ("John Doe", "john@example.com")
)

# Get connection
from utils.database import get_db_connection
conn = get_db_connection()
```

---

## 🤖 Using AI Agents

```python
# Import orchestrator
from agents import WealthOrchestrator
orchestrator = WealthOrchestrator()

# Get client data
from main import get_sample_client_data
client_data = get_sample_client_data("WC001")

# Run assessment
assessment = orchestrator.assess_wealth(client_data)
print(assessment)

# Run strategy
strategy = orchestrator.develop_wealth_strategy(client_data)
print(strategy)

# Run preservation
preservation = orchestrator.analyze_preservation_needs(client_data)
print(preservation)

# Run legacy
legacy = orchestrator.create_legacy_plan(client_data)
print(legacy)

# Run all
results = orchestrator.comprehensive_wealth_review(client_data)
print(results['assessment'])
print(results['strategy'])
print(results['preservation'])
print(results['legacy'])
```

---

## 🔧 Configuration

```bash
# View current config
python -c "from config import settings; print(f'Model: {settings.AGENT_MODEL}'); print(f'Port: {settings.API_PORT}')"

# Set environment variables
export GEMINI_API_KEY=your_key_here
export API_PORT=8085
export DEBUG=True

# Or edit .env file
nano .env
```

---

## ✅ Validation

```python
# Email validation
from utils.validators import validate_email
is_valid, error = validate_email("test@example.com")

# Client data validation
from utils.validators import validate_client_data
client = {"name": "John", "email": "john@example.com"}
is_valid, error = validate_client_data(client)

# Numeric validation
from utils.validators import validate_numeric
is_valid, error = validate_numeric(100, min_val=0, max_val=1000)
```

---

## 📊 Sample Data

```python
# Get sample client
from main import get_sample_client_data

# Client WC001 - Alexander Wellington ($45M)
client1 = get_sample_client_data("WC001")

# Client WC002 - Victoria Harrington ($72M)
client2 = get_sample_client_data("WC002")

# Access data
print(f"Net Worth: ${client1['net_worth']:,}")
print(f"Risk: {client1['risk_tolerance']}")
print(f"Assets: {client1['asset_breakdown']}")
```

---

## 🎯 Human Intervention

```python
# Approval Manager
from human_intervention import ApprovalManager
approval_mgr = ApprovalManager()

# Submit for approval
approval_id = approval_mgr.submit_for_approval(
    client_id=1,
    request_type="wealth_strategy",
    recommendation_summary="AI-generated strategy",
    priority="high"
)

# Get pending approvals
pending = approval_mgr.get_pending_approvals()

# Approve recommendation
approval_mgr.approve_recommendation(
    approval_id=1,
    advisor_id=1,
    notes="Looks good"
)

# Feedback Handler
from human_intervention import FeedbackHandler
feedback_handler = FeedbackHandler()

# Submit feedback
feedback_id = feedback_handler.submit_feedback(
    client_id=1,
    feedback_type="rating",
    content="Great analysis",
    rating=5
)

# Get feedback
feedback = feedback_handler.get_client_feedback(client_id=1)
```

---

## 🔍 Common Python Tasks

```python
# Import everything
import sys
sys.path.append('Project')

from config import settings
from utils import *
from agents import WealthOrchestrator
from human_intervention import ApprovalManager, FeedbackHandler
from main import get_sample_client_data

# Quick client analysis
orchestrator = WealthOrchestrator()
client = get_sample_client_data("WC001")
result = orchestrator.assess_wealth(client)
print(result)

# Initialize database
initialize_wealth_database()

# Validate data
is_valid, error = validate_email("test@example.com")
print(f"Valid: {is_valid}, Error: {error}")
```

---

## 📝 Logging

```python
# Set up logger
from utils.logger import setup_logger
logger = setup_logger(__name__)

# Log messages
logger.debug("Debug message")
logger.info("Info message")
logger.warning("Warning message")
logger.error("Error message")

# Change log level in .env
# LOG_LEVEL=DEBUG
# LOG_LEVEL=INFO
# LOG_LEVEL=WARNING
# LOG_LEVEL=ERROR
```

---

## 🔧 Troubleshooting Commands

```bash
# Check Python version
python --version  # Should be 3.11+

# Check installed packages
pip list | grep -E "agno|streamlit|fastapi|google-generativeai"

# Reinstall dependencies
pip install -r requirements.txt --upgrade

# Clear Python cache
find . -type d -name __pycache__ -exec rm -rf {} +
find . -type f -name "*.pyc" -delete

# Check if ports are in use
# Linux/Mac:
lsof -i :8501  # Streamlit
lsof -i :8085  # API

# Windows:
netstat -ano | findstr :8501
netstat -ano | findstr :8085

# Reinitialize database
rm wealth.db
python -c "from utils.database import initialize_wealth_database; initialize_wealth_database()"
```

---

## 📊 Quick Analysis Script

```python
#!/usr/bin/env python3
"""Quick wealth analysis script"""

import sys
sys.path.append('Project')

from agents import WealthOrchestrator
from main import get_sample_client_data

# Get client
client_id = sys.argv[1] if len(sys.argv) > 1 else "WC001"
client = get_sample_client_data(client_id)

# Run analysis
print(f"\nAnalyzing {client['name']}...")
print(f"Net Worth: ${client['net_worth']:,}\n")

orchestrator = WealthOrchestrator()
assessment = orchestrator.assess_wealth(client)

print("=== WEALTH ASSESSMENT ===")
print(assessment)

# Save as: quick_analyze.py
# Run: python quick_analyze.py WC001
```

---

## 🎨 Streamlit Tips

```bash
# Run on different port
streamlit run main.py --server.port 8502

# Run without browser opening
streamlit run main.py --server.headless true

# Clear cache
# In app: Press 'C' then 'Enter'

# View config
streamlit config show

# Enable wide mode by default
# Add to .streamlit/config.toml:
# [server]
# maxUploadSize = 200
```

---

## 🔐 Security Checklist

```bash
# Check API key is set
env | grep GEMINI_API_KEY

# Verify .env is not committed (should be in .gitignore)
cat .gitignore | grep .env

# Check file permissions
chmod 600 .env  # Make .env readable only by owner

# Verify no hardcoded secrets
grep -r "sk-" .
grep -r "api_key" . --exclude-dir=venv
```

---

## 📈 Performance Tips

```python
# Profile code
import cProfile
import pstats

profiler = cProfile.Profile()
profiler.enable()

# Your code here
orchestrator = WealthOrchestrator()
orchestrator.assess_wealth(client_data)

profiler.disable()
stats = pstats.Stats(profiler)
stats.sort_stats('cumtime')
stats.print_stats(10)

# Time operations
import time
start = time.time()
# Your code
end = time.time()
print(f"Execution time: {end - start:.2f}s")
```

---

## 🎯 Client IDs

- **WC001** - Alexander Wellington ($45M, Moderate risk)
- **WC002** - Victoria Harrington ($72M, Aggressive risk)

---

## 📁 Important Files

| File | Purpose |
|------|---------|
| `main.py` | Main application |
| `config.py` | Configuration |
| `.env` | Environment variables |
| `requirements.txt` | Dependencies |
| `agents/orchestrator.py` | Agent coordinator |
| `utils/database.py` | Database ops |
| `pytest/tests.py` | Test suite |
| `README.md` | Documentation |

---

## 🔗 URLs

- **Web UI**: http://localhost:8501
- **API**: http://localhost:8085
- **API Docs**: http://localhost:8085/docs
- **Redoc**: http://localhost:8085/redoc

---

## 💡 Quick Tips

1. **Always start with** `streamlit run main.py` for best experience
2. **Use WC001** for moderate risk profile examples
3. **Use WC002** for aggressive growth examples
4. **Run tests** before making changes
5. **Check logs** when debugging issues
6. **Read README.md** for detailed documentation
7. **Use QUICKSTART.md** for getting started
8. **Refer to ARCHITECTURE.md** for design details

---

**Pro Tip**: Save this cheatsheet as a bookmark for quick reference!
