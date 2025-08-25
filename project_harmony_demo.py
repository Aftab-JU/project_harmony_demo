
import streamlit as st
import random

st.set_page_config(page_title="Project Harmony Demo", layout="centered")

st.title("🌍 Project Harmony Demo")
st.markdown("A youth-led solution to fight religious hate & disinformation")

# Sidebar navigation
page = st.sidebar.radio("Navigate", ["Fact Checker", "No Hate Zone Chat"])

# Mock fact-check function
def mock_fact_check(text):
    # Simple fake logic for demo purposes
    keywords_false = ["temple desecrated", "religious attack", "minorities banned"]
    if any(k in text.lower() for k in keywords_false):
        return "❌ False or misleading. Verified by fact-checkers."
    else:
        return "✅ No evidence of misinformation found."

# Mock toxicity detection
def mock_toxicity(text):
    toxic_words = ["hate", "kill", "terrorist", "dirty"]
    if any(w in text.lower() for w in toxic_words):
        return random.randint(70, 95)  # toxic score
    else:
        return random.randint(0, 30)   # safe score

if page == "Fact Checker":
    st.header("🔎 Fact Checker")
    rumor = st.text_area("Paste a message/rumor you want to verify:")
    if st.button("Check Now"):
        if rumor.strip() == "":
            st.warning("Please paste a message first.")
        else:
            result = mock_fact_check(rumor)
            st.success(result)

elif page == "No Hate Zone Chat":
    st.header("💬 No Hate Zone (Community Chat)")
    st.write("Type a message below. Toxic/hateful content will be flagged automatically.")
    
    if "chat" not in st.session_state:
        st.session_state.chat = []

    new_msg = st.text_input("Your Message:")
    if st.button("Send"):
        if new_msg.strip() != "":
            score = mock_toxicity(new_msg)
            flagged = score > 60
            st.session_state.chat.append((new_msg, score, flagged))

    # Display chat
    for msg, score, flagged in reversed(st.session_state.chat):
        if flagged:
            st.error(f"{msg}  🚩 (Toxicity Score: {score}%)")
        else:
            st.write(f"🙂 {msg} (Safe: {score}%)")
