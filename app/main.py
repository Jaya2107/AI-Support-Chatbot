import streamlit as st
import sqlite3
from datetime import datetime

st.set_page_config(page_title="AI Customer Support Bot", page_icon="🤖", layout="centered")

# Database setup
conn = sqlite3.connect('data/chat_history.db')
c = conn.cursor()
c.execute('''
    CREATE TABLE IF NOT EXISTS chat_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_message TEXT,
        bot_response TEXT,
        timestamp TEXT
    )
''')
conn.commit()

# Title
st.title("🤖 AI Customer Support Bot")
st.write("Welcome! How can I assist you today?")

# Chat input
user_input = st.text_input("You:", key="input")

# Chat logic (simple placeholder)
if user_input:
    bot_response = f"Thank you for your message! We’ll get back to you about: **{user_input}**"
    
    # Save conversation
    c.execute("INSERT INTO chat_history (user_message, bot_response, timestamp) VALUES (?, ?, ?)",
              (user_input, bot_response, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    
    # Display chat
    st.markdown(f"**You:** {user_input}")
    st.markdown(f"**Bot:** {bot_response}")

# View past chats
if st.button("View Chat History"):
    st.subheader("Previous Chats")
    c.execute("SELECT user_message, bot_response, timestamp FROM chat_history ORDER BY id DESC LIMIT 10")
    rows = c.fetchall()
    for row in rows:
        st.markdown(f"🕒 *{row[2]}*")
        st.markdown(f"**You:** {row[0]}")
        st.markdown(f"**Bot:** {row[1]}")
        st.markdown("---")

conn.close()
