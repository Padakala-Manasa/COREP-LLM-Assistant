import streamlit as st
import json
import os
from corep_backend import retrieve_rules, fake_llm_output, validate_output, save_audit_log

st.set_page_config(page_title="PRA COREP Assistant", layout="wide")

# ===========================
# GLOBAL DARK THEME + SIDEBAR CSS
# ===========================
st.markdown("""
<style>
body {
    background-color: #0b0f14;
    color: white;
}

/* Sidebar background */
[data-testid="stSidebar"] {
    background-color: #0b0f14;
    padding: 12px;
}

/* Sidebar card container */
.sidebar-card {
    background: linear-gradient(135deg, #0b0f14, #111827);
    border-radius: 16px;
    padding: 16px;
    box-shadow: 0px 4px 15px rgba(0, 255, 255, 0.15);
    margin-bottom: 12px;
}

/* Big navigation buttons */
.nav-btn {
    width: 100%;
    padding: 16px 14px;
    margin: 8px 0;
    border-radius: 12px;
    font-size: 18px;
    font-weight: 700;
    text-align: left;
    background: #111827;
    color: white;
    border: 1px solid #1f2937;
    box-shadow: 0px 4px 10px rgba(0, 255, 255, 0.12);
}

/* Hover effect */
.nav-btn:hover {
    background: linear-gradient(90deg, #06b6d4, #22c55e);
    color: black;
}

/* Header card */
.header-card {
    background: linear-gradient(135deg, #111827, #1f2937);
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 0px 15px rgba(0, 255, 255, 0.2);
    margin-bottom: 20px;
}

/* Content cards */
.card {
    background-color: #111827;
    padding: 15px;
    border-radius: 12px;
    box-shadow: 0px 4px 15px rgba(0, 255, 255, 0.15);
    margin-bottom: 15px;
}

/* Main button */
div.stButton > button {
    background: linear-gradient(90deg, #06b6d4, #22c55e);
    color: black;
    font-weight: bold;
    border-radius: 8px;
    border: none;
}
</style>
""", unsafe_allow_html=True)

# ===========================
# CLEAN + FILLED SIDEBAR
# ===========================

# ---- BRANDING CARD ----
with st.sidebar:
    st.markdown('<div class="sidebar-card">', unsafe_allow_html=True)
    st.markdown("### 🚀 **COREP Assistant**")
    st.markdown("**AI-powered regulatory reporting prototype**")
    st.markdown("---")
   
    st.markdown("</div>", unsafe_allow_html=True)

# ---- SESSION STATE ----
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ---- NAVIGATION BUTTONS ----
with st.sidebar:
    

    if st.button("🏠 Home", key="nav_home", use_container_width=True):
        st.session_state.page = "Home"

    if st.button("📄 Generate COREP", key="nav_gen", use_container_width=True):
        st.session_state.page = "Generate"

    if st.button("🗂️ Audit Logs", key="nav_audit", use_container_width=True):
        st.session_state.page = "Audit"

# ---- INFO CARD ----
with st.sidebar:
    st.markdown('<div class="sidebar-card">', unsafe_allow_html=True)
    st.markdown("### ℹ️ About")
    st.markdown("""
- RAG-based rule retrieval  
- LLM reasoning  
- COREP mapping  
- Auto validation  
- Full audit trail  
""")
    st.markdown("</div>", unsafe_allow_html=True)

# ---- FOOTER ----
with st.sidebar:
    st.markdown("<small>© COREP Assistant Prototype</small>", unsafe_allow_html=True)

page = st.session_state.page

# ===========================
# PAGES
# ===========================

# --------- HOME PAGE ----------
if page == "Home":

    st.markdown('<div class="header-card">', unsafe_allow_html=True)
    st.title("🏦 PRA COREP LLM Reporting Assistant")
    st.write("""
    This prototype demonstrates:
    • RAG retrieval of PRA rules  
    • LLM reasoning (simulated)  
    • COREP template mapping  
    • Validation checks  
    • Full audit trail  
    """)
    st.markdown('</div>', unsafe_allow_html=True)

# --------- GENERATE COREP ----------
elif page == "Generate":

    st.markdown('<div class="header-card">', unsafe_allow_html=True)
    st.title("📄 Generate COREP Output")
    st.markdown('</div>', unsafe_allow_html=True)

    question = st.text_area("📝 Enter regulatory question:")
    scenario = st.text_area("📌 Describe reporting scenario:")

    if st.button("🚀 Generate Report"):

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📚 Retrieved PRA Rules")
        rules = retrieve_rules(question)
        for r in rules:
            st.write("• " + r)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("🤖 LLM Structured Output")

        llm_json = fake_llm_output(question, scenario)
        st.json(llm_json)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("✅ Validation")
        errors = validate_output(llm_json)

        if errors:
            for e in errors:
                st.error("❌ " + e)
        else:
            st.success("All validations passed")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📊 COREP Template View")
        st.table({
            "Template": [llm_json["template"]],
            "Field Code": [llm_json["field_code"]],
            "Field Name": [llm_json["field_name"]],
            "Value (GBP)": [llm_json["value_gbp"]],
        })
        st.markdown('</div>', unsafe_allow_html=True)

        log_file = save_audit_log(question, scenario, rules, llm_json, errors)
        st.write(f"🗂️ Audit log saved to: `{log_file}`")

# --------- AUDIT LOG VIEWER ----------
else:

    st.markdown('<div class="header-card">', unsafe_allow_html=True)
    st.title("🗂️ Audit Log Viewer")
    st.markdown('</div>', unsafe_allow_html=True)

    if not os.path.exists("audit") or not os.listdir("audit"):
        st.warning("No audit logs yet.")
    else:
        selected = st.selectbox("Select log:", os.listdir("audit"))
        with open(f"audit/{selected}") as f:
            st.json(json.load(f))
