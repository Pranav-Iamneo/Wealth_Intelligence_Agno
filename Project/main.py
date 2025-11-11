"""
Wealth Intelligence System - Main Application
Multi-interface wealth management platform with AI-powered insights.

Supports:
- Streamlit Web UI
- FastAPI REST API
- Command Line Interface
"""

import sys
import argparse
from typing import Dict, Any
from config import settings
from utils import initialize_wealth_database, setup_logger
from agents import WealthOrchestrator
from human_intervention import ApprovalManager, FeedbackHandler

logger = setup_logger(__name__)


# ===== SAMPLE DATA GENERATORS =====

def get_sample_client_data(client_id: str = "WC001") -> Dict[str, Any]:
    """Generate sample client data for demonstrations."""

    profiles = {
        "WC001": {
            "id": 1,
            "name": "Alexander Wellington",
            "email": "alex.wellington@email.com",
            "age": 52,
            "client_type": "individual",
            "marital_status": "married",
            "heirs": "3 children (ages 18, 21, 24)",
            "net_worth": 45000000,
            "annual_income": 2500000,
            "annual_expenses": 800000,
            "tax_bracket": "37%",
            "risk_tolerance": "moderate",
            "investment_horizon": "long-term (15+ years)",
            "wealth_tier": "ultra-high-net-worth",
            "total_assets": 48500000,
            "liabilities": 3500000,
            "emergency_reserve": 2000000,
            "asset_breakdown": {
                "public_equities": 15000000,
                "private_equity": 8000000,
                "real_estate": 12000000,
                "business_interests": 10000000,
                "fixed_income": 2000000,
                "cash_equivalents": 1500000
            },
            "holdings": [
                {"name": "Technology Stock Portfolio", "category": "Equities", "value": 8000000},
                {"name": "Commercial Real Estate", "category": "Real Estate", "value": 7000000},
                {"name": "Private Equity Fund III", "category": "Private Equity", "value": 5000000},
                {"name": "Family Business (40% stake)", "category": "Business", "value": 10000000},
                {"name": "Residential Properties (3)", "category": "Real Estate", "value": 5000000}
            ],
            "wealth_goals": [
                {"name": "Retirement Wealth Preservation", "target": 40000000, "timeline": "15 years"},
                {"name": "Education Trust for Grandchildren", "target": 5000000, "timeline": "10 years"},
                {"name": "Charitable Foundation", "target": 10000000, "timeline": "20 years"}
            ],
            "legacy_goals": [
                "Establish family foundation for education",
                "Successful business succession to next generation",
                "Create perpetual wealth for descendants"
            ],
            "current_strategy": "Balanced growth with wealth preservation focus",
            "risk_concerns": [
                "Business concentration risk (22% of net worth)",
                "Limited geographic diversification",
                "Estate tax exposure"
            ],
            "concentration_risks": [
                "Single business represents 22% of wealth",
                "Real estate concentrated in one metro area"
            ],
            "family_structure": "Married with 3 adult children",
            "business_interests": "40% ownership in manufacturing company valued at $25M",
            "current_estate_plan": "Basic will and revocable trust (5 years old)",
            "trust_structures": "One revocable living trust",
            "succession_plan": "Informal discussions with eldest son",
            "charitable_intent": "Strong - planning major giving",
            "charitable_causes": ["Education", "Healthcare", "Arts"],
            "annual_giving": 150000,
            "business_details": "Manufacturing company, $60M revenue, 150 employees",
            "insurance_coverage": 5000000,
            "protection_structures": "Basic LLC for real estate",
            "primary_assets": ["Business ownership", "Real estate portfolio", "Equity investments"]
        },
        "WC002": {
            "id": 2,
            "name": "Victoria Harrington",
            "email": "victoria.harrington@email.com",
            "age": 48,
            "client_type": "individual",
            "marital_status": "divorced",
            "heirs": "2 children (ages 15, 17)",
            "net_worth": 72000000,
            "annual_income": 5000000,
            "annual_expenses": 1200000,
            "tax_bracket": "37%",
            "risk_tolerance": "aggressive",
            "investment_horizon": "long-term (20+ years)",
            "wealth_tier": "ultra-high-net-worth",
            "total_assets": 74000000,
            "liabilities": 2000000,
            "emergency_reserve": 3000000,
            "asset_breakdown": {
                "public_equities": 25000000,
                "private_equity": 15000000,
                "hedge_funds": 10000000,
                "real_estate": 15000000,
                "venture_capital": 6000000,
                "cryptocurrency": 3000000
            },
            "holdings": [
                {"name": "Tech Stock Concentration", "category": "Equities", "value": 12000000},
                {"name": "Hedge Fund Portfolio", "category": "Alternatives", "value": 10000000},
                {"name": "PE Fund Commitments", "category": "Private Equity", "value": 15000000},
                {"name": "Luxury Residential Portfolio", "category": "Real Estate", "value": 15000000}
            ],
            "wealth_goals": [
                {"name": "Wealth Growth to $100M", "target": 100000000, "timeline": "10 years"},
                {"name": "Children's Education Trusts", "target": 10000000, "timeline": "5 years"},
                {"name": "Philanthropic Impact Fund", "target": 20000000, "timeline": "15 years"}
            ],
            "legacy_goals": [
                "Create impact investing platform",
                "Establish education endowment",
                "Build multi-generational family wealth"
            ],
            "current_strategy": "Aggressive growth through alternatives and private markets",
            "risk_concerns": [
                "High concentration in technology sector",
                "Illiquidity in private investments",
                "Cryptocurrency volatility"
            ],
            "concentration_risks": [
                "Technology sector represents 40% of liquid wealth",
                "Over 50% in illiquid investments"
            ],
            "family_structure": "Divorced, primary custody of 2 children",
            "business_interests": "Angel investor in 15 startups",
            "current_estate_plan": "Comprehensive plan updated 2 years ago",
            "trust_structures": "Irrevocable life insurance trust, children's trusts",
            "succession_plan": "Trustee succession plan in place",
            "charitable_intent": "Very strong - impact investing focus",
            "charitable_causes": ["Women's empowerment", "Education", "Climate"],
            "annual_giving": 500000,
            "business_details": "Portfolio of startup investments",
            "insurance_coverage": 10000000,
            "protection_structures": "Multiple LLCs, domestic asset protection trust",
            "primary_assets": ["Investment portfolio", "Real estate", "Startup equity"]
        }
    }

    return profiles.get(client_id, profiles["WC001"])


