# AI-Powered Company Research & Recommendation Agent

## Overview

The AI-Powered Company Research & Recommendation Agent is a multi-agent AI system that automates company research, business analysis, AI opportunity identification, and executive pitch generation.

Given a company name, the system performs web research, analyzes business challenges, recommends AI-driven solutions, and generates a personalized CEO pitch.

The application is built using Streamlit, LangGraph, OpenRouter LLMs, and Tavily Search.

---

# Features

* Multi-Agent Architecture
* Real-Time Company Research
* Business Challenge Analysis
* AI Opportunity Recommendations
* Personalized CEO Pitch Generation
* OpenRouter API Key Support
* Tavily-Powered Web Search
* Downloadable Intelligence Report
* Response Caching
* Error Handling & Validation

---

# System Architecture

```text
User Input
    │
    ▼
Research Agent
    │
    ▼
Analysis Agent
    │
    ▼
Strategy Agent
    │
    ▼
Pitch Agent
    │
    ▼
Final Business Report
```

---

# Agent Responsibilities

## 1. Research Agent

Purpose:
Gather company intelligence using Tavily Search.

Activities:

* Company overview
* Industry identification
* Products & services
* Geography
* Scale
* Recent developments
* Expansion plans
* Public information
* Business model

Implementation:

* Multi-query retrieval strategy
* Tavily Search API
* GPT-4o Mini for information synthesis

---

## 2. Analysis Agent

Purpose:
Identify business challenges using research findings.

Activities:

* Market challenges
* Operational bottlenecks
* Growth constraints
* Competitive risks
* Strategic concerns

The agent focuses on evidence-based reasoning rather than generic industry assumptions.

---

## 3. Strategy Agent

Purpose:
Map business challenges to practical AI opportunities.

Activities:

* AI use-case identification
* Business impact estimation
* AI solution design
* Strategic recommendations

Examples:

* Demand forecasting
* Supply chain optimization
* Customer intelligence
* Predictive analytics
* NLP-based insights

---

## 4. Pitch Agent

Purpose:
Generate a personalized executive pitch.

Activities:

* Summarize findings
* Highlight opportunities
* Recommend AI initiatives
* Explain expected business value

The pitch is generated using outputs from previous agents to maintain consistency and grounding.

---

# Technology Stack

## Frontend

* Streamlit

Purpose:
Interactive user interface for report generation.

---

## Workflow Orchestration

* LangGraph

Purpose:
Multi-agent workflow management.

---

## Large Language Models

* OpenRouter
* GPT-4o Mini

Purpose:
Reasoning, analysis, summarization, and recommendation generation.

---

## Search Layer

* Tavily Search API

Purpose:
Real-time company information retrieval.

---

## Backend

* Python 3.10+
* dotenv

---

# Multi-Query Retrieval Strategy

Instead of relying on a single search query, the Research Agent performs multiple searches:

* Company overview
* Company business model
* Products & services
* Company details
* Business operations

The results are combined and synthesized before being passed to the LLM.

Benefits:

* Better grounding
* Reduced hallucinations
* Improved research quality
* More reliable recommendations

---

# Challenges Faced

## 1. Hallucinated Business Information

Problem:
LLMs occasionally generated unsupported company facts.

Solution:

* Multi-query retrieval
* Evidence-based prompts
* Confidence scoring
* Structured research outputs

---

## 2. Generic Recommendations

Problem:
Initial AI recommendations were too broad.

Solution:

* Linked recommendations directly to identified challenges
* Added company-specific reasoning
* Enforced evidence-based outputs

---

## 3. OpenRouter Integration Issues

Problem:
API key validation and model compatibility challenges.

Solution:

* User-provided API key support
* Improved exception handling
* Retry logic implementation

---

# Project Workflow

1. User enters OpenRouter API Key
2. User enters Company Name
3. Research Agent gathers company intelligence
4. Analysis Agent identifies business challenges
5. Strategy Agent recommends AI opportunities
6. Pitch Agent generates executive summary
7. User downloads final report

---

# Example Output

The generated report contains:

* Company Overview
* Industry Analysis
* Business Challenges
* AI Opportunities
* CEO Pitch

---

# Future Improvements

* PDF Export
* Industry Benchmarking
* Financial Data Integration
* Citation Generation
* Multi-Company Comparison
* Historical Trend Analysis
* Agent Memory

---

# How To Run

## Clone Repository

```bash
git clone <repository-url>
cd ai_research_agent
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
streamlit run app/main.py
```

## Usage

1. Enter OpenRouter API Key
2. Enter Company Name
3. Click "Generate Report"
4. Download Generated Report

---

# AI Tools Used

* OpenRouter
* GPT-4o Mini
* Tavily Search API
* LangGraph
* Streamlit

---

# Conclusion

This project demonstrates how multiple AI agents can collaborate to perform company research, business analysis, AI opportunity discovery, and executive communication. By combining retrieval, reasoning, and structured workflows, the system produces actionable business intelligence reports with minimal user input.
