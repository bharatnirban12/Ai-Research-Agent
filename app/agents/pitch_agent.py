from app.services.llm_service import LLMService


class PitchAgent:
    def __init__(self):
        self.llm = LLMService(model="openai/gpt-4o-mini")

    def run(self, state: dict) -> dict:
        print("[PitchAgent] Running...")

        company = state.get("company_name", "the company")
        research = state.get("research_data", "")
        challenges = state.get("challenges", [])
        opportunities = state.get("ai_opportunities", [])

        prompt = f"""
        You are pitching to the CEO of {company}.

        Use ONLY insights derived from actual research.

        RESEARCH DATA:
        {research}

        BUSINESS CHALLENGES:
        {challenges}

        AI OPPORTUNITIES:
        {opportunities}

        IMPORTANT:
        - Reference real business signals (e.g., product features, strategy, market moves)
        - Avoid generic industry statements
        - Do NOT invent numbers
        - Use specific observations, not assumptions
        - Do not invent statistics
        - Do not invent revenue impact
        - Do not invent market growth numbers
        - If data is unavailable, say "Impact requires company data"
            
        Structure:
        1. Why I reached out (specific observation)
        2. What I observed (based on evidence)
        3. Key problems (clearly linked to evidence)
        4. AI solutions (practical)
        5. Expected impact (qualitative, realistic)
        
        Use ONLY:
        - research_data
        - challenges
        - ai_opportunities

        Do not introduce new facts.

        Do not introduce new statistics.

        Do not introduce new company initiatives.

        Everything must be traceable to previous agent outputs.

        Tone:
        - Sharp
        - Insight-driven
        - Non-generic
        """

        response = self.llm.generate(prompt)

        return {
            **state,
            "company_name": state.get("company_name"),
            "pitch": response
        }