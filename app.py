import streamlit as st
import pandas as pd
from datetime import datetime

# --- 1. CONFIGURATION & BRANDING ---
st.set_page_config(page_title="Vanguard Coaching | EF Dashboard", layout="wide", page_icon="🎓")

# Vanguard Branding Colors
NAVY = "#0F172A"
BLUE = "#0071BC"
SKY = "#F0F9FF"

st.markdown(f"""
    <style>
    .main {{ background-color: #F8FAFC; }}
    .stSidebar {{ background-color: {NAVY} !important; }}
    .support-card {{
        background: white; border-radius: 12px; padding: 20px;
        border: 1px solid #E2E8F0; box-shadow: 0 4px 6px rgba(0,0,0,0.05); margin-bottom: 15px;
    }}
    .nccd-badge {{ background: {NAVY}; color: white; padding: 2px 8px; border-radius: 4px; font-size: 10px; font-weight: bold; }}
    .script-box {{ background: {SKY}; border-left: 5px solid {BLUE}; padding: 15px; margin: 10px 0; font-style: italic; color: #0369A1; border-radius: 0 8px 8px 0; }}
    .ef-header {{ color: {BLUE}; font-weight: bold; font-size: 1.1rem; }}
    </style>
    """, unsafe_allow_html=True)

# --- 2. THE COMPLETE BEHAVIOR DATABASE (P01 - P20) ---
db = {
    "P01": {"title": "Won't start", "cat": "Starting", "barrier": "Task Initiation", "try": "Externalise the first step.", "say": "Start with the heading. I'll check back in 2 mins.", "nccd": "Supplementary", "ev": "AADPA 2022"},
    "P02": {"title": "Waits for repeated prompting", "cat": "Starting", "barrier": "Task Initiation / Dependency", "try": "Use a 'Start' checklist; fade verbal prompts.", "say": "Check your checklist for step 1. You can start without me.", "nccd": "Supplementary", "ev": "Dawson & Guare"},
    "P03": {"title": "Says 'I don't know' as default", "cat": "Starting", "barrier": "Metacognition / Retrieval", "try": "Differentiate: Unsure of answer or unsure of first step?", "say": "Are you stuck on the idea or stuck on how to put it in a sentence?", "nccd": "Quality Teaching", "ev": "Expert Consensus"},
    "P04": {"title": "Forgets multi-step instructions", "cat": "Memory", "barrier": "Working Memory", "try": "Provide visual checklists on the desk or board.", "say": "The steps are here. Show me which step you are up to.", "nccd": "Supplementary", "ev": "Gathercole 2008"},
    "P05": {"title": "Keeps asking what to do", "cat": "Memory", "barrier": "Working Memory / Self-Monitoring", "try": "Cue to visual instructions; reduce verbal repetition.", "say": "What does step 2 on the board tell us to do next?", "nccd": "Supplementary", "ev": "Gathercole 2008"},
    "P06": {"title": "Distracted during explanation", "cat": "Attention", "barrier": "Sustained & Selective Attention", "try": "Provide a hard copy of notes; use proximity cueing.", "say": "This next part is the key to the task. Make sure you can see it.", "nccd": "Universal", "ev": "Barkley 2020"},
    "P07": {"title": "Loses track after interruption", "cat": "Memory", "barrier": "Working Memory / Shifting", "try": "Use a place-marker (highlighter or post-it) for re-entry.", "say": "We are back on page 4, second paragraph. Start there.", "nccd": "Supplementary", "ev": "Expert Consensus"},
    "P08": {"title": "Loses materials or files", "cat": "Organisation", "barrier": "Organisation", "try": "Digital naming routine; physical 'home' for all folders.", "say": "Save this as 'History_Draft_Aug8' before you close.", "nccd": "Supplementary", "ev": "Dawson & Guare"},
    "P09": {"title": "Cannot break assignments into steps", "cat": "Planning", "barrier": "Planning & Prioritising", "try": "Backward planning template; provide milestones.", "say": "What part needs to be finished by Friday to stay on track?", "nccd": "Supplementary", "ev": "Dawson & Guare"},
    "P10": {"title": "Repeatedly runs out of time", "cat": "Time", "barrier": "Time Management / Awareness", "try": "Visual timers; 'Time-spent' vs 'Time-left' markers.", "say": "You've spent 10 mins on the intro; you have 5 mins for the conclusion.", "nccd": "Supplementary", "ev": "Barkley 2020"},
    "P11": {"title": "Rushes and submits unchecked work", "cat": "Monitoring", "barrier": "Inhibition / Self-Monitoring", "try": "Mandatory 'Pause-Check' routine before submission.", "say": "Check your work against the 3 goals on the board before you click send.", "nccd": "Quality Teaching", "ev": "Expert Consensus"},
    "P12": {"title": "Stuck/Distressed when plans change", "cat": "Flexibility", "barrier": "Cognitive Flexibility / Shifting", "try": "Predictability cues: explain what is new and what is the same.", "say": "The room has changed, but our task and goals are exactly the same.", "nccd": "Supplementary", "ev": "Expert Consensus"},
    "P13": {"title": "Reacts strongly to correction", "cat": "Regulation", "barrier": "Emotional Control / Shame", "try": "Private redirection; focus on the 'next action' only.", "say": "The goal is X. Try Y as the next step to get there.", "nccd": "Substantial", "ev": "Barkley 2020"},
    "P14": {"title": "Shuts down when work is hard", "cat": "Regulation", "barrier": "Emotional Control / Overload", "try": "Reduce demand immediately; one-step re-entry.", "say": "Just do the first question for now. I'll check back in 5 mins.", "nccd": "Substantial", "ev": "Expert Consensus"},
    "P15": {"title": "Knows it but cannot write it", "cat": "Output", "barrier": "Transcription Load / Working Memory", "try": "Speech-to-text; graphic organisers; templates.", "say": "Tell me the idea first, then we'll find the first sentence for it.", "nccd": "Supplementary", "ev": "Berninger 2009"},
    "P16": {"title": "Leaves assessment unfinished", "cat": "Assessment", "barrier": "Processing Speed / Time Management", "try": "Extra time; time markers; item prioritisation.", "say": "Focus on the short-answer section for the next 10 minutes.", "nccd": "Supplementary", "ev": "AADPA 2022"},
    "P17": {"title": "Struggles to transition", "cat": "Flexibility", "barrier": "Shifting / Transitioning", "try": "5-min/2-min warnings; concrete pack-up steps.", "say": "In two minutes, laptops close. Clear your desk then.", "nccd": "Universal", "ev": "Expert Consensus"},
    "P18": {"title": "Overwhelmed in group work", "cat": "Communication", "barrier": "Selective Attention / Social Load", "try": "Defined roles; reduced social ambiguity.", "say": "Your job in this group is to record the three main ideas.", "nccd": "Supplementary", "ev": "Expert Consensus"},
    "P19": {"title": "Forgets to submit completed work", "cat": "Assessment", "barrier": "Prospective Memory", "try": "End-of-lesson submission routine; reminder cues.", "say": "Phone out—set a reminder to upload this as soon as you get home.", "nccd": "Supplementary", "ev": "Expert Consensus"},
    "P20": {"title": "Distracted by laptop/tech", "cat": "Attention", "barrier": "Inhibition / Selective Attention", "try": "Screens at 45 degrees; restricted tabs; seating.", "say": "Laptops at 45 degrees while I explain the next section.", "nccd": "Universal", "ev": "Expert Consensus"},
}

