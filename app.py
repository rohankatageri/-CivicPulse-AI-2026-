import streamlit as st
st.markdown("""
<style>
#MainMenu {
    visibility: hidden;
}
[data-testid="stToolbar"] {
    visibility: hidden;
}
[data-testid="stDecoration"] {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)
import joblib
import os
import uuid

from dotenv import load_dotenv
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import get_connection
from supabase import create_client

load_dotenv()
def get_config_value(key):
    value = os.getenv(key)
    if value:
        return value

    try:
        return st.secrets.get(key)
    except Exception:
        return None


def get_supabase_storage_client():
    supabase_url = get_config_value("SUPABASE_URL")
    service_key = get_config_value("SUPABASE_SERVICE_KEY")

    if not supabase_url or not service_key:
        raise ValueError("Supabase Storage credentials are missing.")

    return create_client(supabase_url, service_key)

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.header("CivicPulse AI - Smart City Complaint Management")

st.write(
    "CivicPulse AI is an AI-powered smart city platform "
    "for reporting and managing civic complaints in Bengaluru."
)
st.set_page_config(
    page_title="CivicPulse AI | Smart City",
    page_icon="🏙️",
    layout="wide"
)

# ==========================================
# PROFESSIONAL UI DESIGN
# ==========================================

st.html("""
<style>

.stApp {
    background: #F5F7FB;
    color: #142B4A;
}

.block-container {
    max-width: 1250px !important;
    padding-top: 5rem !important;
    padding-bottom: 3rem !important;
    overflow: visible !important;
}

h1, h2, h3 {
    color: #142B4A !important;
    font-weight: 750 !important;
}

p, label {
    color: #334155;
}

[data-testid="stWidgetLabel"] p {
    color: #334155 !important;
    font-weight: 600 !important;
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #142B4A !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 9px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #94A3B8 !important;
}

/* SELECT BOX */

.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    border-radius: 9px !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #142B4A !important;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px dashed #94A3B8;
    border-radius: 12px;
    padding: 12px;
}

[data-testid="stFileUploader"] * {
    color: #334155 !important;
}

/* BUTTONS */

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(90deg, #2563EB, #0D9488);
    color: white !important;
    border: none;
    border-radius: 9px;
    padding: 0.65rem 1.3rem;
    font-weight: 650;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #1D4ED8;
    color: white !important;
    border: none;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #142B4A !important;
}

/* FORMS */

[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 24px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
}

/* HERO SECTION */

.hero-section {
    background: linear-gradient(120deg, #142B4A, #2563EB);
    padding: 55px 45px;
    border-radius: 20px;
    margin: 25px 0 35px 0;
    color: white;
}

.hero-section h1 {
    color: white !important;
    font-size: 43px !important;
    margin-top: 15px;
}

.hero-section p {
    color: #E2E8F0 !important;
    font-size: 17px;
    line-height: 1.7;
}

/* PORTAL CARDS */

.portal-card {
    background: #FFFFFF;
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #E2E8F0;
    min-height: 245px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.04);
    text-align: center;
}

.portal-icon {
    font-size: 45px;
}

.portal-card h2 {
    color: #142B4A !important;
    font-size: 25px !important;
}

.portal-card p {
    color: #64748B !important;
    font-size: 15px;
    line-height: 1.6;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 25px;
    color: #64748B;
    font-size: 13px;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #142B4A;
}

section[data-testid="stSidebar"] * {
    color: white;
}

/* DIVIDER */

hr {
    border-color: #DCE3ED;
}

