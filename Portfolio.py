import streamlit as st
from PIL import Image
st.set_page_config(page_title="Tejashwini Pujari | Portfolio", layout="wide", page_icon="💻")

# ---- CUSTOM CSS ----
st.markdown("""
<style>
body {
    font-family: 'Segoe UI', sans-serif;
    background-color:#fdfdfd;
    color:#333333;
}
h1,h2,h3 {
    color: #1a1a2e;
}

/* HERO SECTION */
.hero {
    background: linear-gradient(135deg, #ffe6f0, #ffb3d9);  /* Soft pink gradient */
    padding:50px;
    text-align:center;
    border-radius:20px;
    box-shadow:0px 8px 20px rgba(0,0,0,0.1);
}
.hero img {border-radius:50%; width:180px; height:180px; border:5px solid white;}

.hero h1 {
    font-size:48px;
    margin-top:15px;
}
.hero p {
    font-size:18px;
    font-weight:bold;
    color:#1a1a2e;
    margin-top:15px;
    max-width:900px;
    margin-left:auto;
    margin-right:auto;
}

/* BUTTONS */
.button {
    padding:12px 22px;
    background-color:#1a1a2e;  /* Navy Blue */
    color:white;
    border:none;
    border-radius:10px;
    text-decoration:none;
    margin:5px;
    font-weight:bold;
    transition:0.3s;
}
.button:hover {
    background-color:#ff69b4;  /* Pink hover */
    color:white;
    transform:translateY(-3px);
}

/* QUICK FACTS */
.fact {
    display:inline-block;
    background-color:#cce7ff;  /* Soft blue */
    padding:12px 20px;
    margin:5px;
    border-radius:12px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
    color:#1a1a2e;
    font-weight:bold;
    transition:0.3s;
}
.fact:hover {
    background-color:#ffb3d9;
    color:white;
}

/* SKILL BOXES */
.skill-box {
    background-color:#e6f7ff;  /* Light soft blue */
    padding:20px;
    border-radius:15px;
    margin-bottom:20px;
    box-shadow:0px 5px 20px rgba(0,0,0,0.1);
}
.skill-box h4 {color:#1a1a2e;}
.skill-box span {
    display:inline-block;
    background-color:#cce7ff;
    padding:8px 14px;
    margin:5px;
    border-radius:8px;
    font-weight:bold;
    color:#1a1a2e;
    transition:0.3s;
}
.skill-box span:hover {
    background-color:#ffb3d9;
    color:white;
}

/* PROJECT & CERTIFICATION CARDS */
.card {
    background-color:#ffffff;
    padding:22px;
    border-radius:15px;
    margin-bottom:25px;
    box-shadow:0px 8px 20px rgba(0,0,0,0.08);
    transition:0.3s;
}
.card:hover {
    transform:translateY(-5px);
}
.card h4 {color:#1a1a2e;}
.card span {
    font-size:13px;
    background-color:#ffe6f0;  /* Pinkish soft accent for tags */
    padding:5px 10px;
    margin:3px;
    border-radius:6px;
    display:inline-block;
    color:#1a1a2e;
}
.card ul {padding-left:20px;}

/* CERTIFICATIONS */
.cert-card {
    background-color:#ffe6f0;  /* Soft pink */
    padding:18px;
    border-radius:15px;
    margin-bottom:20px;
    box-shadow:0px 5px 15px rgba(0,0,0,0.08);
}
.cert-card h4 {
    color:#1a1a2e;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# ---- HERO SECTION ----
# ---- HERO SECTION ----
# ---- HERO SECTION ----




# Your heading and description
# ---- HERO SECTION WITHOUT PHOTO ----
import streamlit as st

# ---- HERO SECTION WITHOUT PHOTO ----
import streamlit as st

# ---- HERO SECTION WITHOUT PHOTO ----
st.markdown("""
<div class="hero" style="text-align:center;">
    <h1>TEJASHWINI PUJARI</h1>
    <p style="font-size:18px; font-weight:bold; color:#0b1d51; 
              background-color:rgba(255,182,193,0.3); padding:10px; border-radius:10px; max-width:900px; margin:auto;">
        Pursuing Data Science with AI. Proficient in Python, SQL, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, TensorFlow, and AI/ML solutions. I build data pipelines, perform analytics, and develop AI-based solutions.
    </p><br>
    <!-- Download Resume -->
    <a href="https://drive.google.com/uc?id=1k06R3bVGzAvACPBd4QuyCfu6N5Qu0l2D" 
       download="Tejashwini_Pujari_Resume.pdf" class="button">📄 Download Resume</a>
    <a href="https://github.com/Tejashwini-pujari" class="button">View Projects on GitHub</a>
    <a href="https://linkedin.com/in/tejashwini-p-1a217322a" class="button">LinkedIn Profile</a>
    <p style="margin-top:15px; font-weight:bold;">📍 Bengaluru, India</p>
</div>
""", unsafe_allow_html=True)



# ---- QUICK FACTS ----
st.subheader("Quick Facts")
facts = ["CGPA: 8.99/10 (BIET Karnataka)", "Graduated: May 2025", "10th Marks: 92%", 
         "PUC Marks: 90.33%", "Finalist: Next Gen Minds 2025", "Winner: Tech Utsav 2K24 Ideathon"]
for f in facts:
    st.markdown(f'<div class="fact">{f}</div>', unsafe_allow_html=True)

# ---- SKILLS ----
st.subheader("Skills")
skills_dict = {
    "Programming": ["Python", "Java", "HTML", "CSS", "JavaScript"],
    "Big Data Tools": ["Hadoop", "Hive", "PySpark"],
    "Data Analysis": ["Pandas", "NumPy", "Matplotlib", "Seaborn"],
    "Machine Learning & AI": ["TensorFlow", "Scikit-learn", "OpenCV", "CNN", "NLP"],
    "Frameworks": ["Django"],
    "Databases": ["MySQL", "SQLite"],
    "Concepts": ["Data Processing", "Machine Learning", "Data Visualization", "API Integration"],
    "Soft Skills": ["Problem-Solving", "Collaboration", "Communication", "Leadership"]
}
for category, skills in skills_dict.items():
    skill_tags = " ".join([f'<span>{s}</span>' for s in skills])
    st.markdown(f'<div class="skill-box"><h4>{category}</h4>{skill_tags}</div>', unsafe_allow_html=True)

# ---- EXPERIENCE & TRAINING ----
st.subheader("Experience & Training")
col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class="card">
    <h4>Python Developer Trainee – Pre-Training Program</h4>
    <p><strong>Revature • Remote • Apr 2025 – Jun 2025</strong></p>
    <ul>
        <li>Completed 150+ hours of training in Python backend development, SQL, and Big Data technologies.</li>
        <li>Hands-on with Hadoop, Hive, and Apache PySpark.</li>
        <li>Built and deployed data ingestion, transformation, and analytics projects.</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="card">
    <h4>Professional Training – Data Science with AI</h4>
    <p><strong>Echobrain • Onsite • Jun 2025 – Present</strong></p>
    <ul>
        <li>Training in Python, SQL, NumPy, Pandas, Matplotlib, Seaborn, Scikit-learn, TensorFlow.</li>
        <li>Applied supervised/unsupervised ML, model evaluation, and AI/ML solution development (image classification, NLP).</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

# ---- PROJECTS ----
# ---- PROJECTS ----
st.subheader("Projects")
projects = [
    {"title": "Python Call Log & User Data Handler (2025)", "desc": "Backend pipeline using Python + SQLite to manage call logs and user data from CSV files; includes automated analytics and report generation.", "tech": ["Python","SQLite","CSV","Analytics","Data Processing"]},
    {"title": "Big Data Analytics Project – Revature (2025)", "desc": "Data processing workflow with Hadoop, Hive, and PySpark to ingest, clean, and analyze large datasets.", "tech": ["Hadoop","Hive","PySpark","Big Data","Data Processing"]},
    {"title": "Blood Detection Using Fingerprint (AI/ML) (2024–2025)", "desc": "CNN model to detect blood group compatibility from fingerprint scans using Python, TensorFlow, OpenCV.", "tech": ["Python","TensorFlow","OpenCV","CNN","Data Processing","Data Analysis"]},
    {"title": "Student Registration Platform (2024)", "desc": "Django-based platform with SQLite backend, admin dashboard, and secure validation.", "tech": ["Django","SQLite","Web App"]},
    {"title": "Financial Performance Dashboard (Power BI) (2025)", "desc": "Power BI dashboard analyzing financial performance including data processing, visualization, and reporting. Python used for preprocessing.", "tech": ["Power BI","Python","Visualization","Dashboard","Data Processing"]}
]

for p in projects:
    tech_tags = " ".join([f'<span>{t}</span>' for t in p["tech"]])
    st.markdown(f'''
    <div class="cert-card">  <!-- using same pink background as certifications -->
        <h4>{p["title"]}</h4>
        <p>{p["desc"]}</p>
        {tech_tags}
    </div>
    ''', unsafe_allow_html=True)

# ---- CERTIFICATIONS ----
# ---- CERTIFICATIONS ----
st.subheader("Certifications & Achievements")
certs = [
    "Python Certification – Infosys Springboard",
    "Python Development & Big Data – Revature",
    "Python for Data Science & AI – Echobrain",
    "Cybersecurity Fundamentals – Google/CISCO",
    "Frontend Development – Udemy",
    "Finalist – Next Gen Minds 2025",
    "Winner – Tech Utsav 2K24 Ideathon"
]

# Display 4 certifications per row
cols = st.columns(4)
for i, c in enumerate(certs):
    col = cols[i % 4]
    col.markdown(f'<div class="cert-card"><h4>{c}</h4></div>', unsafe_allow_html=True)


# ---- CONTACT ----
# ---- CONTACT ----
st.subheader("Contact")
st.write("""
I’m actively seeking impactful roles in Data, Backend, and ML. If my profile matches your requirement, feel free to reach out.  
📧 Email: [pujaritejashwini1@gmail.com](mailto:pujaritejashwini1@gmail.com)  
📱 Phone: +91 8867524218  
📍 Location: Bengaluru, India
""")
