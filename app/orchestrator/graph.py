from typing import TypedDict
from langgraph.graph import StateGraph, END

from app.agents.research_agent import ResearchAgent
from app.agents.analysis_agent import AnalysisAgent
from app.agents.strategy_agent import StrategyAgent
from app.agents.pitch_agent import PitchAgent

class AgentState(TypedDict, total=False):
    company_name: str
    research_data: str
    challenges: str
    ai_opportunities: str
    pitch: str

class Orchestrator:
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.analysis_agent = AnalysisAgent()
        self.strategy_agent = StrategyAgent()
        self.pitch_agent = PitchAgent()

        self.graph = self._build_graph()

    def _build_graph(self):
        workflow = StateGraph(AgentState) 

        workflow.add_node("research", self.research_agent.run)
        workflow.add_node("analysis", self.analysis_agent.run)
        workflow.add_node("strategy", self.strategy_agent.run)
        workflow.add_node("pitch", self.pitch_agent.run)

        workflow.set_entry_point("research")

        workflow.add_edge("research", "analysis")
        workflow.add_edge("analysis", "strategy")
        workflow.add_edge("strategy", "pitch")
        workflow.add_edge("pitch", END)

        return workflow.compile()

    def run(self, company_name: str):
        print("[Orchestrator] Starting workflow...")

        state = {
            "company_name": company_name
        }

        final_state = self.graph.invoke(state)

        return final_state