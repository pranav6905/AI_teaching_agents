# 📚 Zeklavya: NCF-Aligned AI Lesson Generator

**Zeklavya** is an intelligent, agent-based educational tool designed to generate high-quality, age-appropriate lesson plans aligned with the **National Curriculum Framework (NCF) of India**.

It utilizes a multi-agent system (Generator & Reviewer) powered by **Google Gemini Pro** to ensure content is accurate, safe, and pedagogically sound for students from Grades 1 to 10.

---

##  Features

* **Multi-Agent Pipeline:**
    * **Generator Agent:** Drafts lessons and quizzes based on the specific grade level.
    * **Reviewer Agent:** Audits content for age-appropriateness, clarity, and factual correctness.
* **🇮🇳 NCF Alignment:** Grounded in real curriculum standards (NEP 2020) to prevent teaching advanced topics (like Trigonometry) to younger grades (e.g., Grade 2).
* **Automated Refinement:** If the Reviewer flags an issue (e.g., "Too complex"), the system automatically re-runs the generator to simplify the content.
* **Smart Context:** Handles "forbidden" topics by simplifying them into conceptual introductions rather than rejecting them outright.
* **Docker Ready:** Fully containerized for easy deployment on Hugging Face Spaces or any cloud platform.

---

##  Tech Stack

* **Frontend:** Streamlit (Python)
* **AI Model:** Google Gemini Pro (via `google-generativeai`)
* **Logic:** Custom Python Agents (No heavy frameworks like LangChain used)
* **Deployment:** Docker

---

##  Project Structure

```bash
Zeklavya-AI/
├── app.py              # Main UI application (Streamlit)
├── agents.py           # Core logic for Generator & Reviewer Agents
├── curriculum.json     # Knowledge base of NCF/NEP rules per grade
├── requirements.txt    # Python dependencies
├── Dockerfile          # Configuration for Docker deployment
└── .env                # API Keys (Not included in repo)
```

---

## Quick Start
1. Clone the Repository
```Bash
git clone [https://github.com/your-username/zeklavya-ai.git](https://github.com/your-username/zeklavya-ai.git)
cd zeklavya-ai
```
2. Set Up Environment
Create a .env file in the root directory and add your Google Gemini API key:

```Bash
GOOGLE_API_KEY=your_actual_api_key_here
```
3. Install Dependencies
```Bash
pip install -r requirements.txt
```
4. Run the App
```Bash
streamlit run app.py
```
