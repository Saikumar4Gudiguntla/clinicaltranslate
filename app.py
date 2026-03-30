import streamlit as st

# --- Page Config ---
st.set_page_config(
    page_title="ClinicalTranslate",
    page_icon="🏥",
    layout="centered"
)

# --- Styling ---
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono&display=swap');

    html, body, [class*="css"] {
        font-family: 'IBM Plex Sans', sans-serif;
    }

    .main { background-color: #f8f9fb; }

    .header-block {
        background: #0f3460;
        color: white;
        padding: 2rem 2rem 1.5rem 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
    }

    .header-block h1 {
        font-size: 1.8rem;
        font-weight: 600;
        margin: 0;
        letter-spacing: -0.5px;
    }

    .header-block p {
        font-size: 0.95rem;
        opacity: 0.8;
        margin: 0.4rem 0 0 0;
    }

    .tag {
        display: inline-block;
        background: #e8f4fd;
        color: #0f3460;
        font-size: 0.75rem;
        font-weight: 600;
        padding: 3px 10px;
        border-radius: 20px;
        margin-bottom: 1rem;
        letter-spacing: 0.5px;
        text-transform: uppercase;
    }

    .output-card {
        background: white;
        border-left: 4px solid #0f3460;
        border-radius: 8px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
    }

    .output-card h4 {
        color: #0f3460;
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
        font-weight: 600;
    }

    .output-card p {
        color: #1a1a2e;
        font-size: 1rem;
        line-height: 1.6;
        margin: 0;
    }

    .action-card {
        background: #0f3460;
        color: white;
        border-radius: 8px;
        padding: 1.5rem;
        margin-top: 0.5rem;
    }

    .action-card h4 {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        opacity: 0.7;
        margin-bottom: 0.5rem;
    }

    .action-card p {
        font-size: 1rem;
        line-height: 1.6;
        margin: 0;
        font-weight: 500;
    }

    .footer-note {
        text-align: center;
        color: #999;
        font-size: 0.8rem;
        margin-top: 2rem;
    }

    .stButton > button {
        background-color: #0f3460;
        color: white;
        border: none;
        padding: 0.6rem 2rem;
        border-radius: 6px;
        font-family: 'IBM Plex Sans', sans-serif;
        font-weight: 600;
        font-size: 0.95rem;
        width: 100%;
        cursor: pointer;
    }

    .stButton > button:hover {
        background-color: #16213e;
    }
</style>
""", unsafe_allow_html=True)


# --- Scenario Data ---
# Each scenario has role-specific outputs
SCENARIOS = {
    "Medication Reconciliation Workflow Update": {
        "raw": """FROM: Epic IT Operations
TO: All Clinical Staff
RE: System Update — Medication Reconciliation Module v4.2
Effective: Monday 06:00

The medication reconciliation workflow has been updated to align with CMS Condition of Participation §482.24. 
Reconciliation must now occur at three discrete points: admission, transfer, and discharge. 
The previous single-point reconciliation at admission has been deprecated. 
All orders must be verified against the updated MAR interface before sign-off. 
Failure to complete all three reconciliation checkpoints will trigger a compliance flag in the audit dashboard.""",

        "Nurse": {
            "plain": "The way you reconcile medications has changed. You now need to do it three times — when a patient arrives, when they transfer to another unit, and when they leave. The old single check at admission is no longer enough.",
            "impact": "This directly affects your handoff process. Every transfer now requires a medication check before the receiving unit can accept the patient. This will add steps to your transfer workflow.",
            "action": "Before your next shift: find the new reconciliation button in the MAR screen. It now shows three checkboxes — Admission, Transfer, Discharge. All three must be checked before the chart closes."
        },
        "Physician": {
            "plain": "Medication reconciliation is now required at three points in the patient journey — admission, transfer, and discharge — not just at admission as before.",
            "impact": "Your discharge orders will not finalize until the discharge reconciliation step is marked complete. This may affect your discharge timing if nursing has not completed their portion.",
            "action": "When writing discharge orders, confirm the medication reconciliation flag is green before signing. If it shows red, contact the floor nurse — they need to complete their checklist first."
        },
        "Informatics / IT Staff": {
            "plain": "The reconciliation module now enforces a three-checkpoint workflow tied to CMS §482.24 compliance requirements. The single admission checkpoint has been removed from the system.",
            "impact": "Audit dashboard will now flag any chart where all three reconciliation points are not completed. Expect help desk tickets from clinical staff unfamiliar with the new MAR interface layout.",
            "action": "Prepare a one-page visual guide showing the new three-checkpoint MAR screen. Send it to nurse managers before Monday 06:00. Monitor the compliance flag dashboard for the first 48 hours post-launch."
        }
    },

    "New Patient Documentation Requirement": {
        "raw": """FROM: Health Information Management
TO: All Clinical Departments
RE: Updated Documentation Standards — Social Determinants of Health (SDOH) Screening
Effective: Next Monday

Per new Joint Commission standards, all patients admitted for 48+ hours must complete SDOH screening 
using the Accountable Health Communities (AHC) tool within 24 hours of admission. 
Results must be documented in the designated SDOH section of the EHR — not in general notes. 
Referrals triggered by screening results should be routed through the new Care Coordination module. 
Non-compliance will affect Joint Commission accreditation review scores.""",

        "Nurse": {
            "plain": "Any patient staying 48 hours or more now needs a social needs screening within their first 24 hours. This is a short questionnaire about housing, food, transportation, and safety.",
            "impact": "This is a new task that falls in your first-24-hour workflow. It needs to go in the SDOH section — not your regular notes. If you put it in the wrong place, it won't count.",
            "action": "Find the SDOH tab in the patient chart — it sits between 'Allergies' and 'Care Plan.' Complete the AHC screening tool there. If the patient flags a need, the referral button appears automatically."
        },
        "Physician": {
            "plain": "Patients admitted for 48+ hours now require a social determinants of health screening documented within 24 hours. This is a Joint Commission requirement starting Monday.",
            "impact": "You don't complete the screening — nursing does. But you'll see the results in the SDOH tab, and flagged results may generate care coordination referrals that appear in your dashboard.",
            "action": "Check the SDOH tab when reviewing charts for patients past 24 hours of admission. If you see an incomplete flag, remind nursing. Joint Commission will audit this in their next review."
        },
        "Informatics / IT Staff": {
            "plain": "A new mandatory SDOH screening workflow using the AHC tool has been activated for patients with 48+ hour admissions. It must be documented in the dedicated SDOH module, not free-text notes.",
            "impact": "The system will not auto-remind staff during the pilot week. Expect documentation compliance to be low on day one. The Care Coordination referral module is new — staff have not been trained on it.",
            "action": "Add a 24-hour alert to the nursing worklist for all patients crossing the 48-hour admission threshold. Prioritize a 15-minute walkthrough of the Care Coordination module with charge nurses before Monday."
        }
    },

    "EHR Login & Security Protocol Change": {
        "raw": """FROM: IT Security
TO: All EHR Users  
RE: Multi-Factor Authentication Enforcement — Epic Access
Effective: This Weekend

Following a system security audit, MFA will be enforced for all Epic logins beginning Saturday night. 
Users must enroll their mobile device in the Duo Security platform before Saturday 23:59. 
Failure to enroll will result in loss of Epic access at 00:01 Sunday. 
Enrollment instructions have been sent to your hospital email. 
Contact the IT help desk at ext. 4357 for enrollment issues.
This change is mandatory and no extensions will be granted.""",

        "Nurse": {
            "plain": "Starting Sunday, you will need your phone to log into Epic. Every login will require a quick approval tap on your phone through an app called Duo. If you don't set it up before Saturday night, you won't be able to access Epic on Sunday.",
            "impact": "If you work a Sunday shift and haven't enrolled, you cannot log in. This is not optional and there are no extensions. This affects patient care directly.",
            "action": "Check your hospital email today for the Duo enrollment link. It takes 5 minutes. Download the Duo app, scan the QR code, done. If you have any trouble, call IT at ext. 4357 before Saturday."
        },
        "Physician": {
            "plain": "Epic will require two-step login verification starting Sunday. You'll approve each login from your phone using the Duo app. Enrollment must be completed before Saturday midnight.",
            "impact": "If you have weekend rounds or are on call Sunday, you must be enrolled before then. No Epic access means no order entry, no chart review, no documentation.",
            "action": "Enroll in Duo today using the link in your hospital email. Takes under 5 minutes. Keep your phone charged and accessible during Sunday rounds — you'll need it to approve each login."
        },
        "Informatics / IT Staff": {
            "plain": "MFA via Duo Security is being enforced for all Epic logins starting Sunday 00:01. Any user not enrolled by Saturday 23:59 loses access immediately with no grace period.",
            "impact": "Expect a high volume of help desk calls Saturday evening and Sunday morning. Clinical staff who work weekends and don't check email will be caught off guard. This will affect care delivery if not managed proactively.",
            "action": "Send a direct text alert to all clinical staff today — not just email. Post physical notices at nursing stations and physician lounges. Staff the help desk through Sunday morning. Prepare a 60-second enrollment walkthrough video for the TV screens in break rooms."
        }
    }
}


# --- Header ---
st.markdown("""
<div class="header-block">
    <h1>🏥 ClinicalTranslate</h1>
    <p>EHR update notices — translated for the people who actually use the system</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="tag">Prototype — Health Informatics</div>', unsafe_allow_html=True)

# --- Inputs ---
col1, col2 = st.columns([2, 1])

with col1:
    scenario_choice = st.selectbox(
        "Select an EHR update scenario",
        list(SCENARIOS.keys()),
        help="In production, staff would paste the actual update notice here"
    )

with col2:
    role_choice = st.selectbox(
        "I am a...",
        ["Nurse", "Physician", "Informatics / IT Staff"]
    )

# Show raw update
with st.expander("📋 View original IT update notice"):
    st.markdown(f"""
    <div style='background:#f1f1f1; padding:1rem; border-radius:6px; font-family:IBM Plex Mono, monospace; font-size:0.85rem; color:#333; white-space:pre-wrap;'>
{SCENARIOS[scenario_choice]['raw']}
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- Translate Button ---
if st.button("Translate for my role →"):

    data = SCENARIOS[scenario_choice][role_choice]

    st.markdown("### What this means for you")

    st.markdown(f"""
    <div class="output-card">
        <h4>📌 What changed</h4>
        <p>{data['plain']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="output-card">
        <h4>⚡ How it affects your role</h4>
        <p>{data['impact']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="action-card">
        <h4>✅ Your one action before next shift</h4>
        <p>{data['action']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="footer-note">
        Translated for: <strong>{role_choice}</strong> &nbsp;|&nbsp; 
        Scenario: <strong>{scenario_choice}</strong> &nbsp;|&nbsp;
        Built by Saikumar Gudiguntla — Clinical Informatics
    </div>
    """, unsafe_allow_html=True)