# --- 3. THE COMPLETE EXECUTIVE FUNCTION LIBRARY (16 ITEMS) ---
ef_lib = {
    "Inhibition / Impulse Control": "The ability to hold back an immediate response or resist a distraction. *Secondary Example: Calling out or clicking 'submit' before checking work.*",
    "Working Memory": "Holding and using information in mind while performing a task. *Secondary Example: Forgetting the second half of a teacher's instruction.*",
    "Task Initiation": "The ability to begin a task in a timely manner. *Secondary Example: Sitting frozen for 15 minutes before writing the first sentence.*",
    "Sustained Attention": "Maintaining focus on a task over time despite boredom or fatigue. *Secondary Example: Drifting off during a 20-minute silent reading block.*",
    "Selective Attention": "Focusing on relevant information while filtering out distractions. *Secondary Example: Focusing on the teacher's voice while a lawnmower is outside.*",
    "Shifting / Cognitive Flexibility": "The ability to transition between tasks or change strategies. *Secondary Example: Moving easily from a Maths mindset to an English mindset.*",
    "Emotional Control": "Managing emotions to achieve a goal or finish a task. *Secondary Example: Responding calmly to a low grade instead of tearing up the paper.*",
    "Self-Monitoring": "Checking one's own performance and behavior. *Secondary Example: Noticing you are talking too loud and adjusting your volume.*",
    "Planning": "Creating a roadmap to reach a goal. *Secondary Example: Breaking a 2000-word essay into 4 distinct chunks over 4 nights.*",
    "Prioritising": "Deciding which tasks are most important and should be done first. *Secondary Example: Doing the 'big mark' question before the 'easy' questions.*",
    "Organisation": "Keeping track of information and materials. *Secondary Example: Knowing exactly which folder contains the draft that is due today.*",
    "Time Awareness": "The 'sense' of how much time has passed and how much is left. *Secondary Example: Realising that 30 minutes has passed and you've only written 10 words.*",
    "Time Management": "Allocating and using time effectively. *Secondary Example: Leaving enough time to proofread before the bell rings.*",
    "Goal-Directed Persistence": "Staying the course to reach a goal even when it is difficult. *Secondary Example: Finishing the final 5 maths problems even though they are very hard.*",
    "Prospective Memory": "Remembering to do something in the future. *Secondary Example: Remembering to hand in a permission slip when you walk past the office.*",
    "Metacognition": "The ability to think about one's own thinking and learning strategies. *Secondary Example: Realising 'I study better with flashcards than re-reading notes'.*"
}

