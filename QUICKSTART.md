# 💎 Wealth Intelligence System - Quick Start Guide

Get up and running with the Wealth Intelligence System in under 5 minutes!

---

## 📦 Prerequisites

- Python 3.11 or higher installed
- Google Gemini API key ([Get one free here](https://ai.google.dev/))
- Terminal/Command Prompt access

---

## ⚡ Installation (3 Steps)

### Step 1: Navigate to Project
```bash
cd wealth_intelligence/Project
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- Agno framework (AI agents)
- Streamlit (Web UI)
- FastAPI (REST API)
- Google Gemini AI
- Database & utilities

### Step 3: Configure API Key
```bash
# Edit the .env file
nano .env   # or use any text editor

# Add your Gemini API key:
GEMINI_API_KEY=your_actual_api_key_here
```

**That's it! You're ready to go!**

---

## 🚀 Launch the Application

### Option 1: Web Interface (Recommended)

```bash
streamlit run main.py
```

**What you'll see:**
- Server starts on http://localhost:8501
- Browser opens automatically
- Beautiful dashboard with charts
- 8 interactive pages to explore

**First steps in the UI:**
1. Select a client from the sidebar (WC001 or WC002)
2. Visit the "Dashboard" to see wealth overview
3. Click "Wealth Assessment" and generate your first AI analysis
4. Explore other pages: Strategy, Preservation, Legacy Planning

### Option 2: API Server

```bash
python main.py --mode api
```

**What you'll see:**
- API server starts on http://localhost:8085
- Swagger docs at http://localhost:8085/docs
- Ready for programmatic access

**Test the API:**
```bash
curl http://localhost:8085/

# Or use the interactive docs at /docs
```

### Option 3: Command Line

```bash
python main.py --mode cli
```

**What you'll see:**
- Text-based menu interface
- Options 1-6 for different analyses
- Client selection prompts
- AI-generated reports in terminal

---

## 🎯 Your First Wealth Assessment

### Via Web UI

1. **Launch**: `streamlit run main.py`
2. **Select Client**: Choose "WC001 - Alexander Wellington" from sidebar
3. **Navigate**: Click "Wealth Assessment" in sidebar
4. **Generate**: Click the blue "🔍 Generate Wealth Assessment" button
5. **Wait**: AI agents analyze the portfolio (10-30 seconds)
6. **Review**: Read the comprehensive assessment

**What you'll get:**
- Total wealth evaluation
- Asset concentration analysis
- Diversification assessment
- Risk-adjusted returns
- Strengths and vulnerabilities
- Actionable recommendations

### Via API

```bash
# Start API server
python main.py --mode api

# In another terminal:
curl -X POST http://localhost:8085/assess-wealth \
  -H "Content-Type: application/json" \
  -d '{"client_id": "WC001"}'
```

### Via CLI

```bash
python main.py --mode cli

# Follow prompts:
# > Select option: 1
# > Enter client ID: WC001
# > Wait for analysis...
```

---

## 📊 Sample Clients

The system comes with 2 pre-configured wealthy clients:

### WC001 - Alexander Wellington
- **Net Worth**: $45 million
- **Age**: 52, married, 3 children
- **Risk**: Moderate
- **Focus**: Business succession, estate planning
- **Assets**: Family business, real estate, equities

### WC002 - Victoria Harrington
- **Net Worth**: $72 million
- **Age**: 48, divorced, 2 children
- **Risk**: Aggressive
- **Focus**: Growth, impact investing
- **Assets**: Tech stocks, PE funds, real estate

---

## 🧭 Navigating the Web UI

### 8 Interactive Pages:

1. **Dashboard**
   - Net worth overview
   - Asset allocation pie chart
   - Top holdings bar chart
   - Wealth goals progress

2. **Wealth Assessment**
   - AI-powered portfolio analysis
   - Comprehensive wealth evaluation
   - Risk and return metrics

3. **Growth Strategy**
   - Customized wealth growth plans
   - Asset allocation recommendations
   - Tax optimization strategies

4. **Wealth Preservation**
   - Risk management analysis
   - Asset protection strategies
   - Insurance coverage review

5. **Legacy Planning**
   - Estate planning recommendations
   - Wealth transfer strategies
   - Succession planning

6. **Comprehensive Review**
   - All 4 AI agents working together
   - Complete wealth analysis
   - Full report generation

7. **Client Management**
   - Client profiles
   - Feedback submission
   - Approval workflows

8. **Settings**
   - System configuration
   - Database management
   - API settings

---

## 🎨 Key Features to Try

### 1. Generate All Four Analyses
Visit each specialized page and generate:
- ✅ Wealth Assessment
- ✅ Growth Strategy
- ✅ Preservation Plan
- ✅ Legacy Planning

### 2. Run Comprehensive Review
- Go to "Comprehensive Review" page
- Click "🚀 Launch Full Wealth Review"
- Watch progress bar as all 4 agents execute
- Review results in tabbed interface

### 3. Submit for Approval
- Generate any recommendation
- Click "📋 Submit for Advisor Review"
- Check "Client Management" → "Approvals" tab
- See pending approval with tracking ID

### 4. Provide Feedback
- Go to "Client Management" → "Feedback" tab
- Select feedback type
- Rate 1-5 stars
- Submit your feedback

### 5. Compare Clients
- Switch between WC001 and WC002 in sidebar
- Compare risk profiles
- Compare recommendations
- Notice how AI adapts to different situations

---

## 🛠️ Troubleshooting

### "Module not found" errors
```bash
# Make sure you installed dependencies
pip install -r requirements.txt
```

### "API key not set" error
```bash
# Check your .env file
cat .env

# Make sure GEMINI_API_KEY is set
# No spaces around the = sign
GEMINI_API_KEY=your_key_here
```

### Streamlit won't start
```bash
# Check if port 8501 is in use
# Try a different port:
streamlit run main.py --server.port 8502
```

### API server won't start
```bash
# Check if port 8085 is in use
# Edit .env and change API_PORT:
API_PORT=8086
```

### Database errors
```bash
# Reinitialize the database
python -c "from utils.database import initialize_wealth_database; initialize_wealth_database()"
```

### Slow AI responses
- Normal for first request (cold start)
- Subsequent requests are faster
- Gemini 2.0 Flash is optimized for speed
- Network latency may vary

---

## 📚 Next Steps

### Learn More
- Read the full [README.md](README.md)
- Study the [ARCHITECTURE.md](Project/ARCHITECTURE.md)
- Review [test cases](pytest/tests.py) for examples

### Run Tests
```bash
cd pytest
pytest tests.py -v
```

### Customize for Your Needs
- Add your own client data
- Modify AI agent prompts
- Customize the UI
- Add new database fields
- Integrate with your systems

### Deploy to Production
- Set up HTTPS
- Use PostgreSQL instead of SQLite
- Add authentication
- Configure logging
- Set up monitoring

---

## 💡 Tips & Best Practices

### Getting the Best AI Results
- Provide complete client data
- Include specific wealth goals
- Add context about risk concerns
- Be specific about timeframes

### Using the System Efficiently
- Start with Dashboard for overview
- Run Comprehensive Review for new clients
- Use individual agents for specific questions
- Save important reports for reference

### Managing Approvals
- Set priority levels appropriately
- Add detailed notes for reviewers
- Review pending items regularly
- Track implementation outcomes

### Collecting Feedback
- Request feedback after implementation
- Use ratings to track satisfaction
- Follow up on clarification requests
- Analyze feedback trends

---

## 🎯 Common Use Cases

### For Wealth Advisors
1. Client onboarding → Comprehensive Review
2. Quarterly review → Wealth Assessment
3. Strategy update → Growth Strategy
4. Risk review → Wealth Preservation
5. Estate planning → Legacy Planning

### For Family Offices
1. Portfolio oversight → Dashboard monitoring
2. Strategy development → Growth Strategy
3. Risk management → Preservation Analysis
4. Succession planning → Legacy Planning
5. Performance tracking → Comprehensive Reviews

### For High-Net-Worth Individuals
1. Wealth check-up → Wealth Assessment
2. Growth planning → Strategy Development
3. Protection review → Preservation Analysis
4. Estate planning → Legacy Planning
5. Regular monitoring → Dashboard

---

## 📞 Getting Help

### Documentation
- [README.md](README.md) - Full documentation
- [ARCHITECTURE.md](Project/ARCHITECTURE.md) - System design
- Code comments - Inline documentation

### Testing
- Review test cases for usage examples
- Tests demonstrate all features
- Run tests to verify installation

### Issues
- Check configuration first
- Review logs for errors
- Test with sample clients
- Verify API key is valid

---

## 🎉 Success Checklist

After following this guide, you should be able to:

- ✅ Launch the Streamlit web interface
- ✅ View the dashboard with client data
- ✅ Generate a wealth assessment
- ✅ Create a growth strategy
- ✅ Run a comprehensive review
- ✅ Submit recommendations for approval
- ✅ Provide client feedback
- ✅ Access the API (if using API mode)
- ✅ Navigate all 8 web pages
- ✅ Switch between sample clients

**If you can do all of the above, you're ready to use the Wealth Intelligence System!**

---

## 🚀 You're Ready!

The Wealth Intelligence System is now at your fingertips. Start by exploring the Dashboard, generate your first AI-powered wealth assessment, and discover how AI can transform wealth management.

**Happy wealth management! 💎**

---

*For detailed information, see [README.md](README.md)*
*For architecture details, see [ARCHITECTURE.md](Project/ARCHITECTURE.md)*
