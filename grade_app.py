import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Grade Calculator App",
    page_icon="🎓",
    layout="centered"
)

# Custom CSS for Modern UI/UX Design
st.markdown("""
    <style>
    /* Gradient Header Styling */
    .header-card {
        background: linear-gradient(135deg, #1e1e2f 0%, #2a2a40 100%);
        padding: 2rem;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
        text-align: center;
        margin-bottom: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .header-title {
        color: #ffffff;
        font-size: 2.2rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
    }
    
    .header-subtitle {
        color: #a0a0b0;
        font-size: 1rem;
    }

    /* Result Card Container */
    .result-card {
        padding: 1.8rem;
        border-radius: 16px;
        margin-top: 1.5rem;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        transition: transform 0.2s ease-in-out;
    }
    
    .grade-badge {
        font-size: 4rem;
        font-weight: 800;
        margin: 0.5rem 0;
        line-height: 1;
    }
    
    .grade-title {
        font-size: 1.2rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .grade-desc {
        font-size: 1.1rem;
        font-weight: 500;
        margin-top: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header Section
st.markdown("""
    <div class="header-card">
        <div class="header-title">🎓 Grade Evaluator</div>
        <div class="header-subtitle">Enter a numerical score between <strong>0 and 100</strong> to get your grade</div>
    </div>
""", unsafe_allow_html=True)

# Input Section with Form
with st.form("grade_form", clear_on_submit=False):
    score_input = st.number_input(
        "Enter your numerical score:",
        value=85.0,
        step=1.0,
        format="%.1f",
        help="Valid grade range is 0 to 100 inclusive."
    )
    
    submit_button = st.form_submit_button("Calculate Grade 🚀", use_container_width=True)

# Processing & Validation Logic (Test cases handler)
if submit_button or score_input is not None:
    # ❌ Testcase 1: Out-of-bounds inputs (< 0 or > 100)
    if score_input < 0 or score_input > 100:
        st.error(f"❌ **Invalid Grade Entered:** `{score_input:.1f}`")
        st.warning("⚠️ **Range Error:** Please enter a correct grade between **0 and 100**.")
        st.info("💡 **Valid Range:** 0 ≤ Grade ≤ 100")
    else:
        # ✅ Testcase 2: Valid inputs between 0 and 100
        if score_input >= 90:
            grade = "A"
            status = "Excellent / Outstanding Performance! 🌟"
            color = "#10B981"       # Emerald Green
            bg_color = "rgba(16, 185, 129, 0.12)"
            border_color = "#10B981"
        elif score_input >= 80:
            grade = "B"
            status = "Very Good / Great Job! 👍"
            color = "#3B82F6"       # Vibrant Blue
            bg_color = "rgba(59, 130, 246, 0.12)"
            border_color = "#3B82F6"
        elif score_input >= 70:
            grade = "C"
            status = "Good / Satisfactory Effort! 👌"
            color = "#F59E0B"       # Warm Amber
            bg_color = "rgba(245, 158, 11, 0.12)"
            border_color = "#F59E0B"
        elif score_input >= 60:
            grade = "D"
            status = "Pass / Needs Improvement ⚠️"
            color = "#F97316"       # Vibrant Orange
            bg_color = "rgba(249, 115, 22, 0.12)"
            border_color = "#F97316"
        else:
            grade = "F"
            status = "Fail / Keep Trying! ❌"
            color = "#EF4444"       # Coral Red
            bg_color = "rgba(239, 68, 68, 0.12)"
            border_color = "#EF4444"

        # Success Message for Valid Entry
        st.success(f"✅ **Valid Grade:** `{score_input:.1f} / 100` entered successfully.")
        
        # Visual Score Progress Gauge
        st.progress(score_input / 100.0, text=f"Score Gauge: {score_input:.1f}%")

        # Custom Styled Result Card
        st.markdown(f"""
            <div class="result-card" style="background-color: {bg_color}; border: 2px solid {border_color};">
                <div class="grade-title" style="color: {color};">Assigned Letter Grade</div>
                <div class="grade-badge" style="color: {color};">{grade}</div>
                <div class="grade-desc" style="color: #ffffff;">{status}</div>
            </div>
        """, unsafe_allow_html=True)

        # Performance Breakdown Columns
        st.write("")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="Score Entered", value=f"{score_input:.1f}")
        with col2:
            st.metric(label="Letter Grade", value=grade)
        with col3:
            result_status = "PASSED ✅" if score_input >= 60 else "FAILED ❌"
            st.metric(label="Result Status", value=result_status)