import streamlit as st

# Page configuration
st.set_page_config(
    page_title="CivicPulse AI",
    page_icon="🏙️",
    layout="wide"
)

# Application heading
st.title("🏙️ CivicPulse AI")
st.subheader("Smart City Complaint Management Platform")

st.write(
    "Report civic problems, track complaints "
    "and explore smart city insights."
)

# Dashboard metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Complaints", 0)
col2.metric("Resolved Complaints", 0)
col3.metric("Pending Complaints", 0)

st.divider()

# Complaint submission form
st.header("📢 Report a Civic Problem")

with st.form("complaint_form"):

    name = st.text_input("Your Name")

    category = st.selectbox(
        "Select Problem Category",
        [
            "Road/Pothole",
            "Water Leakage",
            "Garbage",
            "Streetlight",
            "Drainage",
            "Other"
        ]
    )

    location = st.text_input("Location")

    description = st.text_area("Describe Your Problem")

    photo = st.file_uploader(
        "Upload Problem Photo",
        type=["jpg", "jpeg", "png"]
    )

    submit = st.form_submit_button("Submit Complaint")

    if submit:
        if name and location and description:
            st.success("Complaint submitted successfully!")
        else:
            st.warning("Please complete all required fields.")