from app.services.llm_service import LLMService
from app.utils.parser import extract_json

class StrategyAgent:
    def __init__(self):
        self.llm = LLMService(model="openai/gpt-4o-mini")

    def run(self, state: dict) -> dict:
        print("[StrategyAgent] Running...")

        challenges = state.get("challenges", [])

        prompt = f"""
        You are an AI transformation consultant.

        Based on the business challenges below, propose AI-driven solutions.

        CHALLENGES:
        {challenges}

        Your task:

        For EACH challenge:
        - problem: Restate the issue clearly
        - ai_solution: Specific AI solution (NOT generic)
        - how_it_works: Explain implementation approach
        - impact: Business impact (ROI, efficiency, revenue, etc.)
        - why_ai: Why AI is the right approach (not manual/standard methods)
        
        For every AI recommendation:
        1. Reference a specific challenge.
        2. Explain why that challenge exists in THIS company.
        3. Explain why AI is better than a traditional solution.
        
        STRICT RULES:
        - NO generic suggestions like "use chatbot"
        - MUST be company-specific and actionable
        - Solutions should be realistic (implementable in real world)
        - Avoid generic AI answers. Use company-specific reasoning.
        - Do not invent statistics
        - Do not invent revenue impact
        - Do not invent market growth numbers
        - If data is unavailable, say "Impact requires company data"
        
        Do not recommend generic AI solutions.
        Each AI solution must:
          - Reference a specific challenge
          - Reference a specific business signal
          - Be implementable within the company's context

        Avoid:
          - Generic automation
          - Generic analytics
          - Generic AI chatbot recommendations

        Return output in JSON format like:
        [
          {{
            "problem": "...",
            "ai_solution": "...",
            "how_it_works": "...",
            "impact": "...",
            "why_ai": "..."
          }}
        ]
        """

        response = self.llm.generate(prompt)

        parsed = extract_json(response)

        if parsed and isinstance(parsed, list):
            formatted_response = ""
            for item in parsed:
                formatted_response += f"### {item.get('problem', 'Challenge')}\n"
                formatted_response += f"- **AI Solution**: {item.get('ai_solution', '')}\n"
                formatted_response += f"- **How it works**: {item.get('how_it_works', '')}\n"
                formatted_response += f"- **Impact**: {item.get('impact', '')}\n"
                formatted_response += f"- **Why AI**: {item.get('why_ai', '')}\n\n"
            response = formatted_response

        return {
            **state,
            "company_name": state.get("company_name"),
            "ai_opportunities": response
        }