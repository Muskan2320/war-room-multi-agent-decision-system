# Multi-Agent War Room Decision System

## Overview
This project simulates a cross-functional "war room" during a product launch using a multi-agent system. It analyzes metrics, user feedback, and release notes to generate a structured decision: Proceed, Pause, or Roll Back.

---

## Setup Instructions

1. Clone the repository or download the project folder.

2. Create a virtual environment (recommended):
   python -m venv venv

3. Activate the environment:
   On Windows:
   venv\Scripts\activate

4. Install dependencies:
   pip install groq python-dotenv

---

## Environment Variables

Create a `.env` file in the root directory and add:

GROQ_API_KEY=your_api_key_here

---

## How to Run the Program

Run the main script:

python main.py

---

## End-to-End Flow

1. Loads mock data (metrics, feedback, release notes)
2. Runs tools:
   - Metrics analysis
   - Sentiment analysis
3. Executes agents:
   - PM Agent
   - Data Agent
   - Marketing Agent
   - Risk Agent
   - Decision Agent
4. Generates:
   - Final structured decision
   - Trace logs

---

## Example Commands

Run the system:
python main.py

View outputs:
- output/decision.json
- output/trace_logs.json

---

## Output Description

decision.json includes:
- Decision (Proceed/Pause/Roll Back)
- Rationale (key drivers + insights)
- Risk register
- Action plan (24–48 hours)
- Communication plan
- Confidence score

trace_logs.json includes:
- Step-by-step agent execution
- Inputs and outputs for traceability

---