# ===== STREAMLIT WEB INTERFACE =====

def render_streamlit_ui():
    """Launch the Streamlit web interface."""
    try:
        import streamlit as st
        import pandas as pd
        import plotly.express as px
        import plotly.graph_objects as go
    except ImportError:
        logger.error("Streamlit or visualization libraries not installed")
        print("Error: Please install streamlit, pandas, and plotly")
        print("Run: pip install -r requirements.txt")
        return

    # Page configuration
    st.set_page_config(
        page_title="Wealth Intelligence System",
        page_icon="💎",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom CSS
    st.markdown("""
        <style>
        .main-header {
            font-size: 2.5rem;
            font-weight: bold;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 1rem;
        }
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 1.5rem;
            border-radius: 10px;
            color: white;
            text-align: center;
        }
        .recommendation-box {
            background-color: #f0f2f6;
            padding: 1rem;
            border-radius: 8px;
            border-left: 4px solid #667eea;
            margin: 1rem 0;
        }
        .stSelectbox, .stButton {
            margin-top: 1rem;
        }
        </style>
    """, unsafe_allow_html=True)

    # Sidebar navigation
    st.sidebar.markdown("<h1 style='text-align: center;'>💎 Wealth Intelligence</h1>", unsafe_allow_html=True)
    st.sidebar.markdown("---")

    page = st.sidebar.selectbox(
        "Navigate",
        ["Dashboard", "Wealth Assessment", "Growth Strategy", "Wealth Preservation",
         "Legacy Planning", "Comprehensive Review", "Client Management", "Settings"]
    )

    # Client selector
    client_id = st.sidebar.selectbox(
        "Select Client",
        ["WC001 - Alexander Wellington", "WC002 - Victoria Harrington"],
        key="client_selector"
    )
    client_code = client_id.split(" - ")[0]

    # Initialize components
    if 'orchestrator' not in st.session_state:
        st.session_state.orchestrator = WealthOrchestrator()
        st.session_state.approval_mgr = ApprovalManager()
        st.session_state.feedback_handler = FeedbackHandler()

    orchestrator = st.session_state.orchestrator
    client_data = get_sample_client_data(client_code)

    # ===== PAGE: DASHBOARD =====
    if page == "Dashboard":
        st.markdown("<div class='main-header'>Wealth Intelligence Dashboard</div>", unsafe_allow_html=True)

        # Client overview
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Net Worth", f"${client_data['net_worth']:,.0f}", "+8.2% YoY")
        with col2:
            st.metric("Total Assets", f"${client_data['total_assets']:,.0f}", "+12.5% YoY")
        with col3:
            st.metric("Annual Income", f"${client_data['annual_income']:,.0f}", "+5.1%")
        with col4:
            st.metric("Risk Level", client_data['risk_tolerance'].title(), "Stable")

        st.markdown("---")

        # Asset allocation chart
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Asset Allocation")
            asset_df = pd.DataFrame([
                {"Asset Class": k.replace('_', ' ').title(), "Value": v}
                for k, v in client_data['asset_breakdown'].items()
            ])
            fig = px.pie(asset_df, values='Value', names='Asset Class',
                        title='Portfolio Composition', hole=0.4)
            st.plotly_chart(fig, use_container_width=True)

        with col2:
            st.subheader("Top Holdings")
            holdings_df = pd.DataFrame(client_data['holdings'])
            fig = px.bar(holdings_df, x='value', y='name', orientation='h',
                        title='Largest Holdings by Value', color='category')
            st.plotly_chart(fig, use_container_width=True)

        # Wealth goals progress
        st.subheader("Wealth Goals Progress")
        for goal in client_data['wealth_goals']:
            progress = min(client_data['net_worth'] / goal['target'] * 100, 100)
            st.write(f"**{goal['name']}** - Target: ${goal['target']:,.0f} by {goal['timeline']}")
            st.progress(progress / 100)

    # ===== PAGE: WEALTH ASSESSMENT =====
    elif page == "Wealth Assessment":
        st.markdown("<div class='main-header'>Comprehensive Wealth Assessment</div>", unsafe_allow_html=True)

        st.info(f"**Client:** {client_data['name']} | **Net Worth:** ${client_data['net_worth']:,.0f}")

        if st.button("🔍 Generate Wealth Assessment", type="primary"):
            with st.spinner("AI agents analyzing your wealth portfolio..."):
                assessment = orchestrator.assess_wealth(client_data)
                st.markdown("### AI-Powered Wealth Assessment")
                st.markdown(assessment)

                # Offer to save
                if st.button("💾 Save Assessment Report"):
                    st.success("Assessment saved successfully!")

    # ===== PAGE: GROWTH STRATEGY =====
    elif page == "Growth Strategy":
        st.markdown("<div class='main-header'>Wealth Growth Strategy</div>", unsafe_allow_html=True)

        st.info(f"**Client:** {client_data['name']} | **Growth Goal:** Increase wealth to next tier")

        if st.button("📈 Develop Growth Strategy", type="primary"):
            with st.spinner("AI strategist developing customized wealth growth plan..."):
                strategy = orchestrator.develop_wealth_strategy(client_data)
                st.markdown("### Personalized Wealth Growth Strategy")
                st.markdown(strategy)

                # Approval workflow
                st.markdown("---")
                st.subheader("Advisor Approval Required")
                if st.button("📋 Submit for Advisor Review"):
                    approval_id = st.session_state.approval_mgr.submit_for_approval(
                        client_id=client_data['id'],
                        request_type="wealth_strategy",
                        recommendation_summary="AI-generated wealth growth strategy",
                        full_recommendation=strategy,
                        priority="high"
                    )
                    if approval_id:
                        st.success(f"Submitted for approval! Tracking ID: {approval_id}")

    # ===== PAGE: WEALTH PRESERVATION =====
    elif page == "Wealth Preservation":
        st.markdown("<div class='main-header'>Wealth Preservation & Risk Management</div>", unsafe_allow_html=True)

        st.info(f"**Client:** {client_data['name']} | **Primary Focus:** Asset protection and risk mitigation")

        if st.button("🛡️ Analyze Preservation Needs", type="primary"):
            with st.spinner("AI specialist analyzing wealth preservation requirements..."):
                preservation = orchestrator.analyze_preservation_needs(client_data)
                st.markdown("### Wealth Preservation Strategy")
                st.markdown(preservation)

        # Display current risks
        st.markdown("---")
        st.subheader("Identified Risk Concerns")
        for risk in client_data.get('risk_concerns', []):
            st.warning(f"⚠️ {risk}")

    # ===== PAGE: LEGACY PLANNING =====
    elif page == "Legacy Planning":
        st.markdown("<div class='main-header'>Legacy & Estate Planning</div>", unsafe_allow_html=True)

        st.info(f"**Client:** {client_data['name']} | **Estate Value:** ${client_data['net_worth']:,.0f}")

        col1, col2 = st.columns(2)
        with col1:
            st.metric("Current Estate Plan", client_data.get('current_estate_plan', 'None'))
        with col2:
            st.metric("Annual Charitable Giving", f"${client_data.get('annual_giving', 0):,.0f}")

        if st.button("🏛️ Create Legacy Plan", type="primary"):
            with st.spinner("AI architect designing comprehensive legacy plan..."):
                legacy = orchestrator.create_legacy_plan(client_data)
                st.markdown("### Comprehensive Legacy Plan")
                st.markdown(legacy)

    # ===== PAGE: COMPREHENSIVE REVIEW =====
    elif page == "Comprehensive Review":
        st.markdown("<div class='main-header'>Comprehensive Wealth Review</div>", unsafe_allow_html=True)

        st.warning("⏱️ This process uses all 4 AI agents and may take several minutes.")

        if st.button("🚀 Launch Full Wealth Review", type="primary"):
            progress_bar = st.progress(0)
            status_text = st.empty()

            status_text.text("Assessing wealth portfolio...")
            progress_bar.progress(25)
            assessment = orchestrator.assess_wealth(client_data)

            status_text.text("Developing growth strategy...")
            progress_bar.progress(50)
            strategy = orchestrator.develop_wealth_strategy(client_data)

            status_text.text("Analyzing preservation needs...")
            progress_bar.progress(75)
            preservation = orchestrator.analyze_preservation_needs(client_data)

            status_text.text("Creating legacy plan...")
            progress_bar.progress(90)
            legacy = orchestrator.create_legacy_plan(client_data)

            progress_bar.progress(100)
            status_text.text("Review complete!")

            # Display all results
            tabs = st.tabs(["Assessment", "Strategy", "Preservation", "Legacy"])

            with tabs[0]:
                st.markdown(assessment)

            with tabs[1]:
                st.markdown(strategy)

            with tabs[2]:
                st.markdown(preservation)

            with tabs[3]:
                st.markdown(legacy)

    # ===== PAGE: CLIENT MANAGEMENT =====
    elif page == "Client Management":
        st.markdown("<div class='main-header'>Client Management</div>", unsafe_allow_html=True)

        tab1, tab2, tab3 = st.tabs(["Client Profile", "Feedback", "Approvals"])

        with tab1:
            st.subheader("Client Information")
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"**Name:** {client_data['name']}")
                st.write(f"**Email:** {client_data['email']}")
                st.write(f"**Age:** {client_data['age']}")
                st.write(f"**Client Type:** {client_data['client_type'].title()}")
            with col2:
                st.write(f"**Risk Tolerance:** {client_data['risk_tolerance'].title()}")
                st.write(f"**Wealth Tier:** {client_data['wealth_tier'].replace('_', ' ').title()}")
                st.write(f"**Family:** {client_data['family_structure']}")

        with tab2:
            st.subheader("Submit Feedback")
            feedback_type = st.selectbox("Feedback Type", ["General", "Recommendation", "Service", "Complaint"])
            feedback_content = st.text_area("Your Feedback")
            rating = st.slider("Rating", 1, 5, 3)

            if st.button("Submit Feedback"):
                feedback_id = st.session_state.feedback_handler.submit_feedback(
                    client_id=client_data['id'],
                    feedback_type=feedback_type.lower(),
                    content=feedback_content,
                    rating=rating
                )
                if feedback_id:
                    st.success("Feedback submitted successfully!")

        with tab3:
            st.subheader("Pending Approvals")
            pending = st.session_state.approval_mgr.get_pending_approvals()
            if pending:
                for approval in pending:
                    with st.expander(f"{approval['request_type']} - Priority: {approval['priority']}"):
                        st.write(approval['recommendation_summary'])
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.button("✅ Approve", key=f"approve_{approval['id']}"):
                                st.success("Approved!")
                        with col2:
                            if st.button("❌ Reject", key=f"reject_{approval['id']}"):
                                st.error("Rejected")
            else:
                st.info("No pending approvals")

    # ===== PAGE: SETTINGS =====
    elif page == "Settings":
        st.markdown("<div class='main-header'>System Settings</div>", unsafe_allow_html=True)

        st.subheader("Configuration")
        st.write(f"**Application:** {settings.APP_NAME}")
        st.write(f"**Version:** {settings.APP_VERSION}")
        st.write(f"**AI Model:** {settings.AGENT_MODEL}")
        st.write(f"**Debug Mode:** {settings.DEBUG}")

        st.markdown("---")
        st.subheader("Database Management")
        if st.button("Initialize Database"):
            if initialize_wealth_database():
                st.success("Database initialized successfully!")
            else:
                st.error("Database initialization failed")


