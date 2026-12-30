# Internship Eligibility Theorem Prover

## Overview
The Internship Eligibility Theorem Prover is a local, rule-based expert system that evaluates a sample student profile against configurable internship criteria. It treats student details as facts, applies logical rules, and explains how each criterion contributed to the final result.

## Features
- Interactive Streamlit interface for entering student details.
- Sample profiles for quick demonstration.
- Rule-based evaluation of CGPA, attendance, active backlogs, skills, and completed courses.
- Transparent pass/fail explanation for every criterion.
- Suggested areas to review when criteria are not met.
- CSV export of an evaluation summary.
- Rule configuration displayed from a bundled JSON file.
- Fully local operation with no paid APIs or API keys.

## Tech Stack
- Python 3.9+
- Streamlit
- pandas
- JSON

## Project Structure
```text
Internship_Eligibility_Theorem_Prover/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── rules.json
```

## Setup and Run
1. Install Python 3.9 or newer.
2. Open a terminal in the project folder.
3. (Optional) Create a virtual environment:
   - Windows: `python -m venv .venv` then `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` then `source .venv/bin/activate`
4. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the app:
   ```bash
   streamlit run app.py
   ```
6. Open the local address shown in the terminal, usually `http://localhost:8501`.

## Customising the Rules
Edit `data/rules.json` to change the illustrative thresholds and explanations. The `id` values are used by the rule engine and should remain unchanged unless the evaluation logic in `app.py` is also updated.

## Important Note
This is an educational demonstration of a transparent rule-based system. Its criteria are illustrative and must not be treated as official employer requirements or as a substitute for an organisation's recruitment process.
