import streamlit as st
import re

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Password Strength Checker",
    page_icon="🔐",
    layout="centered"
)

# -------------------------------------------------
# CUSTOM CSS
# -------------------------------------------------
st.markdown("""
<style>

/* REMOVE STREAMLIT HEADER & TOOLBAR */
header {
    visibility: hidden;
    height: 0px;
}
div[data-testid="stDecoration"],
div[data-testid="stToolbar"] {
    display: none;
}
.block-container {
    padding-top: 1rem;
}

/* REMOVE TEXT INPUT LABEL BAR */
div[data-testid="stTextInput"] > label {
    display: none;
}
div[data-testid="stTextInput"] {
    margin-top: 0rem;
}

/* DISABLE BROWSER AUTOFILL GREY BAR */
input:-webkit-autofill,
input:-webkit-autofill:hover,
input:-webkit-autofill:focus {
    -webkit-box-shadow: 0 0 0 1000px white inset !important;
    box-shadow: 0 0 0 1000px white inset !important;
    -webkit-text-fill-color: black !important;
}

/* PAGE BACKGROUND */
.main {
    background-color: #0e1117;
    color: white;
}

/* TITLE */
.title {
    text-align: center;
    font-size: 38px;
    font-weight: 700;
    margin-bottom: 5px;
}
.subtitle {
    text-align: center;
    font-size: 16px;
    color: #9ca3af;
    margin-bottom: 30px;
}

/* CARD */
.card {
    background: #161b22;
    padding: 28px;
    border-radius: 18px;
    box-shadow: 0 0 25px rgba(0,0,0,0.6);
}

/* STRENGTH COLORS */
.weak { color: #ef4444; }
.medium { color: #f59e0b; }
.strong { color: #22c55e; }

/* RULE TEXT */
.rule {
    font-size: 15px;
    margin: 6px 0;
}

/* PROGRESS BAR */
div[data-testid="stProgress"] > div > div {
    background-color: #1f2933;
    border-radius: 10px;
}
div[data-testid="stProgress"] div div div {
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# TITLE
# -------------------------------------------------
st.markdown('<div class="title">🔐 Password Strength Checker</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="subtitle">Check your password security in real time</div>',
    unsafe_allow_html=True
)

# -------------------------------------------------
# MAIN CARD
# -------------------------------------------------
st.markdown('<div class="card">', unsafe_allow_html=True)

# 🔥 IMPORTANT CHANGE HERE (autocomplete off)
password = st.text_input(
    "",
    type="password",
    placeholder="Enter your password",
    autocomplete="off"
)

score = 0
rules = []

if password:
    if len(password) >= 8:
        score += 1
        rules.append("✅ Minimum 8 characters")
    else:
        rules.append("❌ Minimum 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
        rules.append("✅ Uppercase letter")
    else:
        rules.append("❌ Uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
        rules.append("✅ Lowercase letter")
    else:
        rules.append("❌ Lowercase letter")

    if re.search(r"\d", password):
        score += 1
        rules.append("✅ Number")
    else:
        rules.append("❌ Number")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
        rules.append("✅ Special character")
    else:
        rules.append("❌ Special character")

    strength_percent = (score / 5) * 100

    if score <= 2:
        strength = "Weak 😟"
        color = "#ef4444"
        cls = "weak"
    elif score <= 4:
        strength = "Medium 🙂"
        color = "#f59e0b"
        cls = "medium"
    else:
        strength = "Strong 💪"
        color = "#22c55e"
        cls = "strong"

    st.markdown(f"""
    <style>
    div[data-testid="stProgress"] div div div {{
        background: linear-gradient(90deg, {color}, {color});
    }}
    </style>
    """, unsafe_allow_html=True)

    st.progress(strength_percent / 100)

    st.markdown(
        f"<h4 class='{cls}'>Strength: {strength}</h4>",
        unsafe_allow_html=True
    )

    st.markdown("### Password Rules")
    for rule in rules:
        st.markdown(f"<div class='rule'>{rule}</div>", unsafe_allow_html=True)

else:
    st.info("🔍 Start typing a password to analyze its strength")

st.markdown('</div>', unsafe_allow_html=True)

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown(
    "<p style='text-align:center; color:#6b7280; margin-top:25px;'>Built by Saicharan @2024</p>",
    unsafe_allow_html=True
)
