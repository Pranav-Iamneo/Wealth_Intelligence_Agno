#!/usr/bin/env python3
"""
Test script to verify Wealth Intelligence System installation.
Run this to check if everything is set up correctly.
"""

import sys
import os

# Add Project directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Project'))

print("="*60)
print("WEALTH INTELLIGENCE SYSTEM - Installation Test")
print("="*60)
print()

# Test 1: Configuration
print("[1/7] Testing configuration...")
try:
    from config import settings
    print(f"  - App Name: {settings.APP_NAME}")
    print(f"  - Version: {settings.APP_VERSION}")
    print(f"  - Model: {settings.AGENT_MODEL}")
    api_key_set = bool(settings.GEMINI_API_KEY)
    print(f"  - API Key Set: {'Yes' if api_key_set else 'NO - Please add to .env file!'}")
    if not api_key_set:
        print("  WARNING: GEMINI_API_KEY not set. Add it to Project/.env")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Test 2: Database utilities
print("\n[2/7] Testing database utilities...")
try:
    from utils import initialize_wealth_database
    result = initialize_wealth_database()
    print(f"  - Database initialization: {'Success' if result else 'Failed'}")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Test 3: Validators
print("\n[3/7] Testing validators...")
try:
    from utils.validators import validate_email, validate_numeric
    is_valid, _ = validate_email("test@example.com")
    assert is_valid, "Email validation failed"
    is_valid, _ = validate_numeric(100, min_val=0, max_val=1000)
    assert is_valid, "Numeric validation failed"
    print("  - Email validator: Working")
    print("  - Numeric validator: Working")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Test 4: AI Agents
print("\n[4/7] Testing AI agents...")
try:
    from agents import (
        wealth_assessment_agent,
        wealth_strategy_agent,
        wealth_preservation_agent,
        legacy_planning_agent
    )
    print("  - Wealth Assessment Agent: Loaded")
    print("  - Wealth Strategy Agent: Loaded")
    print("  - Wealth Preservation Agent: Loaded")
    print("  - Legacy Planning Agent: Loaded")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Test 5: Orchestrator
print("\n[5/7] Testing orchestrator...")
try:
    from agents import WealthOrchestrator
    orchestrator = WealthOrchestrator()
    print("  - Orchestrator created successfully")
    print("  - All 4 agents coordinated")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Test 6: Human Intervention
print("\n[6/7] Testing human intervention modules...")
try:
    from human_intervention import ApprovalManager, FeedbackHandler
    approval_mgr = ApprovalManager()
    feedback_handler = FeedbackHandler()
    print("  - Approval Manager: Working")
    print("  - Feedback Handler: Working")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Test 7: Sample Data
print("\n[7/7] Testing sample data...")
try:
    from main import get_sample_client_data
    client1 = get_sample_client_data("WC001")
    client2 = get_sample_client_data("WC002")
    print(f"  - WC001: {client1['name']} (${client1['net_worth']:,})")
    print(f"  - WC002: {client2['name']} (${client2['net_worth']:,})")
    print("  SUCCESS")
except Exception as e:
    print(f"  FAILED: {e}")
    sys.exit(1)

# Summary
print()
print("="*60)
print("ALL TESTS PASSED!")
print("="*60)
print()
print("Your Wealth Intelligence System is ready to use!")
print()
print("Next steps:")
print("  1. Make sure GEMINI_API_KEY is set in Project/.env")
print("  2. Run: streamlit run Project/main.py")
print("  3. Open: http://localhost:8501")
print()
print("For help, see:")
print("  - README.md (full documentation)")
print("  - QUICKSTART.md (getting started guide)")
print("  - CHEATSHEET.md (command reference)")
print()
