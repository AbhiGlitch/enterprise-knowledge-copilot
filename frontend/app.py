
import requests
import streamlit as st
import os

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.title("Enterprise Knowledge Copilot")

st.write("Upload documents and ask questions about them.")

st.header("Upload Document")

uploaded_file = st.file_uploader(
    "Choose a PDF or TXT file",
    type=["pdf", "txt"]
)

if uploaded_file is not None:

    if st.button("Upload Document"):

        files = {
            "file": (
                uploaded_file.name,
                uploaded_file.getvalue(),
                uploaded_file.type
            )
        }

        response = requests.post(
            f"{API_URL}/documents/upload",
            files=files
        )

        if response.status_code == 200:
            st.success("Document uploaded successfully!")
        else:
            st.error(response.json()["detail"])


st.header("Ask a Question")

question = st.text_input("Enter your question")

if st.button("Ask"):

    if question:

        response = requests.post(
            f"{API_URL}/questions/ask",
            json={"question": question}
        )

        if response.status_code == 200:

            result = response.json()

            st.subheader("Answer")
            st.write(result["answer"])

            st.subheader("Sources")

            for source in result["sources"]:
                st.write(
                    f"File: {source['source']} | Page: {source['page']}"
                )

        else:
            st.error("Something went wrong.")
    else:
        st.warning("Please enter a question.")