# ===== FASTAPI REST API =====

def run_api_server():
    """Launch the FastAPI REST API server."""
    try:
        from fastapi import FastAPI, HTTPException
        from pydantic import BaseModel
        import uvicorn
    except ImportError:
        logger.error("FastAPI or uvicorn not installed")
        print("Error: Please install FastAPI and uvicorn")
        return

    app = FastAPI(title="Wealth Intelligence API", version=settings.APP_VERSION)

    # Request models
    class WealthAssessmentRequest(BaseModel):
        client_id: str

    @app.get("/")
    async def root():
        return {"message": "Wealth Intelligence API", "version": settings.APP_VERSION}

    @app.post("/assess-wealth")
    async def assess_wealth(request: WealthAssessmentRequest):
        try:
            client_data = get_sample_client_data(request.client_id)
            orchestrator = WealthOrchestrator()
            result = orchestrator.assess_wealth(client_data)
            return {"client_id": request.client_id, "assessment": result}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    @app.post("/develop-strategy")
    async def develop_strategy(request: WealthAssessmentRequest):
        try:
            client_data = get_sample_client_data(request.client_id)
            orchestrator = WealthOrchestrator()
            result = orchestrator.develop_wealth_strategy(client_data)
            return {"client_id": request.client_id, "strategy": result}
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

    logger.info(f"Starting API server on {settings.API_HOST}:{settings.API_PORT}")
    uvicorn.run(app, host=settings.API_HOST, port=settings.API_PORT)


