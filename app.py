import streamlit as st
from services.candidate_service import CandidateService
from services.question_service import generate_questions
from utils.fallback import fallback_message

st.set_page_config(page_title="TalentScout Hiring Assistant", layout="wide")
st.title("🤖 TalentScout Hiring Assistant")

if "candidate" not in st.session_state:
    st.session_state.candidate = CandidateService()

st.markdown("Type **exit** or **quit** anytime to end the conversation.")

with st.form("candidate_form"):
    st.subheader("Candidate Information")
    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone Number")
    experience = st.text_input("Years of Experience")
    position = st.text_input("Desired Position(s)")
    location = st.text_input("Current Location")
    tech_stack = st.text_area("Tech Stack (comma separated)")
    submitted = st.form_submit_button("Submit")

if submitted:
    st.session_state.candidate.save(
        name, email, phone, experience, position, location, tech_stack
    )
    st.success("Candidate details saved successfully.")

    st.subheader("Generated Technical Questions")
    questions = generate_questions(
        tech_stack=tech_stack,
        role=position,
        experience=experience
)

    if isinstance(questions, dict):
        for tech, sections in questions.items():
            st.markdown(f"### {tech}")

            for section, qs in sections.items():
                st.markdown(f"**{section.capitalize()} Questions**")
                for i, q in enumerate(qs, start=1):
                    st.markdown(f"{i}. {q}")
    else:
        st.markdown(questions)

if st.button("End Conversation"):
    st.info("Thank you for applying! Our recruitment team will contact you soon.")