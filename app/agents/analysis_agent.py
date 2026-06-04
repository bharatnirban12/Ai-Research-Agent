from app.services.llm_service import LLMService

class AnalysisAgent:
    def __init__(self):
        self.llm = LLMService(model="openai/gpt-4o-mini")

    def run(self, state: dict) -> dict:
        print("[AnalysisAgent] Running...")

        research_data = state.get("research_data", "")

        prompt = f"""
        You are a senior management consultant.

        Analyze the company information below.

        COMPANY RESEARCH:
        {research_data}

        TASK:
        Identify 3-5 business challenges that are specific to this company.

        CRITICAL RULES:
        - Use only evidence available in the research data.
        - Do not assume industry-specific challenges unless supported by evidence.
        - Do not invent statistics.
        - Do not invent revenue impacts.
        - Do not invent market share numbers.
        - Do not invent expansion plans.
        - Every challenge must reference a business signal from the research.
        - If evidence is weak, explicitly say so.
        - Only generate a challenge if there is explicit evidence.

        For each challenge provide:

        Challenge:
        - Problem

        Reasoning:
        - Which business signal supports this challenge
        - Why this creates risk or inefficiency

        Impact:
        - Business impact
        - If quantitative data is unavailable, say:
          "Impact requires company data"

        OUTPUT FORMAT:

        ### Challenge 1
        Problem:
        ...

        Reasoning:
        ...

        Impact:
        ...

        ### Challenge 2
        ...
        """

        response = self.llm.generate(prompt)

        return {
            **state,
            "company_name": state.get("company_name"),
            "challenges": response
        }