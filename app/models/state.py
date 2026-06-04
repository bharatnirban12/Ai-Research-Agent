from typing import Dict, List, Any


class AgentState:
    """
    Shared state across all agents.
    """

    def __init__(self, company_name: str):
        self.company_name: str = company_name

        # Research Agent Output
        self.research_data: Dict[str, Any] = {}

        # Analysis Agent Output
        self.challenges: List[Dict[str, Any]] = []

        # Strategy Agent Output
        self.ai_opportunities: List[Dict[str, Any]] = []

        # Pitch Agent Output
        self.pitch: str = ""

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert state to dictionary for UI rendering / caching.
        """
        return {
            "company_name": self.company_name,
            "research_data": self.research_data,
            "challenges": self.challenges,
            "ai_opportunities": self.ai_opportunities,
            "pitch": self.pitch,
        }
