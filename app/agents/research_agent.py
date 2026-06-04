from app.services.search_service import SearchService
from app.services.llm_service import LLMService
from app.utils.parser import extract_json



class ResearchAgent:
    def __init__(self):
        self.search_service = SearchService()
        self.llm = LLMService(model="openai/gpt-4o-mini")

    def run(self, state: dict) -> dict:
        print("[ResearchAgent] Running...")

        company = state.get("company_name", "")

        # Step 1: Multiple neutral queries (NO hardcoding)
        queries = [
            f"{company} company overview",
            f"{company} what does {company} do",
            f"{company} products services",
            f"{company} business model",
            f"{company} company details Wikipedia"
        ]

        # Step 2: Fetch results from all queries
        results = []

        for q in queries:
            res = self.search_service.search(q)
            results.append(res)

        # Step 3: Combine all results
        search_results = "\n\n".join(results)

        # Step 3: LLM Structuring Prompt
        prompt = f"""
        You are a senior business intelligence analyst.

        Your task is to create a structured company intelligence report.

        COMPANY DATA:
        {search_results}

        STRICT RULES:
        1. Use only information present in the provided data.
        2. Do not guess.
        3. If evidence for a field is missing:
            - Return "UNKNOWN"
            - Do not infer from industry trends
            - Do not speculate
        4. Do not invent statistics, revenue numbers, growth rates, market share, expansion plans, or business facts.
        5. Separate verified facts from inferred observations.
        6. Be concise and factual.

        Return JSON ONLY in the following format:

        {{
            "overview": "",
            "industry": "",
            "offerings": [],
            "geography": "",
            "scale": "",
            "recent_developments": [],
            "expansion_plans": [],
            "important_public_information": [],
            "business_model_summary": "",
            "confidence_score": 0.0
        }}

        FIELD DEFINITIONS:

        overview:
        - What the company does in 2-3 sentences.

        industry:
        - Primary industry only.

        offerings:
        - Main products/services.

        geography:
        - Countries, regions, markets served.

        scale:
        - Size indicators such as employees, facilities, production capacity, revenue if explicitly mentioned.

        recent_developments:
        - Recent launches, partnerships, acquisitions, investments, announcements.

        expansion_plans:
        - Any stated expansion, new markets, capacity growth, new locations.

        important_public_information:
        - Notable facts investors, customers, or executives should know.

        business_model_summary:
        - How the company generates revenue.

        confidence_score:
        - 0.0 to 1.0 based on quality and consistency of available evidence.
        """

        response = self.llm.generate(prompt)

        parsed = extract_json(response)
        
        if parsed and isinstance(parsed, dict):
            if parsed.get("confidence_score", 0) < 0.6:
                return {
                    **state,
                    "company_name": company,
                    "research_data": "Low confidence in research data. Try again."
                }
            
            formatted = f"## Overview\n{parsed.get('overview', '')}\n\n"

            formatted += f"## Industry\n{parsed.get('industry', '')}\n\n"

            formatted += f"## Offerings\n{parsed.get('offerings', '')}\n\n"

            formatted += f"## Geography\n{parsed.get('geography', '')}\n\n"

            formatted += f"## Scale\n{parsed.get('scale', '')}\n\n"

            formatted += f"## Recent Developments\n{parsed.get('recent_developments', '')}\n\n"

            formatted += f"## Expansion Plans\n{parsed.get('expansion_plans', '')}\n\n"

            formatted += f"## Important Public Information\n{parsed.get('important_public_information', '')}\n\n"

            formatted += f"## Business Model\n{parsed.get('business_model_summary', '')}"
            
            return {
                **state,
                "company_name": company,
                "research_data": formatted
            }

        return {
            **state,
            "company_name": company,
            "research_data": response
        }