</style>
""")

# ==========================================
# PHOTO STORAGE
# ==========================================

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# ==========================================
# SESSION STATE
# ==========================================

if "page" not in st.session_state:
    st.session_state.page = "home"

if "admin_authenticated" not in st.session_state:
    st.session_state.admin_authenticated = False

# ==========================================
# LOAD AI MODELS
# ==========================================

@st.cache_resource
def load_category_model():
    return joblib.load("complaint_model.pkl")


@st.cache_resource
def load_priority_model():
    return joblib.load("priority_model.pkl")


try:
    ai_model = load_category_model()
    priority_model = load_priority_model()

except Exception as e:
    ai_model = None
    priority_model = None
    st.error(f"AI Model loading error: {e}")

# ==========================================
# DEPARTMENT RECOMMENDATION
# ==========================================

def recommend_department(category):

    departments = {
        "Road": "Road Maintenance Department",
        "Garbage": "Solid Waste Management Department",
        "Water": "Water Supply Department",
        "Streetlight": "Electrical Department",
        "Drainage": "Drainage Department"
    }

    return departments.get(
        category,
        "General Municipal Department"
    )

# ==========================================
# DUPLICATE DETECTION
# ==========================================

def detect_duplicate(description, existing_complaints):

    existing_descriptions = [
        str(row[3])
        for row in existing_complaints
        if row[3]
    ]

    if not existing_descriptions:
        return None

    all_descriptions = existing_descriptions + [description]

    vectorizer = TfidfVectorizer()

    vectors = vectorizer.fit_transform(all_descriptions)

    similarities = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    ).flatten()

    if len(similarities) == 0:
        return None

    best_index = similarities.argmax()
    best_similarity = similarities[best_index]

    if best_similarity >= 0.30:

        return {
            "complaint_id": existing_complaints[best_index][0],
            "similarity": best_similarity
        }

    return None

# ==========================================
# NAVIGATION
# ==========================================

def go_home():

    st.session_state.page = "home"
    st.rerun()

# ==========================================
# DATABASE DASHBOARD
# ==========================================

def show_dashboard():

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM public.complaints"
        )

        total = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM public.complaints
            WHERE status = 'Pending'
        """)

        pending = cursor.fetchone()[0]

        cursor.execute("""
            SELECT COUNT(*)
            FROM public.complaints
            WHERE status = 'Resolved'
        """)

        resolved = cursor.fetchone()[0]

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Complaints", total)
        col2.metric("Pending Complaints", pending)
        col3.metric("Resolved Complaints", resolved)

    except Exception as e:

        st.error(f"Dashboard error: {e}")

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

# ==========================================
# HOME PAGE
# ==========================================

if st.session_state.page == "home":

    # HEADER

    st.html("""
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        padding:15px 5px 20px 5px;
        flex-wrap:wrap;
        gap:15px;
    ">

        <div style="
            font-size:29px;
            line-height:1.2;
            font-weight:800;
            color:#142B4A;
        ">
            🏙️ CivicPulse
            <span style="color:#2563EB;">AI</span>
        </div>

        <div style="
            background:#E0F2FE;
            color:#0369A1;
            padding:9px 16px;
            border-radius:22px;
            font-size:12px;
            font-weight:700;
            letter-spacing:1px;
        ">
            SMART CITY PLATFORM
        </div>

    </div>
    """)

    # HERO SECTION

    st.html("""
    <div class="hero-section">

        <div style="
            color:#BFDBFE;
            font-size:14px;
            font-weight:800;
            letter-spacing:2px;
        ">
            SMARTER CITIES. BETTER TOMORROW.
        </div>

        <h1>
            Building a Smarter Bengaluru
        </h1>

        <p>
            Technology-driven civic complaint management.
            Report problems, track progress and help make
            our city cleaner, safer and smarter.
        </p>

        <div style="
            margin-top:25px;
            color:#BFDBFE;
            font-size:14px;
            font-weight:600;
        ">
            AI-Powered &nbsp; | &nbsp;
            Citizen-Centric &nbsp; | &nbsp;
            Data-Driven
        </div>

    </div>
    """)

    # PORTAL HEADING

    st.html("""
    <div style="text-align:center; margin-bottom:25px;">

        <h2 style="color:#142B4A;">
            Choose Your Portal
        </h2>

        <p style="color:#64748B;">
            Select how you want to access CivicPulse AI.
        </p>

    </div>
    """)

    col1, col2 = st.columns(2, gap="large")

    # CITIZEN PORTAL

    with col1:

        st.html("""
        <div class="portal-card">

            <div class="portal-icon">👤</div>

            <h2>Citizen Portal</h2>

            <p>
                Report potholes, garbage issues,
                water leakage, drainage problems
                and other civic concerns.
            </p>

            <p style="color:#0D9488 !important;">
                <b>✓ No login required</b>
            </p>

        </div>
        """)

        if st.button(
            "Enter Citizen Portal →",
            use_container_width=True,
            key="user_portal_button"
        ):

            st.session_state.page = "user"
            st.rerun()

    # ADMIN PORTAL

    with col2:

        st.html("""
        <div class="portal-card">

            <div class="portal-icon">🔐</div>

            <h2>Admin Portal</h2>

            <p>
                Monitor complaints, manage
                complaint statuses and
                access the administration dashboard.
            </p>

            <p style="color:#0D9488 !important;">
                <b>✓ Secure admin login</b>
            </p>

        </div>
        """)

        if st.button(
            "Enter Admin Portal →",
            use_container_width=True,
            key="admin_portal_button"
        ):

            st.session_state.page = "admin"
            st.rerun()

    # BOTTOM BANNER

    st.html("""
    <div style="
        background:#EAF2FF;
        padding:22px;
        border-radius:14px;
        text-align:center;
        margin-top:35px;
    ">

        <h3 style="color:#1D4ED8 !important;">
            🌱 Together Towards a Smarter City
        </h3>

        <p style="color:#475569;">
            Every complaint matters.
            Every improvement makes a difference.
        </p>

    </div>

    <div class="footer">
        © 2026 CivicPulse AI |
        Independent Smart City Project |
        Built with Python, AI and Streamlit
    </div>
    """)

