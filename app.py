"""
Internship Eligibility Theorem Prover
A local rule-based expert system that evaluates internship eligibility from
student details, explains each rule, and provides an actionable summary.
"""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).parent
RULES_PATH = BASE_DIR / "data" / "rules.json"

st.set_page_config(
    page_title="Internship Eligibility Theorem Prover",
    page_icon="🎯",
    layout="wide",
)

@st.cache_data
def load_rules():
    """Load transparent eligibility rules bundled with the project."""
    with RULES_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)

RULES = load_rules()

# A small example dataset is provided for quick testing and demonstration.
SAMPLE_STUDENTS = {
    "Sample: Eligible profile": {
        "cgpa": 8.2, "attendance": 88, "backlogs": 0,
        "skills": ["Python", "SQL", "Communication"],
        "courses": 3,
    },
    "Sample: Needs improvement": {
        "cgpa": 6.4, "attendance": 72, "backlogs": 1,
        "skills": ["Python"], "courses": 1,
    },
    "Sample: Strong academic profile": {
        "cgpa": 9.1, "attendance": 95, "backlogs": 0,
        "skills": ["Python", "SQL", "Machine Learning", "Communication"],
        "courses": 5,
    },
}

def evaluate_student(cgpa, attendance, backlogs, skills, courses):
    """
    Apply a transparent set of logical rules.
    The decision is a project demonstration, not an actual employer decision.
    """
    checks = []
    for rule in RULES["rules"]:
        key = rule["id"]
        if key == "cgpa":
            passed = cgpa >= rule["minimum"]
            actual = f"{cgpa:.2f}"
            requirement = f"At least {rule['minimum']:.1f}"
        elif key == "attendance":
            passed = attendance >= rule["minimum"]
            actual = f"{attendance:.1f}%"
            requirement = f"At least {rule['minimum']:.0f}%"
        elif key == "backlogs":
            passed = backlogs <= rule["maximum"]
            actual = str(backlogs)
            requirement = f"At most {rule['maximum']}"
        elif key == "skills":
            matched = [s for s in skills if s in rule["accepted_skills"]]
            passed = len(matched) >= rule["minimum_count"]
            actual = f"{len(matched)} relevant skill(s): {', '.join(matched) if matched else 'None'}"
            requirement = f"At least {rule['minimum_count']} relevant skill(s)"
        elif key == "courses":
            passed = courses >= rule["minimum"]
            actual = str(courses)
            requirement = f"At least {rule['minimum']} completed course(s)"
        else:
            continue

        checks.append({
            "Rule": rule["name"],
            "Input": actual,
            "Requirement": requirement,
            "Result": "Passed" if passed else "Not met",
            "Explanation": rule["explanation"],
        })

    eligible = all(item["Result"] == "Passed" for item in checks)
    return eligible, checks

