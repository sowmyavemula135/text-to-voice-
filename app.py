
"""
Text to Voice (Text-to-Speech) App
Converts text into natural speech in many languages (incl. Indian
languages) using Google Text-to-Speech (gTTS). Needs internet,
but NO API key.
"""
from io import BytesIO
import time

import streamlit as st
from gtts import gTTS

st.set_page_config(
    page_title="Text to Voice Studio",
    page_icon="🔊",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------------- Custom CSS & Animations ----------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    /* Global Font & Background */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 15% 15%, rgba(99, 102, 241, 0.16), transparent 40%),
                    radial-gradient(circle at 85% 20%, rgba(236, 72, 153, 0.14), transparent 40%),
                    radial-gradient(circle at 50% 90%, rgba(14, 165, 233, 0.12), transparent 45%),
                    #0b0f19;
        color: #f1f5f9;
    }

    /* Hide default Streamlit header clutter */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {background: transparent !important;}

    /* Keyframe Animations */
    @keyframes fadeInUp {
        from { opacity: 0; transform: translateY(18px); }
        to { opacity: 1; transform: translateY(0); }
    }

    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
    }

    @keyframes wave {
        0%, 100% { height: 10px; opacity: 0.55; }
        50% { height: 34px; opacity: 1; }
    }

    @keyframes shimmer {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Hero Header */
    .hero-container {
        text-align: center;
        padding: 1.5rem 1rem 1.2rem 1rem;
        animation: fadeInUp 0.7s ease-out;
    }

    .hero-icon {
        font-size: 3rem;
        display: inline-block;
        animation: float 3s ease-in-out infinite;
        filter: drop-shadow(0 0 18px rgba(99, 102, 241, 0.55));
    }

    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        margin: 0.25rem 0 0.4rem 0;
        background: linear-gradient(90deg, #818cf8, #c084fc, #f472b6, #38bdf8);
        background-size: 300% 300%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shimmer 6s ease infinite;
        letter-spacing: -0.02em;
    }

    .hero-subtitle {
        color: #94a3b8;
        font-size: 1rem;
        max-width: 520px;
        margin: 0 auto;
    }

    /* Glass Card */
    .glass-card {
        background: rgba(15, 23, 42, 0.65);
        backdrop-filter: blur(14px);
        -webkit-backdrop-filter: blur(14px);
        border: 1px solid rgba(148, 163, 184, 0.16);
        border-radius: 18px;
        padding: 1.25rem 1.4rem;
        margin: 0.8rem 0;
        box-shadow: 0 10px 35px rgba(0, 0, 0, 0.35);
        animation: fadeInUp 0.6s ease-out;
    }

    /* Stat Pills */
    .stats-row {
        display: flex;
        gap: 0.6rem;
        flex-wrap: wrap;
        margin: 0.5rem 0 1rem 0;
    }

    .stat-pill {
        background: rgba(30, 41, 59, 0.75);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 999px;
        padding: 0.3rem 0.85rem;
        font-size: 0.8rem;
        color: #cbd5e1;
        font-weight: 500;
    }

    .stat-pill strong {
        color: #a5b4fc;
    }

    /* Animated Equalizer */
    .wave-wrapper {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 6px;
        height: 44px;
        margin: 0.6rem 0;
    }

    .wave-bar {
        width: 5px;
        height: 12px;
        border-radius: 999px;
        background: linear-gradient(180deg, #38bdf8, #818cf8, #f472b6);
        animation: wave 1.1s ease-in-out infinite;
    }
    .wave-bar:nth-child(2) { animation-delay: 0.12s; }
    .wave-bar:nth-child(3) { animation-delay: 0.24s; }
    .wave-bar:nth-child(4) { animation-delay: 0.36s; }
    .wave-bar:nth-child(5) { animation-delay: 0.48s; }
    .wave-bar:nth-child(6) { animation-delay: 0.36s; }
    .wave-bar:nth-child(7) { animation-delay: 0.24s; }
    .wave-bar:nth-child(8) { animation-delay: 0.12s; }

    /* Text Area & Inputs */
    .stTextArea textarea {
        background: rgba(15, 23, 42, 0.85) !important;
        border: 1px solid rgba(148, 163, 184, 0.25) !important;
        border-radius: 14px !important;
        color: #f8fafc !important;
        font-size: 0.98rem !important;
        padding: 0.85rem !important;
        transition: border-color 0.25s ease, box-shadow 0.25s ease;
    }
    .stTextArea textarea:focus {
        border-color: #818cf8 !important;
        box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.22) !important;
    }

    /* Primary Button */
    div.stButton > button[kind="primary"] {
        width: 100%;
        background: linear-gradient(90deg, #6366f1, #8b5cf6, #ec4899);
        background-size: 200% auto;
        color: #ffffff;
        font-weight: 600;
        font-size: 1rem;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.4rem;
        box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4);
        transition: all 0.25s ease;
    }
    div.stButton > button[kind="primary"]:hover {
        background-position: right center;
        transform: translateY(-2px);
        box-shadow: 0 12px 28px rgba(236, 72, 153, 0.45);
    }

    /* Download Button */
    div.stDownloadButton > button {
        width: 100%;
        background: rgba(30, 41, 59, 0.85);
        color: #e2e8f0;
        border: 1px solid rgba(129, 140, 248, 0.45);
        border-radius: 12px;
        padding: 0.65rem 1.2rem;
        font-weight: 600;
        transition: all 0.25s ease;
    }
    div.stDownloadButton > button:hover {
        background: rgba(99, 102, 241, 0.22);
        border-color: #818cf8;
        transform: translateY(-2px);
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background: rgba(11, 15, 25, 0.92);
        border-right: 1px solid rgba(148, 163, 184, 0.14);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------- Data ----------------
LANGUAGES = {
    "English": "en", "Hindi": "hi", "Telugu": "te", "Tamil": "ta",
    "Bengali": "bn", "Marathi": "mr", "Kannada": "kn", "Malayalam": "ml",
    "Gujarati": "gu", "Urdu": "ur", "French": "fr", "Spanish": "es",
    "German": "de", "Japanese": "ja",
}

ACCENTS = {
    "Indian": "co.in",
    "American": "com",
    "British": "co.uk",
    "Australian": "com.au",
}

SAMPLES = {
    "English": "Hello! Welcome to my text to speech studio. Have a great day.",
    "Hindi": "नमस्ते! मेरे टेक्स्ट टू स्पीच प्रोजेक्ट में आपका स्वागत है।",
    "Telugu": "నమస్కారం! నా టెక్స్ట్ టు స్పీచ్ ప్రాజెక్ట్‌కు స్వాగతం.",
}


def synthesize(text: str, lang: str, tld: str, slow: bool) -> bytes:
    buf = BytesIO()
    gTTS(text=text, lang=lang, tld=tld, slow=slow).write_to_fp(buf)
    return buf.getvalue()


def equalizer_html() -> str:
    bars = "".join('<div class="wave-bar"></div>' for _ in range(8))
    return f'<div class="wave-wrapper">{bars}</div>'


# ---------------- Session State ----------------
if "history" not in st.session_state:
    st.session_state.history = []
if "last_lang" not in st.session_state:
    st.session_state.last_lang = "English"
if "text_input" not in st.session_state:
    st.session_state.text_input = SAMPLES["English"]

# ---------------- Sidebar ----------------
with st.sidebar:
    st.markdown("### 🎛️ Voice Settings")
    lang_name = st.selectbox("Language", list(LANGUAGES.keys()))

    # Update sample text automatically when switching language
    if lang_name != st.session_state.last_lang:
        st.session_state.last_lang = lang_name
        st.session_state.text_input = SAMPLES.get(lang_name, "")

    accent = "Indian"
    if lang_name == "English":
        accent = st.selectbox("Accent", list(ACCENTS.keys()))

    slow = st.toggle("Slow speech mode", value=False)
    st.caption("💡 Tip: Type your text in the same script/language you select.")

    if st.session_state.history:
        st.divider()
        st.markdown("### 🕘 Recent Clips")
        for idx, item in enumerate(st.session_state.history[:5]):
            with st.expander(f"{item['lang']} • {item['preview']}", expanded=False):
                st.audio(item["audio"], format="audio/mp3")

# ---------------- Hero Header ----------------
st.markdown(
    """
    <div class="hero-container">
        <div class="hero-icon">🎙️</div>
        <div class="hero-title">Text to Voice Studio</div>
        <p class="hero-subtitle">
            Transform written words into natural, expressive speech across 14+ languages with instant playback and MP3 download.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------------- Input Section ----------------
st.markdown('<div class="glass-card">', unsafe_allow_html=True)

source = st.radio(
    "Choose input method",
    ["✍️ Type text", "📄 Upload .txt"],
    horizontal=True,
    label_visibility="collapsed",
)

if source == "✍️ Type text":
    text = st.text_area(
        "Your text",
        key="text_input",
        height=180,
        max_chars=5000,
        placeholder="Type or paste something here...",
    )
else:
    file = st.file_uploader("Upload a .txt file", type=["txt"])
    text = file.read().decode("utf-8", errors="ignore") if file else ""
    if text:
        st.text_area("File preview", text, height=180, disabled=True)

# Live stats pills
char_count = len(text)
word_count = len(text.split()) if text.strip() else 0
est_seconds = max(1, round(word_count / (1.8 if slow else 2.5))) if word_count else 0

st.markdown(
    f"""
    <div class="stats-row">
        <div class="stat-pill">Characters: <strong>{char_count} / 5000</strong></div>
        <div class="stat-pill">Words: <strong>{word_count}</strong></div>
        <div class="stat-pill">Est. Duration: <strong>~{est_seconds}s</strong></div>
        <div class="stat-pill">Speed: <strong>{"Slow" if slow else "Normal"}</strong></div>
    </div>
    """,
    unsafe_allow_html=True,
)

convert_clicked = st.button("🔊 Convert to Speech", type="primary")
st.markdown("</div>", unsafe_allow_html=True)

# ---------------- Output Section ----------------
if convert_clicked:
    if not text.strip():
        st.warning("Please enter some text before converting.")
    else:
        status_placeholder = st.empty()
        with status_placeholder.container():
            st.markdown(
                f"""
                <div class="glass-card" style="text-align:center;">
                    <div style="color:#a5b4fc; font-weight:600; margin-bottom:4px;">
                        Synthesizing {lang_name} voice...
                    </div>
                    {equalizer_html()}
                </div>
                """,
                unsafe_allow_html=True,
            )

        try:
            audio = synthesize(text, LANGUAGES[lang_name], ACCENTS[accent], slow)
            time.sleep(0.35)  # brief pause so the animation feels smooth
        except Exception as e:
            status_placeholder.empty()
            st.error(f"Failed: {e}. Check your internet connection.")
            st.stop()

        status_placeholder.empty()

        # Save to session history
        preview = (text.strip()[:28] + "...") if len(text.strip()) > 28 else text.strip()
        st.session_state.history.insert(
            0, {"lang": lang_name, "preview": preview, "audio": audio}
        )

        # Render animated player card
        st.markdown(
            f"""
            <div class="glass-card">
                <div style="text-align:center; font-weight:600; color:#34d399; margin-bottom:0.3rem;">
                    ✨ Audio Ready ({lang_name}{f' • {accent}' if lang_name == 'English' else ''})
                </div>
                {equalizer_html()}
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.audio(audio, format="audio/mp3")
        st.download_button(
            "⬇️ Download MP3",
            audio,
            file_name=f"speech_{lang_name.lower()}.mp3",
            mime="audio/mpeg",
        )