# ==========================================
# CITIZEN PORTAL
# ==========================================

elif st.session_state.page == "user":

    st.title("👤 Citizen Portal")

    if st.button("🏠 Back to Home"):
        go_home()

    st.subheader(
        "Report civic problems and track your complaints."
    )

    st.divider()

    # DASHBOARD

    st.header("📊 Civic Complaints Dashboard")

    show_dashboard()

    st.divider()

    # COMPLAINT FORM

    st.header("📢 Report a Civic Problem")

    with st.form("complaint_form"):

        name = st.text_input("Your Name")

        location = st.text_input("Location")

        description = st.text_area(
            "Describe Your Problem",
            height=130
        )

        uploaded_photo = st.file_uploader(
            "Upload Complaint Photo",
            type=["jpg", "jpeg", "png"]
        )

        submit = st.form_submit_button(
            "Submit Complaint",
            use_container_width=True
        )

    # PROCESS SUBMISSION

    if submit:

        if not name or not location or not description:

            st.warning(
                "Please complete all required fields."
            )

        elif ai_model is None or priority_model is None:

            st.error("AI models are unavailable.")

        else:

            connection = None
            cursor = None
            saved_photo_path = None

            try:

                predicted_category = ai_model.predict(
                    [description]
                )[0]

                predicted_priority = priority_model.predict(
                    [description]
                )[0]

                recommended_department = recommend_department(
                    predicted_category
                )

                connection = get_connection()
                cursor = connection.cursor()

                cursor.execute("""
                    SELECT
                        complaint_id,
                        category,
                        location,
                        description
                    FROM public.complaints
                """)

                existing_complaints = cursor.fetchall()

                duplicate = detect_duplicate(
                    description,
                    existing_complaints
                )

                # AI RESULTS

                st.subheader("🤖 CivicPulse AI Analysis")

                col1, col2 = st.columns(2)

                col1.success(
                    f"Category: {predicted_category}"
                )

                col2.info(
                    f"Priority: {predicted_priority}"
                )

                st.info(
                    f"Recommended Department: "
                    f"{recommended_department}"
                )

                if duplicate:

                    st.warning(
                        f"Possible duplicate complaint detected! "
                        f"Existing Complaint ID: "
                        f"{duplicate['complaint_id']} "
                        f"(Similarity: "
                        f"{duplicate['similarity']:.2f}). "
                        f"Please review it before submitting."
                    )

                else:

                    st.success(
                        "No likely duplicate complaint detected."
                    )

                # INSERT INTO SUPABASE POSTGRESQL

                cursor.execute("""
                    INSERT INTO public.complaints
                    (
                        citizen_name,
                        category,
                        location,
                        description
                    )
                    VALUES (%s, %s, %s, %s)
                    RETURNING complaint_id
                """, (
                    name,
                    predicted_category,
                    location,
                    description
                ))

                complaint_id = cursor.fetchone()[0]

                # SAVE PHOTO TO SUPABASE STORAGE
                if uploaded_photo is not None:
                     extension = os.path.splitext(uploaded_photo.name)[1].lower()

                     filename = (
                        f"complaint_{complaint_id}_"
                        f"{uuid.uuid4().hex[:8]}{extension}"
                    )

                photo_bytes = uploaded_photo.getvalue()

                supabase = get_supabase_storage_client()

                supabase.storage.from_("complaint-photos").upload(
                    path=filename,
                    file=photo_bytes,
                    file_options={
                        "content-type": uploaded_photo.type,
                        "upsert": "false"
                     }
            )

                saved_photo_path = filename

                cursor.execute(
                    """
                    UPDATE public.complaints
                    SET photo_path = %s
                    WHERE complaint_id = %s
                    """,
                    (saved_photo_path, complaint_id)
            )


                connection.commit()

                st.success(
                    f"Complaint submitted successfully! "
                    f"Your Complaint ID is: {complaint_id}"
                )

                if saved_photo_path:

                    st.success(
                        "Complaint photo uploaded to supabase successfully!"
                    )

                    st.image(
                        uploaded_photo,
                        width=300
                    )

            except Exception as e:

                if connection:
                    connection.rollback()

                if saved_photo_path and os.path.exists(saved_photo_path):
                    os.remove(saved_photo_path)

                st.error(
                    f"Error submitting complaint: {e}"
                )

            finally:

                if cursor:
                    cursor.close()

                if connection:
                    connection.close()

    st.divider()

    # RECENT COMPLAINTS

    st.header("📋 Recent Complaints")

    connection = None
    cursor = None

    try:

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                complaint_id,
                category,
                location,
                status,
                created_at
            FROM public.complaints
            ORDER BY complaint_id DESC
        """)

        records = cursor.fetchall()

        if records:

            for record in records:

                with st.container(border=True):

                    st.subheader(
                        f"Complaint ID: {record[0]}"
                    )

                    col1, col2 = st.columns(2)

                    col1.write(
                        f"**Category:** {record[1]}"
                    )

                    col1.write(
                        f"**Location:** {record[2]}"
                    )

                    col2.write(
                        f"**Status:** {record[3]}"
                    )

                    col2.write(
                        f"**Created At:** {record[4]}"
                    )

        else:

            st.info("No complaints available.")

    except Exception as e:

        st.error(
            f"Unable to load complaints: {e}"
        )

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

# ==========================================
# ADMIN PORTAL
# ==========================================

elif st.session_state.page == "admin":

    st.title("🔐 CivicPulse AI – Admin Portal")

    if st.button("🏠 Back to Home"):

        st.session_state.admin_authenticated = False
        go_home()

    st.divider()

    # ADMIN LOGIN

    if not st.session_state.admin_authenticated:

        st.header("Admin Login")

        st.write(
            "Access the administration dashboard securely."
        )

        with st.form("admin_login_form"):

            username = st.text_input(
                "Admin Username"
            )

            password = st.text_input(
                "Admin Password",
                type="password"
            )

            login_button = st.form_submit_button(
                "Login",
                use_container_width=True
            )

        if login_button:

            correct_username = os.getenv("ADMIN_USERNAME")
            correct_password = os.getenv("ADMIN_PASSWORD")

            if not correct_username or not correct_password:

                st.error(
                    "Admin credentials are not configured in .env."
                )

            elif (
                username == correct_username
                and password == correct_password
            ):

                st.session_state.admin_authenticated = True

                st.success("Login successful!")

                st.rerun()

            else:

                st.error(
                    "Invalid username or password."
                )

    # ADMIN DASHBOARD

    else:

        st.header("🛠️ Admin Dashboard")

        if st.button("Logout"):

            st.session_state.admin_authenticated = False
            st.session_state.page = "home"
            st.rerun()

        st.divider()

        # ADMIN METRICS

        st.header("📊 Complaint Overview")

        show_dashboard()

        st.divider()

        # COMPLAINT MANAGEMENT

        st.header("📋 Manage Complaints")

        connection = None
        cursor = None

        try:

            connection = get_connection()
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    complaint_id,
                    category,
                    location,
                    status,
                    photo_path
                FROM public.complaints
                ORDER BY complaint_id DESC
            """)

            complaints = cursor.fetchall()

            cursor.close()
            cursor = None

            connection.close()
            connection = None

            if complaints:

                status_filter = st.selectbox(
                    "Filter Complaints by Status",
                    [
                        "All",
                        "Pending",
                        "In Progress",
                        "Resolved"
                    ]
                )

                if status_filter != "All":

                    complaints = [
                        row for row in complaints
                        if row[3] == status_filter
                    ]

                if complaints:
                

                    st.subheader("📸 Complaint Photos")

                    supabase = get_supabase_storage_client()

                    for row in complaints:

                        complaint_id = row[0]
                        photo_path = row[4]

                        if photo_path:

                            st.write(
                                f"Complaint ID: {complaint_id}"
                            )

                            try:
                                response = supabase.storage.from_(
                                    "complaint-photos"
                                ).create_signed_url(
                                    photo_path,
                                    3600
                                )

                                photo_url = (
                                    response.get("signedURL")
                                    or response.get("signedUrl")
                                )

                                if photo_url:
                                    st.image(
                                        photo_url,
                                        width=300
                                    )
                                else:
                                    st.warning(
                                        "Could not generate photo URL."
                                    )

                            except Exception as e:
                                st.warning(
                                    f"Could not load photo: {e}"
                                )

                    complaint_options = {
                        f"ID: {row[0]} | {row[1]} | "
                        f"{row[2]} | {row[3]}": row[0]
                        for row in complaints
                    }

                    with st.form("admin_form"):

                        selected_complaint = st.selectbox(
                            "Select Complaint",
                            list(complaint_options.keys())
                        )

                        new_status = st.selectbox(
                            "Update Complaint Status",
                            [
                                "Pending",
                                "In Progress",
                                "Resolved"
                            ]
                        )

                        update_button = st.form_submit_button(
                            "Update Status",
                            use_container_width=True
                        )

                    if update_button:

                        complaint_id = complaint_options[
                            selected_complaint
                        ]

                        connection = None
                        cursor = None

                        try:

                            connection = get_connection()
                            cursor = connection.cursor()

                            # UPDATE POSTGRESQL COMPLAINT STATUS

                            cursor.execute("""
                                UPDATE public.complaints
                                SET status = %s
                                WHERE complaint_id = %s
                            """, (
                                new_status,
                                complaint_id
                            ))

                            connection.commit()

                            st.success(
                                f"Complaint {complaint_id} "
                                f"updated to {new_status}!"
                            )

                            st.rerun()

                        except Exception as e:

                            if connection:
                                connection.rollback()

                            st.error(
                                f"Admin update error: {e}"
                            )

                        finally:

                            if cursor:
                                try:
                                    cursor.close()
                                except Exception:
                                    pass

                            if connection:
                                try:
                                    connection.close()
                                except Exception:
                                    pass

                else:

                    st.info(
                        "No complaints match the selected status."
                    )

            else:

                st.info(
                    "No complaints available."
                )

        except Exception as e:

            st.error(
                f"Admin Dashboard Error: {e}"
            )

        finally:

            if cursor:
                try:
                    cursor.close()
                except Exception:
                    pass

            if connection:
                try:
                    connection.close()
                except Exception:
                    pass
