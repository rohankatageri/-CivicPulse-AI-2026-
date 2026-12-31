# 🏙️ CivicPulse AI – Smart City Complaint Management Platform

### AI-Powered Civic Complaint Management & Tracking System

CivicPulse AI is an intelligent web-based platform designed to simplify urban complaint management. It enables citizens to report civic issues, upload photographs, track complaint status, and helps administrators manage complaints using AI-powered automation.

The platform combines Artificial Intelligence, Machine Learning, Python, SQL and cloud database technology to support smarter and more efficient urban governance.

🌐 **Live Application:** https://civicpulse-ai-smart-city.streamlit.app/

---

## 🚀 Project Objectives

- Provide citizens with an easy way to report civic problems.
- Automatically classify complaints using Machine Learning.
- Predict complaint priority based on descriptions.
- Identify potentially duplicate complaints.
- Enable administrators to manage and resolve complaints.
- Store complaint photographs securely in cloud storage.
- Provide a centralized complaint management dashboard.

---

## ✨ Key Features

### 👤 Citizen Portal
- Submit civic complaints online.
- Select complaint category and location.
- Describe civic problems.
- Upload complaint photographs.
- Track complaint status.

### 🤖 AI & Machine Learning
- **Complaint Classification:** Automatically predicts complaint categories.
- **Priority Prediction:** Classifies complaints into High, Medium and Low priority.
- **Duplicate Detection:** Identifies potentially similar complaints.
- **Department Recommendation:** Helps identify the appropriate department.

### 🔐 Admin Dashboard
- Secure admin login.
- View submitted complaints.
- View uploaded complaint photographs.
- Manage complaint records.
- Update complaint status.
- Monitor complaint statistics.

### 📊 Data Analytics
- Total complaint analysis.
- Pending and resolved complaint monitoring.
- Category-wise complaint analysis.
- Location-based complaint analysis.
- Interactive dashboard visualizations.

### ☁️ Cloud Integration
- Supabase PostgreSQL database.
- Supabase Storage for permanent complaint photo storage.
- Streamlit Community Cloud deployment.
- GitHub source code management.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Frontend | Streamlit |
| Database | PostgreSQL |
| Cloud Database | Supabase |
| Cloud Storage | Supabase Storage |
| Machine Learning | Scikit-learn |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Plotly |
| Model Storage | Joblib |
| Database Connectivity | Psycopg |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

---

## 🧠 AI/ML Implementation

The project includes multiple machine learning components:

1. Complaint Category Classification
2. Complaint Priority Prediction
3. Duplicate Complaint Detection
4. Department Recommendation

The classification model is trained using sample civic complaint descriptions across five categories:

- Road
- Garbage
- Water
- Streetlight
- Drainage

---

## 🏗️ System Architecture

```text
             CITIZEN
                |
                v
       Streamlit Web Application
                |
                v
        Complaint Registration
                |
        +-------+-------+
        |               |
        v               v
   AI/ML Models     Photo Upload
        |               |
        v               v
   Classification   Supabase Storage
   Priority              |
   Duplicate             |
        |                |
        +-------+--------+
                |
                v
        Supabase Database
          (PostgreSQL)
                |
                v
          ADMIN DASHBOARD
                |
                v
       Complaint Management
                |
                v
        Status Update
                |
                v
        Citizen Tracking
```

---

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rohankatageri/-CivicPulse-AI-2026-.git
```

### 2. Navigate to Project Folder

```bash
cd -CivicPulse-AI-2026-
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project directory and configure your Supabase credentials.

```env
SUPABASE_URL=your_supabase_project_url
SUPABASE_DB_URL=your_supabase_database_connection
SUPABASE_SERVICE_KEY=your_supabase_service_key
```

Never upload `.env` files or private credentials to GitHub.

### 7. Run the Application

```bash
streamlit run app.py
```

---

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud and connected to GitHub for source code management.

**Live Demo:** https://civicpulse-ai-smart-city.streamlit.app/

---

## 📂 Project Structure

```text
CivicPulse-AI/
│
├── app.py
├── database.py
├── complaint_classifier.py
├── priority_model.py
├── duplicate_detection.py
├── export_data.py
├── data_analysis.py
├── visualization.py
├── requirements.txt
├── .gitignore
├── README.md
│
├── complaint_training_data.csv
│
└── Model Files
    ├── complaint_model.pkl
    └── Priority Model Files
```

---

## 🎯 Business Impact

CivicPulse AI demonstrates how AI and data-driven technologies can support smart city administration.

Potential benefits include:

- Faster complaint categorization.
- Better identification of urgent civic issues.
- Reduced duplicate complaint handling.
- Improved complaint monitoring.
- Centralized citizen complaint records.
- More transparent complaint resolution workflows.

---

## 👨‍💻 Developer

**Rohankumar Vasudev Katageri**

Engineering Graduate | Aspiring Data Analyst | AI/ML Enthusiast

**GitHub:** https://github.com/rohankatageri

---

## 🔮 Future Enhancements

- Interactive map-based complaint visualization.
- SMS and email notifications.
- Image-based civic issue classification.
- Advanced AI chatbot for citizens.
- Real-time complaint analytics.
- Multi-city support.
- Role-based administrator access.

---

⭐ If you find this project interesting, consider giving the repository a star!