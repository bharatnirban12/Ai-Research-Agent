import os
import streamlit as st
from app.orchestrator.graph import Orchestrator
from app.utils.cache import cache

# Page config
st.set_page_config(page_title="AI Research Agent", layout="wide")

st.title("🤖 AI-Powered Company Research & Recommendation Agent")

# Sidebar
st.sidebar.header("⚙️ Settings")

user_api_key = st.sidebar.text_input(
    "OpenRouter API Key",
    type="password",
    placeholder="sk-or-v1-..."
)

if user_api_key:
    os.environ["OPENROUTER_API_KEY"] = user_api_key


st.markdown("Enter a company name to generate an intelligence report with AI insights.")

# Input
company_name = st.text_input("Enter Company Name", placeholder="e.g., Adani Realty")

if not user_api_key:
    st.error("Please enter your OpenRouter API Key.")
    st.stop()

# Button
if st.button("Generate Report"):

    if not company_name:
        st.warning("Please enter a company name.")
    else:
        with st.spinner("Analyzing company..."):
            
            # Create cache key per company + API key
            cache_key = f"{company_name}_{user_api_key[:10]}"

            try:
                if cache.exists(cache_key):
                    result = cache.get(cache_key)
                else:
                    orchestrator = Orchestrator()
                    result = orchestrator.run(company_name)
                    cache.set(cache_key, result)
            except Exception as e:
                st.error(f"❌ Error generating report: {str(e)}")
                st.stop()
        
        st.success("Report Generated!")

        # ----------------------------
        # DISPLAY RESULTS (IMPROVED)
        # ----------------------------

        # 📊 Company Overview
        st.header("📊 Company Overview")
        st.markdown(result.get("research_data", ""))

        # ⚠️ Business Challenges
        st.header("⚠️ Business Challenges")
        st.markdown(result.get("challenges", ""))

        # 🚀 AI Opportunities
        st.header("🚀 AI Opportunities")
        st.markdown(result.get("ai_opportunities", ""))

        # 🧠 CEO Pitch
        st.header("🧠 CEO Pitch")
        st.markdown(result.get("pitch", ""))

        report_text = f"""
        COMPANY: {result.get('company_name', '')}

        ==================================================
        📊 COMPANY OVERVIEW
        ==================================================

        {result.get('research_data', '')}


        ==================================================
        ⚠️ BUSINESS CHALLENGES
        ==================================================

        {result.get('challenges', '')}


        ==================================================
        🚀 AI OPPORTUNITIES
        ==================================================

        {result.get('ai_opportunities', '')}


        ==================================================
        🧠 CEO PITCH
        ==================================================

        {result.get('pitch', '')}
        """

        st.download_button(
            label="📥 Download Report",
            data=report_text,
            file_name=f"{company_name}_report.txt",
            mime="text/plain"
        )