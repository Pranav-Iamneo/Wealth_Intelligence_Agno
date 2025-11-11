"""
Wealth Orchestrator - Coordinates multiple AI agents for comprehensive wealth management.
Manages workflow between wealth assessment, strategy, preservation, and legacy planning agents.
"""

from typing import Dict, Any, Optional
from .wealth_assessment_agent import wealth_assessment_agent
from .wealth_strategy_agent import wealth_strategy_agent
from .wealth_preservation_agent import wealth_preservation_agent
from .legacy_planning_agent import legacy_planning_agent
from utils.logger import setup_logger

logger = setup_logger(__name__)


class WealthOrchestrator:
    """
    Orchestrates multiple AI agents to provide comprehensive wealth management insights.
    Coordinates workflow between assessment, strategy, preservation, and legacy planning.
    """

    def __init__(self):
        """Initialize the wealth orchestrator with all specialized agents."""
        self.assessment_agent = wealth_assessment_agent
        self.strategy_agent = wealth_strategy_agent
        self.preservation_agent = wealth_preservation_agent
        self.legacy_agent = legacy_planning_agent
        logger.info("Wealth Orchestrator initialized with 4 specialized agents")

    def assess_wealth(self, wealth_data: Dict[str, Any]) -> str:
        """
        Perform comprehensive wealth assessment using the Wealth Assessment Agent.

        Args:
            wealth_data: Dictionary containing client's wealth information including:
                - total_assets: Total asset value
                - asset_breakdown: Dictionary of assets by category
                - liabilities: Total liabilities
                - net_worth: Current net worth
                - holdings: List of individual holdings

        Returns:
            Comprehensive wealth assessment report
        """
        logger.info("Starting wealth assessment")

        prompt = f"""
        Conduct a comprehensive wealth assessment for a client with the following profile:

        **Total Net Worth:** ${wealth_data.get('net_worth', 0):,.2f}
        **Total Assets:** ${wealth_data.get('total_assets', 0):,.2f}
        **Total Liabilities:** ${wealth_data.get('liabilities', 0):,.2f}

        **Asset Breakdown:**
        {self._format_asset_breakdown(wealth_data.get('asset_breakdown', {}))}

        **Key Holdings:**
        {self._format_holdings(wealth_data.get('holdings', []))}

        **Risk Profile:**
        - Risk Tolerance: {wealth_data.get('risk_tolerance', 'moderate')}
        - Investment Horizon: {wealth_data.get('investment_horizon', 'long-term')}

        Please provide a detailed assessment including:
        1. Overall wealth composition analysis
        2. Asset concentration and diversification assessment
        3. Liquidity analysis
        4. Risk-adjusted performance evaluation
        5. Key strengths and vulnerabilities
        6. Immediate recommendations for improvement
        """

        try:
            response = self.assessment_agent.run(prompt)
            logger.info("Wealth assessment completed successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error in wealth assessment: {e}")
            return f"Error performing wealth assessment: {str(e)}"

    def develop_wealth_strategy(self, client_data: Dict[str, Any]) -> str:
        """
        Develop personalized wealth growth and optimization strategy.

        Args:
            client_data: Dictionary containing client information including:
                - wealth_goals: List of wealth goals
                - current_strategy: Current investment strategy
                - tax_situation: Tax bracket and considerations
                - time_horizon: Investment time horizon

        Returns:
            Comprehensive wealth strategy recommendations
        """
        logger.info("Developing wealth strategy")

        prompt = f"""
        Develop a comprehensive wealth strategy for a client with the following profile:

        **Client Profile:**
        - Age: {client_data.get('age', 'Not specified')}
        - Net Worth: ${client_data.get('net_worth', 0):,.2f}
        - Annual Income: ${client_data.get('annual_income', 0):,.2f}
        - Tax Bracket: {client_data.get('tax_bracket', 'Not specified')}
        - Risk Tolerance: {client_data.get('risk_tolerance', 'moderate')}

        **Wealth Goals:**
        {self._format_goals(client_data.get('wealth_goals', []))}

        **Current Investment Strategy:**
        {client_data.get('current_strategy', 'No current strategy defined')}

        **Liquidity Needs:**
        - Emergency Reserve Target: ${client_data.get('emergency_reserve', 0):,.2f}
        - Annual Expenses: ${client_data.get('annual_expenses', 0):,.2f}

        Please provide:
        1. Customized asset allocation recommendations
        2. Specific investment vehicle suggestions
        3. Tax optimization strategies
        4. Liquidity management plan
        5. Risk mitigation approaches
        6. Implementation roadmap with priorities
        """

        try:
            response = self.strategy_agent.run(prompt)
            logger.info("Wealth strategy developed successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error developing wealth strategy: {e}")
            return f"Error developing wealth strategy: {str(e)}"

    def analyze_preservation_needs(self, client_data: Dict[str, Any]) -> str:
        """
        Analyze wealth preservation and asset protection needs.

        Args:
            client_data: Dictionary containing client and asset information

        Returns:
            Wealth preservation recommendations and risk mitigation strategies
        """
        logger.info("Analyzing wealth preservation needs")

        prompt = f"""
        Analyze wealth preservation needs for a client with the following profile:

        **Client Information:**
        - Net Worth: ${client_data.get('net_worth', 0):,.2f}
        - Primary Assets: {', '.join(client_data.get('primary_assets', []))}
        - Business Interests: {client_data.get('business_interests', 'None')}
        - Family Structure: {client_data.get('family_structure', 'Not specified')}

        **Current Protection:**
        - Insurance Coverage: ${client_data.get('insurance_coverage', 0):,.2f}
        - Asset Protection Structures: {client_data.get('protection_structures', 'None')}
        - Emergency Reserves: ${client_data.get('emergency_reserves', 0):,.2f}

        **Risk Concerns:**
        {self._format_list(client_data.get('risk_concerns', ['General wealth preservation']))}

        **Concentration Risks:**
        {self._format_list(client_data.get('concentration_risks', []))}

        Please provide:
        1. Comprehensive risk assessment across all wealth components
        2. Asset protection recommendations
        3. Insurance coverage analysis and recommendations
        4. Business succession risk mitigation
        5. Downside protection strategies
        6. Liquidity and cash flow protection plan
        7. Family governance recommendations
        """

        try:
            response = self.preservation_agent.run(prompt)
            logger.info("Wealth preservation analysis completed successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error analyzing preservation needs: {e}")
            return f"Error analyzing preservation needs: {str(e)}"

    def create_legacy_plan(self, client_data: Dict[str, Any]) -> str:
        """
        Create comprehensive legacy and estate planning strategy.

        Args:
            client_data: Dictionary containing client and family information

        Returns:
            Legacy planning recommendations including estate, succession, and philanthropy
        """
        logger.info("Creating legacy plan")

        prompt = f"""
        Develop a comprehensive legacy plan for a client with the following profile:

        **Client & Family Information:**
        - Age: {client_data.get('age', 'Not specified')}
        - Net Worth: ${client_data.get('net_worth', 0):,.2f}
        - Marital Status: {client_data.get('marital_status', 'Not specified')}
        - Children/Heirs: {client_data.get('heirs', 'Not specified')}
        - Family Structure: {client_data.get('family_structure', 'Not specified')}

        **Estate Planning Status:**
        - Current Estate Plan: {client_data.get('current_estate_plan', 'None')}
        - Trust Structures: {client_data.get('trust_structures', 'None')}
        - Business Succession Plan: {client_data.get('succession_plan', 'None')}

        **Legacy Goals:**
        {self._format_goals(client_data.get('legacy_goals', []))}

        **Philanthropic Interests:**
        - Charitable Intent: {client_data.get('charitable_intent', 'Not specified')}
        - Causes of Interest: {', '.join(client_data.get('charitable_causes', []))}
        - Annual Giving: ${client_data.get('annual_giving', 0):,.2f}

        **Business Interests:**
        {client_data.get('business_details', 'No business interests')}

        Please provide:
        1. Estate planning structure recommendations
        2. Wealth transfer strategies to minimize taxes
        3. Business succession planning roadmap
        4. Philanthropic strategy aligned with values
        5. Family governance recommendations
        6. Beneficiary planning and protection strategies
        7. Digital asset and modern wealth transfer considerations
        8. Implementation timeline and professional advisor requirements
        """

        try:
            response = self.legacy_agent.run(prompt)
            logger.info("Legacy plan created successfully")
            return response.content
        except Exception as e:
            logger.error(f"Error creating legacy plan: {e}")
            return f"Error creating legacy plan: {str(e)}"

    def comprehensive_wealth_review(self, client_data: Dict[str, Any]) -> Dict[str, str]:
        """
        Perform a complete wealth review using all four agents.

        Args:
            client_data: Comprehensive client and wealth data

        Returns:
            Dictionary with results from all four agents
        """
        logger.info("Starting comprehensive wealth review")

        results = {
            'assessment': self.assess_wealth(client_data),
            'strategy': self.develop_wealth_strategy(client_data),
            'preservation': self.analyze_preservation_needs(client_data),
            'legacy': self.create_legacy_plan(client_data)
        }

        logger.info("Comprehensive wealth review completed")
        return results

    # Helper methods for formatting data

    def _format_asset_breakdown(self, asset_breakdown: Dict[str, float]) -> str:
        """Format asset breakdown for display."""
        if not asset_breakdown:
            return "No asset breakdown provided"

        lines = []
        for category, value in asset_breakdown.items():
            lines.append(f"- {category.replace('_', ' ').title()}: ${value:,.2f}")
        return '\n'.join(lines)

    def _format_holdings(self, holdings: list) -> str:
        """Format individual holdings for display."""
        if not holdings:
            return "No specific holdings provided"

        lines = []
        for holding in holdings[:10]:  # Limit to top 10
            name = holding.get('name', 'Unknown')
            value = holding.get('value', 0)
            category = holding.get('category', 'Other')
            lines.append(f"- {name} ({category}): ${value:,.2f}")
        return '\n'.join(lines)

    def _format_goals(self, goals: list) -> str:
        """Format goals for display."""
        if not goals:
            return "No specific goals provided"

        lines = []
        for goal in goals:
            if isinstance(goal, dict):
                name = goal.get('name', 'Unnamed goal')
                target = goal.get('target', 0)
                timeline = goal.get('timeline', 'No timeline')
                lines.append(f"- {name}: ${target:,.2f} by {timeline}")
            else:
                lines.append(f"- {goal}")
        return '\n'.join(lines)

    def _format_list(self, items: list) -> str:
        """Format a simple list for display."""
        if not items:
            return "None specified"
        return '\n'.join([f"- {item}" for item in items])


# Create singleton instance
wealth_orchestrator = WealthOrchestrator()
