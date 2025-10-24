import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import os

# Import custom modules
from college_predictor import CollegePredictor
from skill_recommender import SkillRecommender
from question_analyzer import QuestionAnalyzer

# Page configuration
st.set_page_config(
    page_title="ExamAssist - Smart Exam & College Predictor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #2c3e50;
        margin-top: 1rem;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
    }
    .info-box {
        padding: 1rem;
        background-color: #e8f4f8;
        border-left: 5px solid #3498db;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .success-box {
        padding: 1rem;
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        border-radius: 5px;
        margin: 1rem 0;
    }
    .stButton>button {
        background-color: #3498db;
        color: white;
        border-radius: 5px;
        padding: 0.5rem 2rem;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #2980b9;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'predictor' not in st.session_state:
    st.session_state.predictor = CollegePredictor()
if 'skill_recommender' not in st.session_state:
    st.session_state.skill_recommender = SkillRecommender()
if 'question_analyzer' not in st.session_state:
    st.session_state.question_analyzer = QuestionAnalyzer()

# Load data with caching
@st.cache_data
def load_cutoff_data():
    """Load cutoff data with caching"""
    try:
        df = pd.read_csv('data/cutoff_data.csv')
        return df
    except FileNotFoundError:
        st.warning("Cutoff data not found. Using sample data.")
        return st.session_state.predictor.create_sample_data()

# Sidebar Navigation
st.sidebar.markdown("### 🎓 ExamAssist Navigator")
page = st.sidebar.radio(
    "Select Page",
    ["🏠 Home", "📚 Exam Information", "🎯 College Predictor", 
     "📄 Question Paper Analyzer", "💡 Skill Recommender", 
     "📅 Counselling Timeline", "📊 Dashboard & Insights", "💬 FAQ Chatbot"]
)

st.sidebar.markdown("---")
st.sidebar.info("**ExamAssist v1.0**\n\nHelping students make informed decisions about their future.")

# Main content based on page selection
if page == "🏠 Home":
    st.markdown('<div class="main-header">🎓 ExamAssist - Smart Exam & College Predictor</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 🎯 College Prediction")
        st.write("Get personalized college recommendations based on your rank and preferences.")
    
    with col2:
        st.markdown("### 📄 Question Analysis")
        st.write("Analyze previous year papers to identify important topics and trends.")
    
    with col3:
        st.markdown("### 💡 Skill Assessment")
        st.write("Discover which engineering branch suits you best based on your strengths.")
    
    st.markdown("---")
    
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("""
    ### Welcome to ExamAssist! 👋
    
    **What we offer:**
    - 📖 Comprehensive exam information (KCET, NEET, JEE)
    - 🎯 ML-powered college predictions
    - 📊 Previous year question paper analysis
    - 💡 Personalized skill recommendations
    - 📅 Counselling timeline tracking
    - 📈 Visual insights and trends
    
    **Get started** by selecting an option from the sidebar! →
    """)
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "📚 Exam Information":
    st.markdown('<div class="main-header">📚 Exam Information</div>', unsafe_allow_html=True)
    
    exam_tab = st.tabs(["KCET", "NEET", "JEE"])
    
    with exam_tab[0]:
        st.markdown("### 🎓 KCET (Karnataka Common Entrance Test)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📅 Important Dates 2025")
            dates_df = pd.DataFrame({
                "Event": ["Application Start", "Application End", "Exam Date", "Result Declaration", "Counselling Start"],
                "Date": ["Feb 15, 2025", "Mar 20, 2025", "Apr 15-17, 2025", "May 10, 2025", "May 20, 2025"]
            })
            st.dataframe(dates_df, hide_index=True, use_container_width=True)
        
        with col2:
            st.markdown("#### 📖 Exam Pattern")
            st.write("- **Duration**: 80 minutes per subject")
            st.write("- **Subjects**: Physics, Chemistry, Mathematics, Biology")
            st.write("- **Questions**: 60 per subject")
            st.write("- **Marking**: +1 for correct, 0 for wrong")
            st.write("- **Mode**: Computer-based test")
        
        st.markdown("#### 📚 Syllabus Coverage")
        with st.expander("Physics Syllabus"):
            st.write("""
            - Mechanics (Kinematics, Laws of Motion, Work Energy Power)
            - Thermodynamics
            - Electrostatics and Current Electricity
            - Magnetism and Electromagnetic Induction
            - Optics
            - Modern Physics
            """)
        
        with st.expander("Chemistry Syllabus"):
            st.write("""
            - Physical Chemistry (Atomic Structure, Chemical Bonding, Thermodynamics)
            - Organic Chemistry (Hydrocarbons, Functional Groups, Biomolecules)
            - Inorganic Chemistry (Periodic Table, Coordination Compounds, Metallurgy)
            """)
        
        with st.expander("Mathematics Syllabus"):
            st.write("""
            - Algebra (Sets, Relations, Complex Numbers, Matrices)
            - Calculus (Limits, Differentiation, Integration)
            - Coordinate Geometry
            - Vector Algebra and 3D Geometry
            - Statistics and Probability
            """)
    
    with exam_tab[1]:
        st.markdown("### 🏥 NEET (National Eligibility cum Entrance Test)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📅 Important Dates 2025")
            dates_df = pd.DataFrame({
                "Event": ["Application Start", "Application End", "Exam Date", "Result Declaration", "Counselling Start"],
                "Date": ["Mar 1, 2025", "Mar 31, 2025", "May 5, 2025", "Jun 10, 2025", "Jun 20, 2025"]
            })
            st.dataframe(dates_df, hide_index=True, use_container_width=True)
        
        with col2:
            st.markdown("#### 📖 Exam Pattern")
            st.write("- **Duration**: 3 hours 20 minutes")
            st.write("- **Subjects**: Physics, Chemistry, Biology")
            st.write("- **Questions**: 180 (45+45+90)")
            st.write("- **Marking**: +4 for correct, -1 for wrong")
            st.write("- **Mode**: Pen and paper based")
    
    with exam_tab[2]:
        st.markdown("### 🔧 JEE (Joint Entrance Examination)")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📅 Important Dates 2025")
            dates_df = pd.DataFrame({
                "Event": ["JEE Main Session 1", "JEE Main Session 2", "JEE Advanced", "Result Declaration", "Counselling Start"],
                "Date": ["Jan 22-31, 2025", "Apr 1-10, 2025", "May 18, 2025", "Jun 10, 2025", "Jun 15, 2025"]
            })
            st.dataframe(dates_df, hide_index=True, use_container_width=True)
        
        with col2:
            st.markdown("#### 📖 Exam Pattern (JEE Main)")
            st.write("- **Duration**: 3 hours")
            st.write("- **Subjects**: Physics, Chemistry, Mathematics")
            st.write("- **Questions**: 90 (30 per subject)")
            st.write("- **Marking**: +4 for correct, -1 for wrong")
            st.write("- **Mode**: Computer-based test")

elif page == "🎯 College Predictor":
    st.markdown('<div class="main-header">🎯 College Predictor</div>', unsafe_allow_html=True)
    
    st.markdown("### Predict Your Ideal Colleges Based on Your Rank")
    
    # Load data
    cutoff_data = load_cutoff_data()
    
    col1, col2 = st.columns(2)
    
    with col1:
        exam_type = st.selectbox("Select Exam", ["KCET", "NEET", "JEE"])
        rank = st.number_input("Enter Your Rank", min_value=1, max_value=200000, value=5000)
        category = st.selectbox("Select Category", ["General", "OBC", "SC", "ST", "EWS"])
    
    with col2:
        branch = st.selectbox("Preferred Branch", 
                              ["Computer Science", "Information Science", "Electronics", 
                               "Mechanical", "Civil", "Electrical", "Chemical"])
        location = st.selectbox("Preferred Location", 
                               ["Bangalore", "Mysore", "Mangalore", "Hubli", "Any"])
        gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    
    if st.button("🔍 Predict Colleges", key="predict_btn"):
        with st.spinner("Analyzing your profile and predicting colleges..."):
            # Train model if not already trained
            if not st.session_state.predictor.model_trained:
                st.session_state.predictor.train_model(cutoff_data)
            
            # Get predictions
            predictions = st.session_state.predictor.predict_colleges(
                rank, category, branch, location
            )
            
            if not predictions.empty:
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.markdown("### 🎉 Your College Predictions")
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Display predictions
                for idx, row in predictions.head(10).iterrows():
                    with st.expander(f"🏛️ {row['college']} - {row['branch']}"):
                        col_a, col_b, col_c = st.columns(3)
                        with col_a:
                            st.metric("Cutoff Rank", f"{int(row['cutoff_rank']):,}")
                        with col_b:
                            st.metric("Your Rank", f"{rank:,}")
                        with col_c:
                            probability = max(0, min(100, 100 * (1 - (rank / row['cutoff_rank']))))
                            st.metric("Admission Chance", f"{probability:.1f}%")
                        
                        st.write(f"**Location**: {row['location']}")
                        st.write(f"**Category**: {row['category']}")
            else:
                st.error("No predictions available. Please check your inputs.")

elif page == "📄 Question Paper Analyzer":
    st.markdown('<div class="main-header">📄 Question Paper Analyzer</div>', unsafe_allow_html=True)
    
    st.markdown("### Analyze Previous Year Question Papers")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        exam_subject = st.selectbox("Select Subject", 
                                    ["Physics", "Chemistry", "Mathematics", "Biology"])
        exam_years = st.multiselect("Select Years to Analyze", 
                                    [2024, 2023, 2022, 2021, 2020], 
                                    default=[2024, 2023, 2022])
    
    with col2:
        st.markdown("#### 📁 Upload Papers")
        uploaded_files = st.file_uploader(
            "Upload Question Papers (PDF/TXT)", 
            type=['pdf', 'txt'], 
            accept_multiple_files=True
        )
    
    if st.button("🔍 Analyze Papers", key="analyze_btn"):
        with st.spinner("Analyzing question papers..."):
            # Process uploaded files or use sample data
            if uploaded_files:
                papers_text = []
                for file in uploaded_files:
                    if file.type == "application/pdf":
                        text = st.session_state.question_analyzer.extract_pdf_text(file)
                        papers_text.append(text)
                    else:
                        papers_text.append(file.read().decode())
            else:
                # Use sample data
                papers_text = st.session_state.question_analyzer.create_sample_papers()
            
            # Analyze papers
            results = st.session_state.question_analyzer.analyze_papers(papers_text)
            
            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.markdown("### 📊 Analysis Results")
            st.markdown('</div>', unsafe_allow_html=True)
            
            col_a, col_b = st.columns(2)
            
            with col_a:
                st.markdown("#### 🔥 Most Important Topics")
                for i, (topic, score) in enumerate(results['important_topics'][:10], 1):
                    st.write(f"{i}. **{topic}** (Score: {score:.2f})")
            
            with col_b:
                st.markdown("#### 🔄 Repeated Topics")
                for i, (topic, count) in enumerate(results['repeated_topics'][:10], 1):
                    st.write(f"{i}. **{topic}** (Appeared {count} times)")
            
            # Visualization
            st.markdown("#### 📈 Topic Frequency Distribution")
            topics_df = pd.DataFrame(results['repeated_topics'][:15], 
                                    columns=['Topic', 'Frequency'])
            fig = px.bar(topics_df, x='Topic', y='Frequency', 
                        title='Most Frequently Occurring Topics',
                        color='Frequency',
                        color_continuous_scale='Blues')
            fig.update_layout(xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
            
            # Recommendations
            st.markdown("#### 💡 Preparation Recommendations")
            st.info(f"""
            Based on the analysis of {len(papers_text)} papers:
            - Focus on the top 10 topics listed above
            - {results['repeated_topics'][0][0]} has appeared most frequently
            - Allocate more time to topics with high importance scores
            - Practice previous year questions from these topics
            """)

elif page == "💡 Skill Recommender":
    st.markdown('<div class="main-header">💡 Skill Recommender</div>', unsafe_allow_html=True)
    
    st.markdown("### Discover Your Ideal Engineering Branch")
    
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.write("Enter your marks/percentage in the following subjects to get personalized branch recommendations:")
    st.markdown('</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        math_marks = st.slider("Mathematics", 0, 100, 75)
        physics_marks = st.slider("Physics", 0, 100, 70)
    
    with col2:
        chemistry_marks = st.slider("Chemistry", 0, 100, 65)
        biology_marks = st.slider("Biology", 0, 100, 60)
    
    with col3:
        computer_marks = st.slider("Computer Science (if applicable)", 0, 100, 80)
        english_marks = st.slider("English", 0, 100, 70)
    
    # Additional preferences
    st.markdown("#### 🎯 Additional Preferences")
    col_a, col_b = st.columns(2)
    
    with col_a:
        interests = st.multiselect("Areas of Interest", 
                                  ["Programming", "Hardware", "Design", "Analysis", 
                                   "Management", "Research", "Innovation"])
    
    with col_b:
        career_goals = st.selectbox("Career Goal", 
                                   ["Software Development", "Core Engineering", 
                                    "Research & Development", "Management", 
                                    "Entrepreneurship", "Government Services"])
    
    if st.button("🎯 Get Recommendations", key="skill_btn"):
        with st.spinner("Analyzing your profile..."):
            # Prepare input
            marks_data = {
                'math': math_marks,
                'physics': physics_marks,
                'chemistry': chemistry_marks,
                'biology': biology_marks,
                'computer': computer_marks,
                'english': english_marks
            }
            
            # Train model if not trained
            if not st.session_state.skill_recommender.model_trained:
                st.session_state.skill_recommender.train_model()
            
            # Get recommendations
            recommendations = st.session_state.skill_recommender.recommend_branch(marks_data)
            
            st.markdown('<div class="success-box">', unsafe_allow_html=True)
            st.markdown("### 🎉 Your Branch Recommendations")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Display top recommendations
            for i, (branch, score, description) in enumerate(recommendations[:3], 1):
                with st.expander(f"#{i} {branch} (Match Score: {score:.1f}%)", expanded=(i==1)):
                    col_x, col_y = st.columns([2, 1])
                    
                    with col_x:
                        st.write(description)
                        st.markdown("**Why this branch?**")
                        if branch == "Computer Science Engineering":
                            st.write(f"- Strong performance in Mathematics ({math_marks}%) and Computer Science ({computer_marks}%)")
                            st.write("- High demand in IT industry")
                            st.write("- Excellent career prospects")
                        elif branch == "Electronics & Communication":
                            st.write(f"- Good balance in Physics ({physics_marks}%) and Mathematics ({math_marks}%)")
                            st.write("- Growing field with diverse opportunities")
                        elif branch == "Mechanical Engineering":
                            st.write(f"- Strong foundation in Physics ({physics_marks}%)")
                            st.write("- Core engineering with broad applications")
                    
                    with col_y:
                        # Score visualization
                        fig = go.Figure(go.Indicator(
                            mode="gauge+number",
                            value=score,
                            title={'text': "Match Score"},
                            gauge={'axis': {'range': [0, 100]},
                                  'bar': {'color': "darkblue"},
                                  'steps': [
                                      {'range': [0, 50], 'color': "lightgray"},
                                      {'range': [50, 75], 'color': "gray"},
                                      {'range': [75, 100], 'color': "lightblue"}],
                                  'threshold': {
                                      'line': {'color': "red", 'width': 4},
                                      'thickness': 0.75,
                                      'value': 90}}))
                        fig.update_layout(height=250)
                        st.plotly_chart(fig, use_container_width=True)
            
            # Skill analysis radar chart
            st.markdown("#### 📊 Your Skill Profile")
            skills_df = pd.DataFrame({
                'Subject': ['Math', 'Physics', 'Chemistry', 'Biology', 'Computer', 'English'],
                'Marks': [math_marks, physics_marks, chemistry_marks, 
                         biology_marks, computer_marks, english_marks]
            })
            
            fig = go.Figure(data=go.Scatterpolar(
                r=skills_df['Marks'],
                theta=skills_df['Subject'],
                fill='toself',
                name='Your Marks'
            ))
            fig.update_layout(
                polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                showlegend=False,
                height=400
            )
            st.plotly_chart(fig, use_container_width=True)

elif page == "📅 Counselling Timeline":
    st.markdown('<div class="main-header">📅 Counselling Timeline Tracker</div>', unsafe_allow_html=True)
    
    exam_timeline = st.selectbox("Select Exam", ["KCET 2025", "NEET 2025", "JEE 2025"])
    
    if "KCET" in exam_timeline:
        st.markdown("### KCET 2025 Counselling Process")
        
        # Timeline data
        timeline_data = [
            {"stage": "Result Declaration", "date": "May 10, 2025", "status": "Upcoming", "desc": "KCET results will be announced"},
            {"stage": "Registration Opens", "date": "May 20, 2025", "status": "Upcoming", "desc": "Online registration for counselling begins"},
            {"stage": "Option Entry", "date": "May 25-30, 2025", "status": "Upcoming", "desc": "Enter your college and branch preferences"},
            {"stage": "Round 1 Allotment", "date": "Jun 5, 2025", "status": "Upcoming", "desc": "First round seat allotment"},
            {"stage": "Round 1 Reporting", "date": "Jun 7-10, 2025", "status": "Upcoming", "desc": "Report to allotted college"},
            {"stage": "Round 2 Allotment", "date": "Jun 15, 2025", "status": "Upcoming", "desc": "Second round seat allotment"},
            {"stage": "Round 2 Reporting", "date": "Jun 17-20, 2025", "status": "Upcoming", "desc": "Report to allotted college"},
            {"stage": "Mop-up Round", "date": "Jun 25, 2025", "status": "Upcoming", "desc": "Final round for vacant seats"},
        ]
        
        # Progress bar
        current_date = datetime.now()
        total_stages = len(timeline_data)
        completed_stages = 0
        
        st.progress(completed_stages / total_stages)
        
        # Display timeline
        for i, stage in enumerate(timeline_data):
            with st.expander(f"{'✅' if stage['status'] == 'Completed' else '⏳'} Stage {i+1}: {stage['stage']}", 
                           expanded=(i < 2)):
                col1, col2 = st.columns([1, 3])
                with col1:
                    st.markdown(f"**📅 Date**")
                    st.write(stage['date'])
                    st.markdown(f"**Status**")
                    if stage['status'] == "Completed":
                        st.success(stage['status'])
                    elif stage['status'] == "In Progress":
                        st.warning(stage['status'])
                    else:
                        st.info(stage['status'])
                
                with col2:
                    st.markdown(f"**Description**")
                    st.write(stage['desc'])
                    
                    if i == 2:  # Option Entry stage
                        st.markdown("**Important Tips:**")
                        st.write("- Enter at least 100 options")
                        st.write("- Arrange preferences carefully")
                        st.write("- Include safe choices")
        
        # Important documents
        st.markdown("### 📋 Required Documents")
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **For Registration:**
            - KCET Admit Card
            - KCET Scorecard
            - 10th & 12th Mark Sheets
            - Transfer Certificate
            - Category Certificate (if applicable)
            """)
        
        with col2:
            st.markdown("""
            **For Admission:**
            - Allotment Letter
            - Original Documents
            - Passport Size Photos
            - Fee Payment Receipt
            - Domicile Certificate
            """)

elif page == "📊 Dashboard & Insights":
    st.markdown('<div class="main-header">📊 Dashboard & Insights</div>', unsafe_allow_html=True)
    
    # Load data
    cutoff_data = load_cutoff_data()
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Colleges", len(cutoff_data['college'].unique()))
    with col2:
        st.metric("Engineering Branches", len(cutoff_data['branch'].unique()))
    with col3:
        st.metric("Highest Cutoff", f"{cutoff_data['cutoff_rank'].min():,.0f}")
    with col4:
        st.metric("Lowest Cutoff", f"{cutoff_data['cutoff_rank'].max():,.0f}")
    
    st.markdown("---")
    
    # Top colleges by applications
    st.markdown("### 🏆 Top 10 Most Preferred Colleges")
    top_colleges = cutoff_data.groupby('college')['cutoff_rank'].mean().sort_values().head(10)
    
    fig = px.bar(
        x=top_colleges.values,
        y=top_colleges.index,
        orientation='h',
        title='Colleges by Average Cutoff Rank (Lower is Better)',
        labels={'x': 'Average Cutoff Rank', 'y': 'College'},
        color=top_colleges.values,
        color_continuous_scale='Viridis'
    )
    fig.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)
    
    # Cutoff trends
    col_a, col_b = st.columns(2)
    
    with col_a:
        st.markdown("### 📈 Branch-wise Cutoff Distribution")
        branch_cutoffs = cutoff_data.groupby('branch')['cutoff_rank'].mean().sort_values()
        
        fig = px.pie(
            values=branch_cutoffs.values,
            names=branch_cutoffs.index,
            title='Average Cutoff by Branch'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col_b:
        st.markdown("### 🌍 Location-wise Analysis")
        location_cutoffs = cutoff_data.groupby('location')['cutoff_rank'].mean().sort_values()
        
        fig = px.bar(
            x=location_cutoffs.index,
            y=location_cutoffs.values,
            title='Average Cutoff by Location',
            labels={'x': 'Location', 'y': 'Average Cutoff Rank'},
            color=location_cutoffs.values,
            color_continuous_scale='Blues'
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Category-wise analysis
    st.markdown("### 📊 Category-wise Cutoff Comparison")
    category_data = cutoff_data.groupby(['category', 'branch'])['cutoff_rank'].mean().reset_index()
    
    fig = px.box(
        cutoff_data,
        x='category',
        y='cutoff_rank',
        color='category',
        title='Cutoff Distribution by Category',
        labels={'cutoff_rank': 'Cutoff Rank', 'category': 'Category'}
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Trend analysis
    st.markdown("### 📉 Cutoff Trends (Simulated)")
    years = ['2021', '2022', '2023', '2024', '2025']
    trend_data = pd.DataFrame({
        'Year': years * 3,
        'Branch': ['CSE']*5 + ['ECE']*5 + ['Mechanical']*5,
        'Cutoff': [500, 480, 450, 430, 410,  # CSE trend (improving)
                  1200, 1180, 1150, 1120, 1100,  # ECE trend
                  3000, 2950, 2900, 2850, 2800]  # Mechanical trend
    })
    
    fig = px.line(
        trend_data,
        x='Year',
        y='Cutoff',
        color='Branch',
        markers=True,
        title='Cutoff Trends Over Years (Top 3 Branches)',
        labels={'Cutoff': 'Cutoff Rank', 'Year': 'Year'}
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "💬 FAQ Chatbot":
    st.markdown('<div class="main-header">💬 FAQ Chatbot</div>', unsafe_allow_html=True)
    
    st.markdown("### Ask Your Questions About Exams & Admissions")
    
    # Initialize chat history
    if 'chat_history' not in st.session_state:
        st.session_state.chat_history = []
    
    # FAQ knowledge base
    faq_data = {
        "when is kcet 2025": "KCET 2025 exam is scheduled for April 15-17, 2025. Applications start from February 15, 2025.",
        "kcet exam date": "KCET 2025 exam is scheduled for April 15-17, 2025.",
        "cutoff for rvce cse": "RVCE CSE typically has a cutoff around rank 500-800 for General category. However, this varies each year.",
        "how to prepare": "Focus on NCERT textbooks, practice previous year papers, take mock tests regularly, and maintain a consistent study schedule.",
        "counselling process": "The counselling process includes: 1) Registration 2) Option Entry 3) Seat Allotment 4) Document Verification 5) Fee Payment 6) Reporting to College",
        "eligibility criteria": "For KCET: You must have passed 12th with Physics, Chemistry, and Mathematics. Minimum 45% aggregate required (40% for reserved categories).",
        "application fee": "KCET application fee is around ₹500-600 for General category and ₹400-500 for reserved categories.",
        "best colleges": "Top colleges include RVCE, BMS, PES, MSRIT, NIE Mysore, and BMSCE for engineering in Karnataka.",
        "how many attempts": "KCET can be attempted multiple times. There is no restriction on the number of attempts.",
        "reservation policy": "Karnataka has reservation for SC/ST/OBC/Category-1/2A/2B/3A/3B candidates as per state government norms."
    }
    
    def get_bot_response(user_input):
        """Simple rule-based chatbot"""
        user_input_lower = user_input.lower()
        
        # Check for keyword matches
        for question, answer in faq_data.items():
            if any(word in user_input_lower for word in question.split()):
                return answer
        
        # Default responses
        if "hello" in user_input_lower or "hi" in user_input_lower:
            return "Hello! 👋 I'm here to help you with exam and admission related queries. Ask me anything!"
        elif "thank" in user_input_lower:
            return "You're welcome! Feel free to ask if you have more questions. 😊"
        elif "help" in user_input_lower:
            return "I can help you with:\n- Exam dates and schedules\n- Cutoff information\n- Counselling process\n- Eligibility criteria\n- College information\n\nJust ask your question!"
        else:
            return "I'm not sure about that. Could you rephrase your question? You can ask about exam dates, cutoffs, counselling, eligibility, or college information."
    
    # Display chat history
    chat_container = st.container()
    with chat_container:
        for i, (role, message) in enumerate(st.session_state.chat_history):
            if role == "user":
                st.markdown(f"**🧑 You:** {message}")
            else:
                st.markdown(f"**🤖 ExamAssist Bot:** {message}")
            st.markdown("---")
    
    # Chat input
    col1, col2 = st.columns([4, 1])
    with col1:
        user_question = st.text_input("Type your question here...", key="user_input", placeholder="e.g., When is KCET 2025?")
    with col2:
        send_button = st.button("Send 📤")
    
    if send_button and user_question:
        # Add user message
        st.session_state.chat_history.append(("user", user_question))
        
        # Get bot response
        bot_response = get_bot_response(user_question)
        st.session_state.chat_history.append(("bot", bot_response))
        
        # Rerun to update chat
        st.rerun()
    
    # Quick question buttons
    st.markdown("### 💡 Quick Questions")
    col_q1, col_q2, col_q3 = st.columns(3)
    
    with col_q1:
        if st.button("📅 KCET Exam Date"):
            st.session_state.chat_history.append(("user", "When is KCET 2025?"))
            st.session_state.chat_history.append(("bot", faq_data["kcet exam date"]))
            st.rerun()
    
    with col_q2:
        if st.button("🎓 Counselling Process"):
            st.session_state.chat_history.append(("user", "Tell me about counselling"))
            st.session_state.chat_history.append(("bot", faq_data["counselling process"]))
            st.rerun()
    
    with col_q3:
        if st.button("🏛️ Best Colleges"):
            st.session_state.chat_history.append(("user", "Which are the best colleges?"))
            st.session_state.chat_history.append(("bot", faq_data["best colleges"]))
            st.rerun()
    
    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 1rem;'>
    <p>ExamAssist v1.0 | Empowering Students for Better Decisions 🎓</p>
    <p>For support, contact: support@examassist.com | © 2025 ExamAssist</p>
</div>
""", unsafe_allow_html=True)