st.markdown("""
<style>
.hero {padding: 1.25rem 1.4rem; border-radius: 16px;
       background: linear-gradient(115deg,#eef2ff,#f5f3ff);
       border: 1px solid #e0e7ff;}
.hero h1 {color:#4338a8; margin:0;}
.hero p {color:#475569; margin:.4rem 0 0;}
.small-note {color:#64748b; font-size:.88rem;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🎯 Eligibility Prover")
    page = st.radio("Navigate", ["Evaluate Student", "How It Works", "Rule Configuration"])
    st.divider()
    st.caption("Local rule-based decision support demo")

if page == "Evaluate Student":
    st.markdown(
        '<div class="hero"><h1>Internship Eligibility Theorem Prover</h1>'
        '<p>Enter student information and let the rule engine evaluate each criterion.</p></div>',
        unsafe_allow_html=True,
    )
    st.write("")
    preset = st.selectbox("Load a sample profile", ["Custom profile", *SAMPLE_STUDENTS.keys()])
    selected = SAMPLE_STUDENTS.get(preset, SAMPLE_STUDENTS["Sample: Eligible profile"])

    with st.form("student_form"):
        st.subheader("Student details")
        left, right = st.columns(2)
        with left:
            cgpa = st.number_input("CGPA (0–10)", min_value=0.0, max_value=10.0,
                                   value=float(selected["cgpa"]), step=0.1, format="%.2f")
            attendance = st.number_input("Attendance (%)", min_value=0.0, max_value=100.0,
                                         value=float(selected["attendance"]), step=1.0)
            backlogs = st.number_input("Active backlogs", min_value=0, max_value=30,
                                       value=int(selected["backlogs"]), step=1)
        with right:
            skills = st.multiselect(
                "Skills",
                ["Python", "SQL", "Machine Learning", "Data Analysis",
                 "Communication", "Java", "Web Development", "Problem Solving"],
                default=selected["skills"],
            )
            courses = st.number_input("Relevant courses completed", min_value=0,
                                      max_value=50, value=int(selected["courses"]), step=1)
            student_label = st.text_input("Student reference (optional)", value="Student 001")
        submitted = st.form_submit_button("🔍 Prove Eligibility", type="primary", use_container_width=True)

    if submitted:
        eligible, checks = evaluate_student(cgpa, attendance, backlogs, skills, courses)
        st.session_state["last_result"] = {
            "eligible": eligible, "checks": checks, "student": student_label,
            "cgpa": cgpa, "attendance": attendance, "backlogs": backlogs,
            "skills": skills, "courses": courses,
        }

    if "last_result" in st.session_state:
        result = st.session_state["last_result"]
        st.divider()
        st.subheader(f"Evaluation result — {result['student'] or 'Student'}")
        if result["eligible"]:
            st.success("The rule engine concludes: ELIGIBLE under the configured demo rules.")
        else:
            st.warning("The rule engine concludes: NOT YET ELIGIBLE under the configured demo rules.")
        passed = sum(row["Result"] == "Passed" for row in result["checks"])
        st.progress(passed / len(result["checks"]))
        st.caption(f"{passed} of {len(result['checks'])} criteria passed.")
        table = pd.DataFrame(result["checks"])
        st.dataframe(table, use_container_width=True, hide_index=True)
        unmet = [row["Rule"] for row in result["checks"] if row["Result"] != "Passed"]
        if unmet:
            st.markdown("**Suggested areas to review**")
            for item in unmet:
                st.markdown(f"- Review the **{item}** criterion.")
        else:
            st.info("All configured criteria are satisfied. Continue building skills and experience.")
        export = pd.DataFrame([{
            "Student": result["student"],
            "CGPA": result["cgpa"],
            "Attendance": result["attendance"],
            "Backlogs": result["backlogs"],
            "Skills": ", ".join(result["skills"]),
            "Courses completed": result["courses"],
            "Decision": "Eligible" if result["eligible"] else "Not yet eligible",
            "Criteria passed": f"{passed}/{len(result['checks'])}",
        }])
        st.download_button("⬇️ Download evaluation summary (CSV)",
                           export.to_csv(index=False).encode("utf-8"),
                           "internship_eligibility_result.csv", "text/csv")

elif page == "How It Works":
    st.title("🧠 How the theorem prover works")
    st.write(
        "This project uses a small explainable expert system. Student inputs are treated "
        "as facts. The rule engine checks those facts against each eligibility rule, "
        "then combines the outcomes to reach a conclusion."
    )
    st.subheader("Decision flow")
    st.code(
        "Student details\n"
        "      ↓\n"
        "Convert inputs into facts\n"
        "      ↓\n"
        "Apply eligibility rules\n"
        "      ↓\n"
        "Check every criterion\n"
        "      ↓\n"
        "Eligible / Not yet eligible\n"
        "      ↓\n"
        "Explain the result",
        language="text",
    )
    st.subheader("Logical conclusion")
    st.latex(r"Eligible = CGPA_{pass} \\land Attendance_{pass} \\land Backlogs_{pass} \\land Skills_{pass} \\land Courses_{pass}")
    st.info("The system is deterministic: the same inputs and rules always produce the same result.")
    st.subheader("Example facts")
    st.markdown("- CGPA = 8.2\n- Attendance = 88%\n- Active backlogs = 0\n- Skills include Python and SQL\n- Relevant courses completed = 3")

else:
    st.title("⚙️ Rule Configuration")
    st.write("The following rules are loaded from `data/rules.json`. Edit that file to customise the demo criteria.")
    rules_df = pd.DataFrame(RULES["rules"])
    st.dataframe(rules_df, use_container_width=True, hide_index=True)
    st.warning(
        "These thresholds are illustrative project settings only. Real internship "
        "requirements vary by organisation and role. This tool is not an official "
        "recruitment, academic, or employment decision."
    )
    st.subheader("Project limitations")
    st.markdown(
        "- Uses explicit logical rules, not a trained machine-learning model.\n"
        "- Does not verify documents or independently validate student-provided details.\n"
        "- A failed criterion indicates a mismatch with this demo configuration, not a judgement of ability."
    )
