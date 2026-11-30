
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="LLM Hallucination Checker",
    page_icon="🔍",
    layout="wide"
)

# Application title
st.title("🔍 LLM Hallucination Checker")

st.write(
    "Check whether an AI-generated answer "
    "is supported by the provided source document."
)

st.divider()

# Upload source document
st.subheader("1. Upload Source Document")

uploaded_file = st.file_uploader(
    "Upload a PDF document",
    type=["pdf"]
)

# Enter AI-generated answer
st.subheader("2. Enter AI-Generated Answer")

answer = st.text_area(
    "Paste the answer you want to verify:",
    height=200,
    placeholder="Paste your AI-generated answer here..."
)

# Check button
if st.button("Check Answer"):

    if uploaded_file is None:
        st.warning("Please upload a PDF document.")

    elif not answer.strip():
        st.warning("Please enter an AI-generated answer.")

    else:
        st.success("Your inputs are ready for verification!")

        st.info(
            "Next, we will connect the hallucination "
            "detection system."
        )
