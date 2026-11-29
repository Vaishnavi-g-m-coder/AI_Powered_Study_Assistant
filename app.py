import streamlit as st
import pandas as pd

from pdf_utils import extract_text_from_pdf
from ai_service import generate_summary, extract_keywords, generate_quiz


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="📚",
    layout="wide"
)


# --------------------------------
# SESSION STATE
# --------------------------------

if "summary" not in st.session_state:
    st.session_state.summary = ""

if "keywords" not in st.session_state:
    st.session_state.keywords = ""

if "quiz" not in st.session_state:
    st.session_state.quiz = None

if "quiz_submitted" not in st.session_state:
    st.session_state.quiz_submitted = False


# --------------------------------
# APPLICATION HEADER
# --------------------------------

st.title("📚 AI-Powered Study Assistant")

st.write(
    "Transform your study materials into summaries, "
    "important keywords and interactive quizzes using Generative AI."
)

st.divider()


# --------------------------------
# SIDEBAR
# --------------------------------

st.sidebar.title("📚 Study Assistant")

st.sidebar.write("Your AI-powered learning companion.")

st.sidebar.markdown(
    """
    ### Features
    - PDF Text Extraction
    - AI Summary Generation
    - Keyword Extraction
    - MCQ Quiz Generation
    - Quiz Score Calculation
    - Evaluation Metrics
    """
)


# --------------------------------
# STUDY MATERIAL INPUT
# --------------------------------

st.header("📄 Upload Study Material")

uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)

study_text = ""

if uploaded_file is not None:

    try:

        study_text = extract_text_from_pdf(uploaded_file)

        if study_text:

            st.success("PDF uploaded successfully!")

            with st.expander("View extracted text"):
                st.text_area(
                    "Extracted Content",
                    study_text,
                    height=200
                )

        else:

            st.warning("No readable text found in this PDF.")

    except Exception as e:

        st.error(f"PDF extraction failed: {e}")


st.subheader("Or Paste Your Study Material")

manual_text = st.text_area(
    "Enter your educational content here",
    height=200,
    placeholder="Paste your study material..."
)

if manual_text.strip():
    study_text = manual_text.strip()


# --------------------------------
# AI STUDY TOOLS
# --------------------------------

if study_text.strip():

    st.divider()

    st.header("🤖 AI Study Tools")

    col1, col2 = st.columns(2)

    with col1:

        if st.button("📚 Generate Summary", use_container_width=True):

            with st.spinner("Generating summary..."):

                try:

                    st.session_state.summary = generate_summary(
                        study_text
                    )

                except Exception as e:

                    st.error(f"Summary generation failed: {e}")

        if st.session_state.summary:

            st.subheader("Generated Summary")

            st.write(st.session_state.summary)

            st.download_button(
                "Download Summary",
                st.session_state.summary,
                file_name="study_summary.txt"
            )


    with col2:

        if st.button("🔑 Extract Keywords", use_container_width=True):

            with st.spinner("Extracting keywords..."):

                try:

                    st.session_state.keywords = extract_keywords(
                        study_text
                    )

                except Exception as e:

                    st.error(f"Keyword extraction failed: {e}")

        if st.session_state.keywords:

            st.subheader("Important Keywords")

            st.write(st.session_state.keywords)

            st.download_button(
                "Download Keywords",
                st.session_state.keywords,
                file_name="important_keywords.txt"
            )


    # --------------------------------
    # QUIZ GENERATION
    # --------------------------------

    st.divider()

    st.header("📝 Generate Practice Quiz")

    if st.button("Generate 5 MCQ Questions"):

        with st.spinner("Generating quiz..."):

            try:

                st.session_state.quiz = generate_quiz(
                    study_text,
                    num_questions=5
                )

                st.session_state.quiz_submitted = False

            except Exception as e:

                st.error(f"Quiz generation failed: {e}")


    # --------------------------------
    # DISPLAY QUIZ
    # --------------------------------

    if st.session_state.quiz:

        st.subheader("Practice Quiz")

        answers = []

        for index, question in enumerate(
            st.session_state.quiz["questions"]
        ):

            st.write(
                f"**Question {index + 1}: {question['question']}**"
            )

            selected_answer = st.radio(
                "Select your answer:",
                question["options"],
                index=None,
                key=f"answer_{index}"
            )

            answers.append(selected_answer)


        if st.button("Submit Quiz"):

            if any(answer is None for answer in answers):

                st.warning("Please answer all questions.")

            else:

                score = 0

                for index, question in enumerate(
                    st.session_state.quiz["questions"]
                ):

                    if (
                        answers[index]
                        == question["correct_answer"]
                    ):

                        score += 1

                st.session_state.quiz_submitted = True

                st.session_state.quiz_score = score

                st.session_state.quiz_answers = answers


        if st.session_state.quiz_submitted:

            questions = st.session_state.quiz["questions"]

            score = st.session_state.quiz_score

            st.success(
                f"Your Score: {score}/{len(questions)}"
            )

            st.progress(score / len(questions))

            st.subheader("Quiz Feedback")

            for index, question in enumerate(questions):

                st.write(f"Question {index + 1}")

                st.write(
                    f"Your Answer: {st.session_state.quiz_answers[index]}"
                )

                st.write(
                    f"Correct Answer: {question['correct_answer']}"
                )

                st.write(
                    f"Explanation: {question['explanation']}"
                )


# --------------------------------
# EVALUATION RESULTS
# --------------------------------

st.divider()

st.header("📊 Model Evaluation Results")

st.write(
    "Performance metrics calculated using the prepared evaluation dataset."
)

if st.button("View Evaluation Results"):

    try:

        metrics = pd.read_csv(
            "results/average_metrics.csv",
            index_col=0
        )

        st.subheader("Average Evaluation Metrics")

        st.dataframe(metrics)

        st.subheader("Performance Graphs")

        st.image(
            "results/graphs/rouge_comparison.png",
            caption="ROUGE Score Comparison"
        )

        st.image(
            "results/graphs/keyword_performance.png",
            caption="Keyword Extraction Performance"
        )

        st.image(
            "results/graphs/individual_rouge_performance.png",
            caption="Individual Passage Performance"
        )

    except Exception as e:

        st.error(f"Unable to load evaluation results: {e}")


# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.caption(
    "AI-Powered Study Assistant | Built using Python, "
    "Streamlit and Google Gemini"
)     