import streamlit as st
import os
from extract_text import parse_resume

st.set_page_config(page_title="Resume Parser", layout="wide")

st.title("📄 AI Resume Parser")
st.markdown("Upload a resume (PDF or DOCX) and extract information using NLP + Regex.")

uploaded_file = st.file_uploader("Choose a resume file", type=["pdf", "docx"])

if uploaded_file is not None:
    # Get file extension from original filename
    file_extension = os.path.splitext(uploaded_file.name)[1]
    temp_path = f"temp_resume{file_extension}"

    # Save the uploaded file with correct extension
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    # Parse the resume
    parsed_data = parse_resume(temp_path)

    if parsed_data:
        st.success("✅ Resume parsed successfully!")

        # Display Personal Info
        st.subheader("👤 Personal Info")
        st.write(f"**Name:** {parsed_data.get('Name', 'Not Found')}")
        st.write(f"**Email:** {parsed_data.get('Email', 'Not Found')}")
        st.write(f"**Phone:** {parsed_data.get('Phone', 'Not Found')}")

        # Skills
        st.subheader("💼 Skills")
        if parsed_data["Skills"]:
            st.write(", ".join(parsed_data["Skills"]))
        else:
            st.write("Not Found")

        # Education
        st.subheader("🎓 Education")
        if parsed_data["Education"]:
            for edu in parsed_data["Education"]:
                st.write("•", edu)
        else:
            st.write("Not Found")

        # Experience
        st.subheader("🏢 Experience")
        if parsed_data["Experience"]:
            for exp in parsed_data["Experience"]:
                st.write("•", exp)
        else:
            st.write("Not Found")
    else:
        st.error("❌ Failed to parse resume. Please check the file.")
