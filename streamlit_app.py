import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="PharmaXplore", layout="wide")

# -------------------------------
# Mock Knowledge Base
# -------------------------------
MOLECULE_DB = {
    "Metformin": {
        "trials": [("NCT001", "Phase II", "Recruiting"), ("NCT002", "Phase I", "Active")],
        "patents": {"Active Patents": 2, "FTO Risk": "Low"},
        "market": {"Market Size": "$420M", "CAGR": "8%"},
        "insights": ["Oncology adjunct potential", "Strong PCOS evidence"],
        "confidence": 0.82
    },
    "Aspirin": {
        "trials": [("NCT101", "Phase III", "Completed")],
        "patents": {"Active Patents": 1, "FTO Risk": "Very Low"},
        "market": {"Market Size": "$1.2B", "CAGR": "4%"},
        "insights": ["Cardiovascular prevention", "Cancer risk reduction"],
        "confidence": 0.75
    },
    "Ibuprofen": {
        "trials": [("NCT201", "Phase I", "Active")],
        "patents": {"Active Patents": 3, "FTO Risk": "Medium"},
        "market": {"Market Size": "$900M", "CAGR": "5%"},
        "insights": ["Neuroinflammation studies"],
        "confidence": 0.68
    }
}

# -------------------------------
# Worker Agents
# -------------------------------
def clinical_trials_agent(molecule):
    time.sleep(0.8)
    data = MOLECULE_DB.get(molecule, {})
    rows = data.get("trials", [("N/A", "Exploratory", "Unknown")])
    return pd.DataFrame(rows, columns=["Trial ID", "Phase", "Status"])

def patent_agent(molecule):
    time.sleep(0.6)
    return MOLECULE_DB.get(molecule, {}).get(
        "patents", {"Active Patents": 0, "FTO Risk": "Unknown"}
    )

def market_agent(molecule):
    time.sleep(0.6)
    return MOLECULE_DB.get(molecule, {}).get(
        "market", {"Market Size": "N/A", "CAGR": "N/A"}
    )

def web_intelligence_agent(molecule):
    time.sleep(0.6)
    return MOLECULE_DB.get(molecule, {}).get(
        "insights", ["Limited public evidence available"]
    )

# -------------------------------
# Master Agent
# -------------------------------
def master_agent(molecule):
    logs = []
    logs.append("Master Agent: Understanding user intent")

    logs.append("→ Calling Clinical Trials Agent")
    trials = clinical_trials_agent(molecule)

    logs.append("→ Calling Patent Landscape Agent")
    patent = patent_agent(molecule)

    logs.append("→ Calling Market Intelligence Agent")
    market = market_agent(molecule)

    logs.append("→ Calling Web Intelligence Agent")
    web = web_intelligence_agent(molecule)

    confidence = MOLECULE_DB.get(molecule, {}).get("confidence", 0.55)

    recommendation = (
        f"{molecule} demonstrates promising repurposing signals with "
        f"{patent['FTO Risk'].lower()} patent risk and moderate-to-strong market potential. "
        "Recommended for further exploratory validation."
    )

    logs.append("Master Agent: Synthesizing insights and generating recommendation")

    return trials, patent, market, web, confidence, recommendation, logs

# -------------------------------
# UI
# -------------------------------
st.title("🧬 PharmaXplore")
st.caption("Agentic AI Platform for Drug Repurposing Intelligence")

molecule = st.text_input("Enter Molecule Name (e.g., Metformin, Aspirin, Ibuprofen)")

if st.button("Analyze"):
    if molecule.strip() == "":
        st.warning("Please enter a molecule name")
    else:
        with st.spinner("Master Agent coordinating autonomous analysis..."):
            trials, patent, market, web, confidence, recommendation, logs = master_agent(molecule)

        st.success("Analysis completed successfully")

        # Confidence Score
        st.metric("AI Confidence Score", f"{int(confidence*100)}%")

        tabs = st.tabs([
            "🔬 Clinical Trials",
            "📜 Patents",
            "📊 Market",
            "🌐 Evidence",
            "🧠 Recommendation",
            "⚙️ Agent Logs"
        ])

        with tabs[0]:
            st.dataframe(trials)

        with tabs[1]:
            st.json(patent)

        with tabs[2]:
            st.json(market)

        with tabs[3]:
            for item in web:
                st.write(f"• {item}")

        with tabs[4]:
            st.info(recommendation)

        with tabs[5]:
            for log in logs:
                st.text(log)
