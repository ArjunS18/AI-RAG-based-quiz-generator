import streamlit as st
import os
from ingestion.s3_loader import upload_file
from ingestion.ingestion_pipeline import ingest_file
from vector_store.faiss_store import FAISSStore
from rag.retriever import retrieve
from rag.quiz_generator import generate_quiz
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

S3_BUCKET = os.getenv("S3_BUCKET")
AWS_REGION = os.getenv("AWS_REGION")

st.title("AWS Certification Quiz Agent")

if "vector_store" not in st.session_state:
    st.session_state.vector_store = FAISSStore()

if "quiz_data" not in st.session_state:
    st.session_state.quiz_data = None

if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}


uploaded_file = st.file_uploader("Upload Study Material (.md or .pdf)")

if uploaded_file:
    with st.spinner(f"Ingesting {uploaded_file.name}..."):
        upload_file(uploaded_file, S3_BUCKET, uploaded_file.name)
        ingest_file(S3_BUCKET, uploaded_file.name, st.session_state.vector_store)
    st.success(f"{uploaded_file.name} ingested successfully!")

query = st.text_input("Enter prompt for quiz generation")

@st.cache_data(show_spinner=False)
def generate_quiz_cached(query):
    context = retrieve(query, st.session_state.vector_store)
    return generate_quiz(context)

if st.button("Generate Quiz") and query:
    with st.spinner("Generating quiz..."):
        st.session_state.quiz_data = generate_quiz_cached(query)
        st.session_state.user_answers = {}  # reset answers
    st.success("Quiz generated successfully!")

#Display Quiz
quiz = st.session_state.quiz_data

if quiz:
    st.subheader("📝 Quiz")

    with st.form("quiz_form"):
        for idx, q in enumerate(quiz["questions"], start=1):
            st.markdown(f"### Q{idx}: {q['question']}")
            options = q["options"]
            option_keys = list(options.keys())

            selected = st.radio(
                "Select answer:",
                option_keys,
                format_func=lambda x: f"{x}. {options[x]}",
                key=f"q_{idx}",
                index=None
            )

            # Store selection in session state
            st.session_state.user_answers[f"q_{idx}"] = selected

        submitted = st.form_submit_button("Submit Quiz")

    if submitted:
        score = 0
        total = len(quiz["questions"])

        for idx, q in enumerate(quiz["questions"], start=1):
            user_answer = st.session_state.user_answers.get(f"q_{idx}")
            correct_answer = q["correct_answer"]

            correct_set = set(correct_answer.split(","))
            user_set = set(user_answer.split(",")) if user_answer else set()

            if user_set == correct_set:
                score += 1
                st.success(f"✅ Q{idx} Correct!")
            else:
                st.error(f"❌ Q{idx} Incorrect")
                st.write(f"**Correct Answer:** {correct_answer}")
                st.write(f"**Explanation:** {q['explanation']}")
                #st.info(f"**Source Chunk:** {q['source_chunk']}")
                st.caption(f"File: {q['source_file']}")

        st.success(f"🎯 Final Score: {score} / {total}")

# Clear All Data
if st.button("Clear All Data"):
    st.session_state.quiz_data = None
    st.session_state.user_answers = {}
    st.session_state.vector_store = FAISSStore()
    st.success("All data cleared.")