import streamlit as st
from langchain_community.document_loaders import WebBaseLoader
from agent import Chain
from portfolio import Portfolio
from utils import clean_text

def create_streamlit_app(llm_chain, portfolio, clean_text_func):
    st.set_page_config(layout="wide", page_title="Cold Mail Generator | Stark Industry", page_icon="🤖")
    
    # Custom CSS for a professional, "AI-agent" look
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        
        html, body, [class*="st-"] {
            font-family: 'Inter', sans-serif;
        }
        
        .main {
            background-color: #f0f2f6;
        }
        
        .stButton>button {
            width: 100%;
            border-radius: 8px;
            height: 3.5em;
            background: linear-gradient(90deg, #1e3a8a 0%, #3b82f6 100%);
            color: white;
            font-weight: 700;
            border: none;
            transition: transform 0.2s ease;
        }
        
        .stButton>button:hover {
            transform: scale(1.02);
            color: #ffffff;
        }
        
        .stTextInput>div>div>input {
            border-radius: 8px;
            padding: 12px;
            border: 1px solid #d1d5db;
        }
        
        .header-container {
            text-align: center;
            padding: 40px 0;
            background: #ffffff;
            border-radius: 15px;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }
        
        .title-text {
            color: #1e3a8a;
            font-size: 2.5rem;
            font-weight: 800;
            margin-bottom: 10px;
        }
        
        .subtitle-text {
            color: #4b5563;
            font-size: 1.1rem;
        }
        </style>
    """, unsafe_allow_html=True)

    # Sidebar
    with st.sidebar:
        st.image("https://img.icons8.com/fluency/96/artificial-intelligence.png", width=80)
        st.title("Settings")
        st.markdown("---")
        st.info("**Stark Industry AI Agent**\n\nThis tool uses Llama 3.3 to scrape job career pages and generate highly personalized cold emails.")
        st.success("✔ Model: Llama-3.3-70b\n\n✔ VectorStore: ChromaDB")
        st.markdown("---")
        st.write("Created by Vinodhan")

    # Header
    st.markdown("""
        <div class="header-container">
            <h1 class="title-text">🤖 Cold Mail Generator</h1>
            <p class="subtitle-text">Transform any job URL into a professional outreach email in seconds.</p>
        </div>
    """, unsafe_allow_html=True)

    # Input Section
    col1, col2, col3 = st.columns([1, 6, 1])
    with col2:
        url_input = st.text_input("🔗 Enter Career Page URL:", placeholder="e.g., https://careers.nike.com/jobs/page/1", value="https://careers.nike.com/assistant-head-coach-assistant-store-manager-nfs-palmanova-outlet-village/job/R-83219")
        submit_button = st.button("🚀 Generate Professional Email")

    if submit_button:
        with st.spinner("Analyzing career page and matching portfolio..."):
            try:
                loader = WebBaseLoader([url_input])
                page_content = loader.load().pop().page_content
                cleaned_data = clean_text_func(page_content)
                
                portfolio.load_portfolio()
                jobs = llm_chain.extract_jobs(cleaned_data)
                
                for job in jobs:
                    skills = job.get('skills', [])
                    links = portfolio.query_links(skills)
                    email = llm_chain.write_mail(job, links)
                    
                    st.markdown("---")
                    st.subheader(f"🎯 Targeted Role: {job.get('role', 'N/A')}")
                    
                    # Native Streamlit display
                    st.markdown("### 📝 Generated Cold Email")
                    st.code(email, language='markdown')
                        
            except Exception as e:
                st.error(f"⚠️ An Error Occurred: {e}")

if __name__ == "__main__":
    chain = Chain()
    portfolio = Portfolio()
    create_streamlit_app(chain, portfolio, clean_text)
