# 🤖 AI Cold Mail Generator - Stark Industry

A professional AI-powered tool designed for Business Development Executives (BDEs) to automate the process of writing personalized cold emails. By scraping job career pages and matching requirements with a local portfolio, this agent crafts high-conversion outreach messages in seconds.

---

## 🚀 Overview

The **AI Cold Mail Generator** leverages the power of Large Language Models (LLMs) and Vector Databases to bridge the gap between job requirements and company capabilities. 

### 🌟 Key Features
- **Smart Web Scraping**: Automatically extracts clean text from complex career pages.
- **Job Extraction**: Uses Llama 3.3 to parse roles, skills, and descriptions into structured JSON.
- **Vector Search**: Matches job requirements against a local portfolio CSV using ChromaDB.
- **Personalized Outreach**: Generates tailored emails showcasing specific relevant projects.
- **Modern UI**: A sleek Streamlit interface for a seamless user experience.

---

## 🛠️ Tech Stack

- **Framework**: [Streamlit](https://streamlit.io/)
- **LLM**: [Groq](https://groq.com/) (Llama 3.3 70B)
- **Orchestration**: [LangChain](https://www.langchain.com/)
- **Vector Database**: [ChromaDB](https://www.trychroma.com/)
- **Language**: Python 3.10+

---

## 🏗️ Architecture

```mermaid
graph TD
    A[User Input URL] --> B[WebBaseLoader Scraper]
    B --> C[Text Cleaning Utility]
    C --> D[Llama 3.3 Job Extractor]
    D --> E[Structured Job JSON]
    E --> F[ChromaDB Vector Search]
    G[(Portfolio CSV)] --> F
    F --> H[Matching Project Links]
    H --> I[Llama 3.3 Cold Email Generator]
    I --> J[Final Personalized Email]
    J --> K[Streamlit UI Display]
```

---

## 📂 Project Structure

```text
.
├── app/
│   ├── resources/
│   │   └── my_portfolio.csv    # Your project links and tech stacks
│   ├── agent.py               # AI Logic & LLM Chains
│   ├── portfolio.py           # ChromaDB Management
│   ├── utils.py               # Utility functions (Text cleaning)
│   └── main.py                # Streamlit UI
├── docs/
│   └── screenshot.png         # Project screenshot
├── vectorstore/               # Persistent ChromaDB storage
├── .env                       # API Keys (GROQ_API_KEY)
├── .gitignore                 # Files to exclude from Git
├── requirements.txt           # Project dependencies
└── README.md                  # Project documentation
```

---

## 📸 Preview

![App Screenshot](./docs/screenshot.png)

---

## 🚦 Getting Started

### 1. Clone the Repository
```bash
git clone <repository-url>
cd GenAI-with-Illama3.1
```

### 2. Set Up Environment Variables
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_api_key_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run app/main.py
```

---

## ⚖️ License

This project is licensed under the **MIT License**. See the [LICENSE](./LICENSE) file for details.

---

Developed with ❤️ by **Vinodhan** @ Stark Industry