# --- 4. APP NAVIGATION & UI ---
with st.sidebar:
    st.image("https://via.placeholder.com/200x60?text=VANGUARD+COACHING")
    st.markdown("---")
    nav = st.radio("Menu", ["Search Behaviors", "Rapid Response", "EF Library", "Support Plan Export"])
    st.markdown("---")
    st.caption("Evidence-Informed Secondary Support. © Vanguard Coaching.")

# --- TOOL 1: SEARCH ---
if nav == "Search Behaviors":
    st.title("What are you noticing?")
    query = st.text_input("🔍 Search behavior, area, or barrier...", placeholder="e.g. 'planning', 'memory', 'writing'")
    
    # Logic to show matching cards
    for id, item in db.items():
        if query.lower() in item['title'].lower() or query.lower() in item['barrier'].lower() or query.lower() in item['cat'].lower():
            st.markdown(f"""
            <div class="support-card">
                <span class="nccd-badge">{item['cat']} | NCCD: {item['nccd']}</span>
                <h3 style="margin:5px 0;">{item['title']}</h3>
                <p style="margin:0;"><strong>Hypothesis:</strong> {item['barrier']}</p>
                <div class="script-box">"{item['say']}"</div>
                <p style="margin:0;"><strong>Strategy:</strong> {item['try']}</p>
            </div>
            """, unsafe_allow_html=True)

# --- TOOL 2: RAPID RESPONSE ---
elif nav == "Rapid Response":
    st.title("🚀 30-Second Response")
    choice = st.selectbox("I have a student who...", ["Select a presentation..."] + [v['title'] for v in db.values()])
    
    if choice != "Select a presentation...":
        data = next(v for v in db.values() if v['title'] == choice)
        c1, c2 = st.columns(2)
        with c1:
            st.error(f"**Barrier:** {data['barrier']}")
            st.success(f"**Try Now:** {data['try']}")
        with c2:
            st.info(f"**What to Say:**")
            st.markdown(f'"{data["say"]}"')
        st.caption(f"Source: {data['ev']}")

# --- TOOL 3: EF LIBRARY (The Missing Pieces) ---
elif nav == "EF Library":
    st.title("Executive Function Reference")
    st.markdown("Every executive function mentioned in the Vanguard Mastery program, defined for secondary teachers.")
    
    search_ef = st.text_input("🔍 Search EF (e.g. 'planning', 'emotional')", placeholder="Search...")
    
    for ef, definition in ef_lib.items():
        if search_ef.lower() in ef.lower():
            with st.expander(ef):
                st.markdown(f"<span class='ef-header'>{ef}</span>", unsafe_allow_html=True)
                st.write(definition)
                st.caption("Related Behaviors: " + ", ".join([v['title'] for v in db.values() if ef.split(' ')[0] in v['barrier']]))

# --- TOOL 4: EXPORT ---
elif nav == "Support Plan Export":
    st.title("📄 Support Summary")
    initials = st.text_input("Student Initials")
    selections = st.multiselect("Select observed behaviors:", [v['title'] for v in db.values()])
    
    if st.button("Generate Summary"):
        st.markdown(f"### Vanguard Support Summary: {initials}")
        for s in selections:
            item = next(v for v in db.values() if v['title'] == s)
            st.write(f"- **{s}:** Use {item['try']} (NCCD: {item['nccd']})")
