# 🤖 AI Customer Support Bot

A simple AI-powered customer support chatbot built using **Streamlit** and **SQLite**.  
It simulates a real-world e-commerce support assistant that can chat with users, store history, and provide smart responses.

---

## 🚀 How to Run (Windows)

### Step 1: Clone the Repository
```bash
git clone https://github.com/Jaya2107/ai-customer-support-bot.git
cd ai-customer-support-bot
```

### Step 2: Create a Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Requirements
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
streamlit run app/main.py
```

Once started, open the URL shown in your terminal (usually `http://localhost:8501`).

---

## 🧩 Features

- Chat-based interface for customer support  
- Saves conversation history locally using SQLite  
- Simple, lightweight UI made with Streamlit  
- Easy to modify and extend with your own AI model or API

---

## 📁 Project Structure
```
ai-customer-support-bot/
│
├── app/
│   └── main.py
│
├── data/
│   └── (auto-created chat_history.db)
│
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md
│
├── .gitignore
├── LICENSE
├── CONTRIBUTING.md
├── requirements.txt
└── README.md
```

---

## 🧠 Future Improvements
- Integration with real AI APIs (like OpenAI or Hugging Face)
- Better UI for multi-agent support
- Exportable chat summaries

---

## 👤 Author
**GitHub:** [@Jaya2107](https://github.com/Jaya2107)  
**Project:** AI Customer Support Bot  

---

## 📜 License
This project is open source under the [MIT License](LICENSE).