# ===== COMMAND LINE INTERFACE =====

def run_cli():
    """Launch the command-line interface."""
    print("\n" + "="*60)
    print("💎 WEALTH INTELLIGENCE SYSTEM - CLI")
    print("="*60 + "\n")

    # Initialize database
    print("Initializing database...")
    if initialize_wealth_database():
        print("✅ Database ready\n")
    else:
        print("❌ Database initialization failed\n")

    orchestrator = WealthOrchestrator()

    while True:
        print("\n--- MAIN MENU ---")
        print("1. Wealth Assessment")
        print("2. Growth Strategy")
        print("3. Preservation Analysis")
        print("4. Legacy Planning")
        print("5. Comprehensive Review")
        print("6. Exit")

        choice = input("\nSelect option (1-6): ").strip()

        if choice == "6":
            print("\nThank you for using Wealth Intelligence System!")
            break

        client_id = input("Enter client ID (WC001/WC002) [WC001]: ").strip() or "WC001"
        client_data = get_sample_client_data(client_id)

        print(f"\nClient: {client_data['name']}")
        print(f"Net Worth: ${client_data['net_worth']:,.0f}\n")

        if choice == "1":
            print("Generating wealth assessment...\n")
            result = orchestrator.assess_wealth(client_data)
            print(result)
        elif choice == "2":
            print("Developing growth strategy...\n")
            result = orchestrator.develop_wealth_strategy(client_data)
            print(result)
        elif choice == "3":
            print("Analyzing preservation needs...\n")
            result = orchestrator.analyze_preservation_needs(client_data)
            print(result)
        elif choice == "4":
            print("Creating legacy plan...\n")
            result = orchestrator.create_legacy_plan(client_data)
            print(result)
        elif choice == "5":
            print("Running comprehensive review (this may take a few minutes)...\n")
            results = orchestrator.comprehensive_wealth_review(client_data)
            print("\n=== ASSESSMENT ===")
            print(results['assessment'])
            print("\n=== STRATEGY ===")
            print(results['strategy'])
            print("\n=== PRESERVATION ===")
            print(results['preservation'])
            print("\n=== LEGACY ===")
            print(results['legacy'])
        else:
            print("Invalid option")

        input("\nPress Enter to continue...")


# ===== MAIN ENTRY POINT =====

def main():
    """Main entry point for the Wealth Intelligence System."""
    parser = argparse.ArgumentParser(description="Wealth Intelligence System")
    parser.add_argument("--mode", choices=["web", "api", "cli"], default="web",
                      help="Launch mode: web (Streamlit), api (FastAPI), or cli")

    args = parser.parse_args()

    logger.info(f"Starting Wealth Intelligence System in {args.mode} mode")

    if args.mode == "web":
        render_streamlit_ui()
    elif args.mode == "api":
        run_api_server()
    elif args.mode == "cli":
        run_cli()


if __name__ == "__main__":
    # When run via streamlit, it doesn't use command line args
    if "streamlit" in sys.modules:
        render_streamlit_ui()
    else:
        main()
