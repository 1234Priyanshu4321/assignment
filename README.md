# 🤖 TalentScout Hiring Assistant

TalentScout is an intelligent Hiring Assistant chatbot designed to automate the initial screening of candidates for technical roles. The application collects essential candidate information and generates role- and tech-stack-specific interview questions using a Large Language Model (LLM).

---

## 🚀 Features

- Clean and intuitive user interface built with Streamlit
- Collects candidate information:
  - Full Name  
  - Email Address  
  - Phone Number  
  - Years of Experience  
  - Desired Position(s)  
  - Current Location  
  - Tech Stack
- Generates **3–5 technical questions per technology**
- Questions categorized into:
  - Conceptual
  - Practical
  - Design / Best Practices
- Role- and experience-aware question generation
- Context maintained throughout the session
- Fallback mechanism for LLM failures
- Graceful end-of-conversation handling

---

## 🛠 Tech Stack

- **Programming Language:** Python  
- **Frontend:** Streamlit  
- **LLM Provider:** Groq  
- **Model:** llama-3.1-8b-instant  

---

## 📁 Project Structure

```
assignment/
├── app.py
├── requirements.txt
├── README.md
│
├── llm/
│   ├── groq_client.py
│   ├── prompts.py
│
├── services/
│   ├── candidate_service.py
│   ├── question_service.py
│   ├── fallback.py
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/1234Priyanshu4321/assignment.git
cd assignment
```

### 2. Create and activate virtual environment
```bash
python -m venv venv
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set environment variable

```bash
export GROQ_API_KEY=your_api_key_here
```

**On Windows:**
```bash
set GROQ_API_KEY=your_api_key_here
```

### 5. Run the application
```bash
streamlit run app.py
```

---

## 🧠 Prompt Engineering

- Structured prompts enforce strict JSON output
- No explanations or extra text in LLM responses
- Difficulty adapts to candidate experience level
- Questions align with the candidate’s desired role
- Output is parsed programmatically for reliability

---

## 🔁 Context Handling

- Candidate data is stored using Streamlit session state
- Previously entered information is reused
- Prevents redundant prompts and ensures smooth flow

---

## 🛡 Fallback Mechanism

- Automatically triggers if the LLM fails or returns invalid output
- Generates deterministic technical questions
- Ensures uninterrupted user experience

---

## 🔒 Data Privacy

- No candidate data is persisted
- All information is stored in memory only
- No databases or files are used
- API keys are managed using environment variables

---

## 🎥 Demo & Resources

- **Live Application:**  
  https://interviewpre.streamlit.app/

- **Video Demo:**  
  https://drive.google.com/file/d/1jCY1X2RYTMdQE8qUiKK1HI84sUmzXOmZ/view

- **Project Documentation:**  
  https://docs.google.com/document/d/1UW44FbDUxQx9lWxi__ltYlWIXT0MKv5-7zlVsfqjd4s/edit

---

## 👤 Author

**Priyanshu Chaturvedi**  
LinkedIn: https://www.linkedin.com/in/priyanshu-c-5b49a625a/
