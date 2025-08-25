import streamlit as st
import random
import datetime

# -------------------------
# CONFIG
# -------------------------
st.set_page_config(page_title="Project Harmony", layout="wide")

# -------------------------
# CUSTOM METALLIC THEME CSS
# -------------------------
st.markdown("""
    <style>
    body {
        background: linear-gradient(135deg, #c0c0c0, #e0e0e0, #b0c4de);
        font-family: 'Segoe UI', sans-serif;
        color: #222;
    }
    .stButton>button {
        background: linear-gradient(145deg, #dcdcdc, #a9a9a9);
        color: black;
        font-weight: bold;
        border-radius: 12px;
        padding: 0.5em 1.2em;
        box-shadow: 2px 2px 8px #888;
    }
    .stTextInput>div>div>input, .stTextArea textarea {
        border: 2px solid #aaa;
        border-radius: 8px;
    }
    .fact-check-box {
        background: #f0f8ff;
        border: 2px solid #4682b4;
        border-radius: 12px;
        padding: 1em;
        margin-top: 1em;
        box-shadow: 0 0 10px #87cefa;
    }
    .chat-bubble {
        border-radius: 12px;
        padding: 0.5em 1em;
        margin: 0.3em 0;
    }
    .safe {
        background: #e6ffe6;
        border: 1px solid #2e8b57;
    }
    .toxic {
        background: #ffe6e6;
        border: 1px solid #b22222;
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------
# Mock Fact Checker
# -------------------------
def mock_fact_check(text):
    keywords_false = ["temple desecrated", "religious attack", "minorities banned", "burnt mosque"]
    if any(k in text.lower() for k in keywords_false):
        return """❌ Verdict: False / Misleading  
        - Independent fact-checkers report no evidence for this claim.  
        - Local news outlets confirm nothing similar occurred.  
        - Always verify sensitive rumors before sharing.  
        Sources: Alt News, BOOM Fact Check"""
    else:
        return """✅ Verdict: No Misinformation Detected  
        - No fact-checks flag this as false.  
        - Considered safe, but always cross-check.  
        Sources: FactShala, Google News"""

# -------------------------
# Mock Toxicity Detection
# -------------------------
def mock_toxicity(text):
    toxic_words = ["hate", "kill", "terrorist", "dirty", "attack"]
    if any(w in text.lower() for w in toxic_words):
        return random.randint(70, 95)  # high toxicity
    else:
        return random.randint(0, 30)   # safe

# -------------------------
# Page Functions
# -------------------------
def home():
    st.title("🌍 Project Harmony")
    st.subheader("Youth-led app to fight religious hatred & disinformation")
    st.markdown(
        """
        **Our 4 Pillars:**  
        🔎 AI Fact Checker  
        💬 No Hate Zone Chat  
        📰 Hyperlocal News Verifier  
        🎨 Creative Youth Contests  

        This demo shows **Fact Checker + No Hate Zone + Contests**.
        """
    )

def fact_checker():
    st.header("🔎 AI Fact Checker (Demo)")
    rumor = st.text_area("Paste a WhatsApp forward / viral post:", height=120)
    if st.button("Check Now"):
        if rumor.strip() != "":
            verdict = mock_fact_check(rumor)
            st.markdown(f"<div class='fact-check-box'>{verdict}</div>", unsafe_allow_html=True)

def no_hate_zone():
    st.header("💬 No Hate Zone")
    st.write("Type a message below. The system flags toxic/hateful content.")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    new_msg = st.text_input("Your Message:")
    if st.button("Send"):
        if new_msg.strip() != "":
            score = mock_toxicity(new_msg)
            flagged = score > 60
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")
            st.session_state.chat.append((new_msg, score, flagged, timestamp))

    # Display chat
    for msg, score, flagged, ts in reversed(st.session_state.chat):
        css_class = "toxic" if flagged else "safe"
        st.markdown(
            f"<div class='chat-bubble {css_class}'>[{ts}] {msg} (Toxicity: {score}%)</div>",
            unsafe_allow_html=True
        )

def creative_contests():
    st.header("🎨 Creative Youth Contests")
    name = st.text_input("Your Name")
    category = st.selectbox("Category", ["Art / Poster", "Poem / Writing", "Music / Rap", "Short Video"])
    link = st.text_input("Submission Link (Google Drive/YouTube)")
    if st.button("Submit Entry"):
        if name and link:
            st.success(f"🌟 Thank you {name}! Your {category} entry has been received.")
        else:
            st.warning("Please enter both name and link.")

def about():
    st.header("ℹ️ About Project Harmony")
    st.markdown(
        """
        Built for **UNESCO Youth Hackathon 2025**.  
        Countering **religious hate & misinformation** with AI + youth creativity.  
        This demo uses **mock AI outputs** (no API keys needed).  
        """
    )

# -------------------------
# Main Navigation
# -------------------------
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home", "Fact Checker", "No Hate Zone", "Creative Contests", "About"])

if page == "Home":
    home()
elif page == "Fact Checker":
    fact_checker()
elif page == "No Hate Zone":
    no_hate_zone()
elif page == "Creative Contests":
    creative_contests()
elif page == "About":
    about()
