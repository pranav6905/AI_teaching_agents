import streamlit as st
import json
from agents import EducationalAgents

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Educator",
    page_icon="🇮🇳",
    layout="wide"
)

st.title("Eklavya: Agent-Based Lesson Generator")

# --- INITIALIZE AGENTS ---
try:
    agents = EducationalAgents()
except Exception as e:
    st.error(f"⚠️ Agent Setup Error: {e}. Please check your .env file.")
    st.stop()

# --- STATE MANAGEMENT ---
if 'final_content' not in st.session_state:
    st.session_state.final_content = None
    st.session_state.draft_content = None
    st.session_state.review_data = None
    st.session_state.grade_context = None

# --- SIDEBAR INPUTS ---
with st.sidebar:
    st.header("Lesson Settings")
    grade = st.number_input("Grade Level", min_value=1, max_value=10, value=4)
    topic = st.text_input("Topic", placeholder="e.g., Types of Plants")
    generate_btn = st.button("Generate Lesson", type="primary")

# --- MAIN LOGIC ---
if generate_btn:
    if not topic:
        st.error("Please enter a topic!")
    else:
        # Clear previous state
        st.session_state.final_content = None
        
        with st.spinner("Agents are collaborating..."):
            try:
                # 1. Get Context (Ground Truth Rules)
                grade_rules = agents.get_grade_context(grade)
                st.session_state.grade_context = grade_rules
                
                # 2. Generator Agent (Draft)
                draft = agents.generator_agent(grade, topic)
                st.session_state.draft_content = draft
                
                # 3. Reviewer Agent (Audit)
                review = agents.reviewer_agent(draft, grade)
                st.session_state.review_data = review
                
                # 4. Refinement Logic
                if review.get("status") == "fail":
                    feedback_str = str(review.get("feedback"))
                    final = agents.generator_agent(grade, topic, feedback=feedback_str)
                else:
                    final = draft
                st.session_state.final_content = final
                
            except Exception as e:
                st.error(f"Error in pipeline: {e}")

# --- DISPLAY OUTPUT ---
if st.session_state.final_content:
    draft = st.session_state.draft_content
    review = st.session_state.review_data
    final = st.session_state.final_content
    rules = st.session_state.grade_context

    # --- TOP SECTION: 2 COLUMNS (DRAFT vs REVIEW) ---
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📝 Initial Draft")
        with st.container(border=True):
            st.caption("Raw output from Generator Agent")
            st.write(draft.get('explanation'))

    with col2:
        st.subheader("🧐 Reviewer Feedback")
        with st.container(border=True):
            # Status Banner
            if review.get("status") == "pass":
                st.success("✅ **STATUS: PASS**")
            else:
                st.error("❌ **STATUS: FAIL**")
            
            # Feedback List
            feedback_items = review.get("feedback", [])
            if feedback_items:
                st.write("**Issues Detected:**")
                if isinstance(feedback_items, list):
                    for item in feedback_items:
                        st.info(f"- {item}")
                else:
                    st.info(feedback_items)
            else:
                st.success("No issues found. Content is aligned.")

    st.divider()

    # --- BOTTOM SECTION: FINAL CONTENT ---
    st.subheader(f"📚 Final Refined Content: {topic}")
    
    # Explanation
    with st.container(border=True):
        st.markdown("#### Explanation")
        st.write(final.get("explanation"))

    # Assessment Questions
    st.markdown("#### 🧠 Assessment Questions")
    if final.get("mcqs"):
        for i, mcq in enumerate(final["mcqs"]):
            with st.expander(f"Question {i+1}: {mcq.get('question')}"):
                for option in mcq.get('options', []):
                    st.write(f"- {option}")
                st.success(f"**Correct Answer:** {mcq.get('answer')}")


