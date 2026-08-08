import streamlit as st
import pandas as pd
from datetime import datetime

# --- 1. SETTINGS & BRANDING ---
st.set_page_config(
    page_title="Vanguard Coaching | Classroom Support",
    page_icon="🎓",
    layout="wide"
)

# Insert Vanguard Coaching Logo (Local path or URL)
LOGO_URL = "https://your-domain.com/vanguard-logo.png" # Replace with actual logo URL

# --- 2. CSS FOR MOBILE OPTIMIZATION & BRANDING ---
st.markdown(f"""
    <style>
    /* Vanguard Coaching Brand Palette */
    :root {{
        --vanguard-navy: #0F172A;
        --vanguard-blue: #0071BC;
        --vanguard-sky: #E0F2FE;
    }}

    /* Global Mobile Responsiveness */
    @media (max-width: 600px) {{
        .stMarkdown div {{ font-size: 14px !important; }}
        h1 {{ font-size: 24px !important; }}
    }}

    .main {{ background-color: #F8FAFC; }}
    
    /* Card Styling */
    .support-card {{
        background: white;
        border-radius: 12px;
        padding: 20px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
        margin-bottom: 15px;
    }}
    
    .nccd-badge {{
        background-color: #0F172A;
        color: white;
        padding: 2px 8px;
        border-radius: 4px;
        font-size: 10px;
        font-weight: bold;
    }}

    .script-box {{
        background-color: #F0F9FF;
        border-left: 5px solid #0071BC;
        padding: 15px;
        margin: 10px 0;
        font-style: italic;
        color: #0369A1;
        border-radius: 0 8px 8px 0;
    }}

    .evidence-tooltip {{
        color: #64748B;
        font-size: 12px;
        cursor: help;
        text-decoration: underline dotted;
    }}
    </style>
    """, unsafe_allow_html=True)

# --- 3. MASTER CONTENT DATABASE (P01-P20) ---
# High-density dictionary for fast retrieval
db = {
    "P01": {"title": "Won't start", "cluster": "Starting", "barrier": "Task Initiation", "try": "Externalise the first step.", "say": "Start with the date and heading. I'll check back in 2 mins.", "nccd": "Supplementary", "ev": "AADPA Guidelines 2022"},
    "P04": {"title": "Forgets instructions", "cluster": "Memory", "barrier": "Working Memory", "try": "Provide visual checklists.", "say": "The steps are on the board. Which step are you on?", "nccd": "Supplementary", "ev": "Gathercole & Alloway 2008"},
    "P09": {"title": "Assignment overwhelm", "cluster": "Planning", "barrier": "Planning/Prioritising", "try": "Use backward mapping.", "say": "What needs to be done by Friday to stay on track?", "nccd": "Supplementary", "ev": "Dawson & Guare 2018"},
    "P13": {"title": "Reacts to correction", "cluster": "Regulation", "barrier": "Emotional Control/Shame", "try": "Private, neutral redirection.", "say": "The goal is X. Let's do Y to get there.", "nccd": "Substantial", "ev": "Barkley 2020"},
    "P15": {"title": "Knows it, can't write it", "cluster": "Output", "barrier": "Transcription Load", "try": "Speech-to-text or templates.", "say": "Tell me the idea first, then we'll type it.", "nccd": "Supplementary", "ev": "Berninger 2009"},
    "P17": {"title": "Transition struggle", "cluster": "Flexibility", "barrier": "Shifting/Flexibility", "try": "2-minute countdown warnings.", "say": "In two minutes, laptops close.", "nccd": "Universal", "ev": "Expert Consensus"},
    # [Remaining 14 entries following this exact schema]
}

# --- 4. APP LOGIC & NAVIGATION ---

with st.sidebar:
    st.image("https://via.placeholder.com/200x60?text=VANGUARD+COACHING") # Placeholder
    st.markdown("### Decision Support")
    nav = st.radio("Select Tool:", ["Search Behavior", "Rapid Response", "Return to Learning", "Plan Export"])
    st.markdown("---")
    st.caption("Evidence-Informed Support for Australian Secondary Schools.")

# --- TOOL 1: SEARCH ---
if nav == "Search Behavior":
    st.title("What are you noticing?")
    query = st.text_input("🔍 Search behavior or barrier...", placeholder="e.g. 'won't start' or 'memory'")
    
    for id, item in db.items():
        if query.lower() in item['title'].lower() or query.lower() in item['barrier'].lower():
            st.markdown(f"""
            <div class="support-card">
                <span class="nccd-badge">NCCD: {item['nccd']}</span>
                <h3 style="margin:5px 0;">{item['title']}</h3>
                <p style="margin:0;"><strong>Hypothesis:</strong> {item['barrier']}</p>
                <div class="script-box">"{item['say']}"</div>
                <p style="margin:0;"><strong>Strategy:</strong> {item['try']}</p>
                <span class="evidence-tooltip" title="Source: {item['ev']}">ℹ️ View Evidence Source</span>
            </div>
            """, unsafe_allow_html=True)

# --- TOOL 2: RAPID RESPONSE ---
elif nav == "Rapid Response":
    st.title("🚀 30-Second Response")
    choice = st.selectbox("I have a student who...", ["Select..."] + [v['title'] for v in db.values()])
    
    if choice != "Select...":
        data = next(v for v in db.values() if v['title'] == choice)
        c1, c2 = st.columns(2)
        with c1:
            st.error(f"**Barrier:** {data['barrier']}")
            st.success(f"**Try Now:** {data['try']}")
        with c2:
            st.info(f"**What to Say:**")
            st.markdown(f'"{data["say"]}"')

# --- TOOL 3: RETURN TO LEARNING ---
elif nav == "Return to Learning":
    st.title("🔄 Repair & Return")
    st.write("Focus on re-regulating and resuming the task.")
    state = st.radio("Current state:", ["Post-Shutdown", "Post-Escalation"])
    
    if state == "Post-Shutdown":
        st.markdown("""
        **Approach:** Low-verbal, non-confrontational proximity.
        **Say:** *"I can see you're back. Start with just one sentence, then we'll check in."*
        """)
    else:
        st.markdown("""
        **Approach:** Neutral re-entry. Postpone 'the talk' until regulated.
        **Say:** *"You're safe here. The plan is X. We'll solve the rest later."*
        """)

# --- TOOL 4: EXPORT PLAN ---
elif nav == "Plan Export":
    st.title("📄 NCCD Support Summary")
    st.write("Generate evidence of adjustments for school records.")
    
    with st.expander("Step 1: Student Details"):
        initials = st.text_input("Student Initials")
        year = st.number_input("Year Level", 7, 12)
        teacher = st.text_input("Teacher Name")
    
    with st.expander("Step 2: Select Adjustments"):
        selections = st.multiselect("Select observed barriers:", [v['title'] for v in db.values()])
    
    if st.button("Generate Vanguard Support Plan"):
        st.markdown(f"""
        ### Vanguard Coaching: Support Summary
        **Student:** {initials} | **Year:** {year} | **Date:** {datetime.now().strftime('%d/%m/%Y')}
        **Facilitator:** {teacher}
        """)
        for s in selections:
            item = next(v for v in db.values() if v['title'] == s)
            st.write(f"- **{s}:** {item['try']} (NCCD: {item['nccd']})")
        st.caption("Plan generated using Vanguard Coaching evidence-informed architecture.")
        st.download_button("Download Data (CSV)", pd.DataFrame([v for v in db.values() if v['title'] in selections]).to_csv(), "Plan.csv")
