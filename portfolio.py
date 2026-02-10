import streamlit as st
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Asad Ali - Data Science Portfolio",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for distinctive design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #e0e0e0;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    }
    
    /* Typography */
    h1, h2, h3 {
        font-family: 'Space Mono', monospace;
        color: #00d9ff;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    p, li, .stMarkdown {
        font-family: 'Inter', sans-serif;
        color: #c9d1d9;
        line-height: 1.8;
    }
    
    /* Header Section */
    .hero-section {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.1) 0%, rgba(138, 43, 226, 0.1) 100%);
        padding: 3rem 2rem;
        border-radius: 20px;
        border: 2px solid rgba(0, 217, 255, 0.3);
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(0, 217, 255, 0.2);
        backdrop-filter: blur(10px);
    }
    
    .hero-title {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #00d9ff 0%, #8a2be2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
        animation: fadeInDown 0.8s ease-out;
    }
    
    .hero-subtitle {
        font-size: 1.5rem;
        color: #00d9ff;
        font-weight: 300;
        margin-bottom: 1rem;
        animation: fadeInUp 0.8s ease-out;
    }
    
    .contact-info {
        display: flex;
        gap: 2rem;
        flex-wrap: wrap;
        margin-top: 1.5rem;
        animation: fadeIn 1s ease-out;
    }
    
    .contact-item {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.5rem 1rem;
        background: rgba(0, 217, 255, 0.1);
        border-radius: 10px;
        border: 1px solid rgba(0, 217, 255, 0.3);
        transition: all 0.3s ease;
    }
    
    .contact-item:hover {
        background: rgba(0, 217, 255, 0.2);
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0, 217, 255, 0.3);
    }
    
    /* Section Cards */
    .section-card {
        background: linear-gradient(135deg, rgba(48, 43, 99, 0.5) 0%, rgba(36, 36, 62, 0.5) 100%);
        padding: 2rem;
        border-radius: 15px;
        border: 1px solid rgba(0, 217, 255, 0.2);
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .section-card:hover {
        border-color: rgba(0, 217, 255, 0.5);
        box-shadow: 0 12px 48px rgba(0, 217, 255, 0.2);
        transform: translateY(-5px);
    }
    
    /* Skill Tags */
    .skill-tag {
        display: inline-block;
        padding: 0.5rem 1rem;
        margin: 0.3rem;
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.2) 0%, rgba(138, 43, 226, 0.2) 100%);
        border: 1px solid rgba(0, 217, 255, 0.4);
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 500;
        color: #00d9ff;
        transition: all 0.3s ease;
    }
    
    .skill-tag:hover {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.3) 0%, rgba(138, 43, 226, 0.3) 100%);
        transform: scale(1.05);
        box-shadow: 0 5px 15px rgba(0, 217, 255, 0.3);
    }
    
    /* Project Cards */
    .project-card {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.05) 0%, rgba(138, 43, 226, 0.05) 100%);
        padding: 1.5rem;
        border-radius: 12px;
        border-left: 4px solid #00d9ff;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }
    
    .project-card:hover {
        border-left-width: 8px;
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.1) 0%, rgba(138, 43, 226, 0.1) 100%);
        transform: translateX(10px);
    }
    
    .project-title {
        color: #00d9ff;
        font-weight: 600;
        font-size: 1.2rem;
        margin-bottom: 0.5rem;
    }
    
    /* Timeline */
    .timeline-item {
        position: relative;
        padding-left: 2rem;
        margin-bottom: 2rem;
        border-left: 2px solid rgba(0, 217, 255, 0.3);
    }
    
    .timeline-item::before {
        content: '';
        position: absolute;
        left: -6px;
        top: 0;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: #00d9ff;
        box-shadow: 0 0 15px rgba(0, 217, 255, 0.8);
    }
    
    /* Sidebar */
    .css-1d391kg {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }
    
    /* Stats Card */
    .stat-card {
        background: linear-gradient(135deg, rgba(0, 217, 255, 0.1) 0%, rgba(138, 43, 226, 0.1) 100%);
        padding: 1.5rem;
        border-radius: 15px;
        border: 2px solid rgba(0, 217, 255, 0.3);
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stat-card:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(0, 217, 255, 0.3);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #00d9ff;
        font-family: 'Space Mono', monospace;
    }
    
    .stat-label {
        color: #8a2be2;
        font-weight: 500;
        margin-top: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("## 🧭 Navigation")
    page = st.radio(
        "Go to:",
        ["🏠 Home", "👨‍💼 About", "💼 Experience", "🚀 Projects", "🎓 Education", "📧 Contact"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.markdown("### 📊 Quick Stats")
    
    st.metric(label="Projects", value="15+")
    st.metric(label="Technologies", value="10+")
    
    st.markdown("---")
    st.markdown("### 🔗 Connect")
    st.markdown("[📧 Email](mailto:assad69ali@gmail.com)")
    st.markdown("[💼 LinkedIn](https://linkedin.com/in/asadali)")

# Main Content
if "🏠 Home" in page:
    # Hero Section
    st.markdown("""
    <div class="hero-section">
        <div class="hero-title">ASAD ALI</div>
        <div class="hero-subtitle">Data Science Student | Analytics Enthusiast</div>
        <p style="font-size: 1.1rem; color: #c9d1d9; margin-top: 1rem;">
            Turning raw data into actionable insights through advanced analytics, 
            machine learning, and data visualization.
        </p>
        <div class="contact-info">
            <div class="contact-item">
                <span>📍</span>
                <span>Lahore, Pakistan</span>
            </div>
            <div class="contact-item">
                <span>📧</span>
                <span>assad69ali@gmail.com</span>
            </div>
            <div class="contact-item">
                <span>📱</span>
                <span>03090589566</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Quick Overview
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>🎓 Education</h3>
            <p><strong>BS Data Science</strong></p>
            <p>University of Central Punjab</p>
            <p>Expected 2026</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>💼 Experience</h3>
            <p><strong>Strategy & Analytics Intern</strong></p>
            <p>Bank Alfalah</p>
            <p>1.5 Months</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="section-card">
            <h3>🔬 Research</h3>
            <p><strong>DSSS on Spark</strong></p>
            <p>Distributed Algorithms</p>
            <p>PySpark & Big Data</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Core Competencies
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("## 🎯 Core Competencies")
    
    competencies = {
        "Data Analysis": ["Python", "SQL", "Excel", "Statistical Modeling"],
        "Visualization": ["Power BI", "Tableau", "Matplotlib", "Seaborn"],
        "Big Data": ["PySpark", "Apache Spark", "Apache Kafka", "ETL Pipelines"],
        "Machine Learning": ["NLP", "RAG", "Scikit-learn", "Data Mining"]
    }
    
    for comp, skills in competencies.items():
        st.markdown(f"### {comp}")
        skills_html = " ".join([f'<span class="skill-tag">{skill}</span>' for skill in skills])
        st.markdown(skills_html, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)

elif "👨‍💼 About" in page:
    st.markdown("# 👨‍💼 About Me")
    
    st.markdown("""
    <div class="section-card">
        <h2>Professional Summary</h2>
        <p style="font-size: 1.1rem; line-height: 1.8;">
            I'm a <strong>Data Science student</strong> in my 7th semester at the University of Central Punjab, 
            passionate about transforming complex datasets into meaningful insights. With hands-on experience 
            in data analysis, statistical modeling, and data visualization, I specialize in building 
            data-driven solutions that support strategic decision-making.
        </p>
        <p style="font-size: 1.1rem; line-height: 1.8;">
            My expertise spans across <strong>Python programming</strong>, <strong>SQL databases</strong>, 
            and powerful <strong>BI tools</strong> like Power BI and Tableau. I've worked extensively with 
            <strong>Big Data technologies</strong> including PySpark and Apache Spark, and have experience 
            in building ETL pipelines and real-time data streaming systems.
        </p>
        <p style="font-size: 1.1rem; line-height: 1.8;">
            Through my internship at Bank Alfalah, I gained practical experience in <strong>customer analytics</strong>, 
            <strong>behavioral analysis</strong>, and <strong>strategic data assessment</strong>, contributing 
            to real-world business challenges including flood impact analysis and account recovery strategies.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("## 🛠️ Technical Skills")
    
    skills_data = {
        "Programming & Databases": ["Python", "C++", "SQL", "MySQL"],
        "Big Data & Distributed Computing": ["PySpark", "Apache Spark", "Apache Drill", "Data Processing & ETL"],
        "Libraries & Frameworks": ["Pandas", "NumPy", "Matplotlib", "Seaborn", "Scikit-learn", "Streamlit", "BeautifulSoup", "Scrapy"],
        "Data Visualization & BI Tools": ["Power BI", "Tableau", "Microsoft Excel"],
        "ETL & Data Integration": ["KNIME", "Pentaho"],
        "Specialized Knowledge": ["Natural Language Processing (NLP)", "Retrieval-Augmented Generation (RAG)", "Data Pipelines", "Statistical Modeling"]
    }
    
    for category, skills in skills_data.items():
        st.markdown(f"### {category}")
        skills_html = " ".join([f'<span class="skill-tag">{skill}</span>' for skill in skills])
        st.markdown(skills_html, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("## 🌐 Languages")
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>English</h3>
            <p style="font-size: 1.2rem;">Fluent</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>Urdu</h3>
            <p style="font-size: 1.2rem;">Native</p>
        </div>
        """, unsafe_allow_html=True)

elif "💼 Experience" in page:
    st.markdown("# 💼 Professional Experience")
    
    st.markdown("## Strategy & Analytics Intern")
    st.markdown("**Bank Alfalah, Lahore** | *Duration: 1.5 Months*")
    st.markdown("---")
    
    st.markdown("### 🔹 Customer Data Analysis")
    st.write("Worked with the Strategy & Analytics team on comprehensive customer data analysis to support strategic decision-making processes.")
    
    st.markdown("### 🔹 Customer Segmentation & Behavior Analysis")
    st.write("Performed detailed customer segmentation and behavior analysis using Excel and internal banking data, identifying key patterns and trends.")
    
    st.markdown("### 🔹 Flood 2025 Impact Analysis")
    st.write("Contributed to critical analysis related to Flood 2025, studying its impact on customers and banking operations. Analyzed the bank's response strategies including relief measures, payment rescheduling, and customer support initiatives.")
    
    st.markdown("### 🔹 Recovery Department Support")
    st.write("Assisted the Recovery Department by analyzing overdue accounts and supporting recovery-related data tasks, helping optimize collection strategies.")
    
    st.markdown("### Key Achievements")
    st.markdown("""
    - Contributed to data-driven decision making for strategic initiatives
    - Gained hands-on experience with real-world banking datasets
    - Developed expertise in customer analytics and segmentation
    - Supported critical business operations during crisis situations
    """)
    
    st.markdown("---")
    st.markdown("## 🔬 Research Experience")
    st.markdown("### Distributed Single Scan on Spark (DSSS)")
    st.markdown("")
    
    st.markdown("### 🔹 Algorithm Implementation")
    st.write("Reproduced the DSSS algorithm using PySpark, implementing distributed computing techniques for efficient data processing.")
    
    st.markdown("### 🔹 Experimentation & Validation")
    st.write("Performed comprehensive experimentation and validated results on real-world datasets including HIGGS and OTTO datasets.")
    
    st.markdown("### 🔹 Performance Analysis")
    st.write("Conducted detailed performance analysis comparing distributed vs. traditional approaches, documenting efficiency gains and scalability.")

elif "🚀 Projects" in page:
    st.markdown("# 🚀 Projects Portfolio")
    
    # AI & Machine Learning Projects
    st.markdown("## 🤖 AI & Machine Learning")
    
    st.markdown("""
    <div class="project-card">
        <div class="project-title">AI Assistant using NLP & RAG</div>
        <p>Developed a conversational AI system using Natural Language Processing (NLP) and Retrieval-Augmented Generation (RAG) 
        to provide accurate, context-aware answers from external knowledge sources.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">Python</span>
            <span class="skill-tag">NLP</span>
            <span class="skill-tag">RAG</span>
            <span class="skill-tag">AI</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Big Data Projects
    st.markdown("## 📊 Big Data & Data Engineering")
    
    st.markdown("""
    <div class="project-card">
        <div class="project-title">Bridge Monitoring System – Big Data (PySpark)</div>
        <p>Implemented a comprehensive Big Data pipeline for bridge monitoring using PySpark and Medallion Architecture 
        (Bronze, Silver, Gold). Processed raw sensor data, performed cleaning and transformations, and generated 
        analytics-ready datasets for structural health analysis.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">PySpark</span>
            <span class="skill-tag">Big Data</span>
            <span class="skill-tag">ETL</span>
            <span class="skill-tag">Medallion Architecture</span>
        </div>
    </div>
    
    <div class="project-card">
        <div class="project-title">Apache Kafka Data Streaming Project</div>
        <p>Built a Kafka Producer–Consumer system where the producer streams real-time data and the consumer processes 
        and analyzes it. Implemented data filtering, aggregation, and transformation operations to demonstrate 
        real-time data pipelines.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">Apache Kafka</span>
            <span class="skill-tag">Real-time Processing</span>
            <span class="skill-tag">Data Streaming</span>
        </div>
    </div>
    
    <div class="project-card">
        <div class="project-title">KNIME & Pentaho ETL Pipeline</div>
        <p>Designed an ETL pipeline using KNIME and Pentaho to integrate, clean, and transform educational datasets 
        for analysis. Demonstrated proficiency in data integration tools and workflow automation.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">KNIME</span>
            <span class="skill-tag">Pentaho</span>
            <span class="skill-tag">ETL</span>
            <span class="skill-tag">Data Integration</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Data Visualization Projects
    st.markdown("## 📈 Data Visualization & Analytics")
    
    st.markdown("""
    <div class="project-card">
        <div class="project-title">Interactive Dashboards (Power BI, Tableau & Excel)</div>
        <p>Designed interactive dashboards using Power BI, Tableau, and Excel to visualize KPIs and trends. 
        Used DAX, calculated fields, filters, slicers, pivot tables, and charts to convert raw data into 
        actionable insights.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">Power BI</span>
            <span class="skill-tag">Tableau</span>
            <span class="skill-tag">Excel</span>
            <span class="skill-tag">DAX</span>
        </div>
    </div>
    
    <div class="project-card">
        <div class="project-title">Exploratory Data Analysis (EDA) – Python</div>
        <p>Performed comprehensive data cleaning, statistical analysis, and visualization using Pandas, NumPy, 
        Matplotlib, and Seaborn to extract meaningful insights from various datasets.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">Python</span>
            <span class="skill-tag">Pandas</span>
            <span class="skill-tag">NumPy</span>
            <span class="skill-tag">Matplotlib</span>
            <span class="skill-tag">Seaborn</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Web Development & Automation
    st.markdown("## 🌐 Web Development & Automation")
    
    st.markdown("""
    <div class="project-card">
        <div class="project-title">Interactive CV Web App (Streamlit)</div>
        <p>Built a web-based interactive CV using Python and Streamlit, showcasing education, skills, and projects 
        in a dynamic format with modern UI/UX design.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">Streamlit</span>
            <span class="skill-tag">Python</span>
            <span class="skill-tag">Web Development</span>
        </div>
    </div>
    
    <div class="project-card">
        <div class="project-title">UCP Faculty Scraping Tool</div>
        <p>Scraped faculty data from the UCP website using BeautifulSoup and Scrapy, extracting names, emails, 
        designations, and research interests into structured CSV files for analysis.</p>
        <div style="margin-top: 1rem;">
            <span class="skill-tag">Python</span>
            <span class="skill-tag">BeautifulSoup</span>
            <span class="skill-tag">Scrapy</span>
            <span class="skill-tag">Web Scraping</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

elif "🎓 Education" in page:
    st.markdown("# 🎓 Education")
    
    st.markdown("## BS in Data Science")
    st.markdown("**University of Central Punjab, Lahore** | *2022 – 2026*")
    st.markdown("*Expected Graduation: 2026 | Current Status: 7th Semester*")
    st.markdown("---")
    
    st.markdown("### Key Coursework")
    st.markdown("""
    - Statistical Analysis & Probability Theory
    - Machine Learning & Data Mining
    - Big Data Technologies & Distributed Computing
    - Database Management Systems
    - Data Visualization & Business Intelligence
    - Natural Language Processing
    - Data Structures & Algorithms
    - Python Programming & Advanced Analytics
    """)
    
    st.markdown("")
    st.markdown("---")
    st.markdown("")
    
    st.markdown("## Intermediate in Computer Science (ICS)")
    st.markdown("**Punjab College, DHA Campus, Lahore** | *2020 – 2022*")
    st.markdown("*Board: BISE Lahore*")
    st.markdown("---")
    
    st.markdown("### Foundation Subjects")
    st.markdown("""
    - Computer Science Fundamentals
    - Mathematics
    - Physics
    - Programming Fundamentals
    """)
    
    st.markdown("")
    st.markdown("---")
    st.markdown("## 🏆 Academic Highlights")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric(label="Current Semester", value="7th")
    
    with col2:
        st.metric(label="Projects Completed", value="15+")
    
    with col3:
        st.metric(label="Research Publication", value="1")

elif "📧 Contact" in page:
    st.markdown("# 📧 Get In Touch")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("## Contact Information")
        st.markdown("")
        
        st.markdown("### 📧 Email")
        st.markdown("[assad69ali@gmail.com](mailto:assad69ali@gmail.com)")
        st.markdown("")
        
        st.markdown("### 📱 Phone")
        st.markdown("[03090589566](tel:+923090589566)")
        st.markdown("")
        
        st.markdown("### 💼 LinkedIn")
        st.markdown("[linkedin.com/in/asadali](https://linkedin.com/in/asadali)")
        st.markdown("")
        
        st.markdown("### 📍 Location")
        st.markdown("Lahore, Pakistan")
    
    with col2:
        st.markdown("## Let's Connect!")
        st.markdown("")
        
        st.write("""
        I'm always interested in discussing new opportunities, collaborations, 
        or just connecting with fellow data enthusiasts!
        """)
        
        st.markdown("### I'm interested in:")
        st.markdown("""
        - Data Science Internships
        - Analytics Projects
        - Research Collaborations
        - Freelance Opportunities
        - Networking & Knowledge Sharing
        """)
        
        st.write("""
        Feel free to reach out via email or connect with me on LinkedIn. 
        I typically respond within 24 hours.
        """)
    
    st.markdown("---")
    st.markdown("## 💡 Quick Message")
    
    st.write("""
    Whether you're looking for a data scientist to join your team, need help with a data analytics project, 
    or just want to discuss the latest trends in data science and machine learning, I'd love to hear from you!
    """)
    
    st.markdown("**Email me at:** [assad69ali@gmail.com](mailto:assad69ali@gmail.com)")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 2rem; color: #8a8a8a;">
    <p style="font-family: 'Space Mono', monospace;">
        Built with ❤️ using Streamlit | © 2024 Asad Ali | All Rights Reserved
    </p>
    <p style="font-size: 0.9rem; margin-top: 0.5rem;">
        Data Science Student | University of Central Punjab
    </p>
</div>
""", unsafe_allow_html=True)
