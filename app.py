from dotenv import load_dotenv
load_dotenv()

import streamlit as st

st.set_page_config(
    page_title="Research Assistant AI",
    page_icon="🎓",
    layout="wide"
)

# =====================
# CUSTOM CSS
# =====================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

/* ---- Base ---- */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Seluruh halaman background biru */
.stApp {
    background: linear-gradient(160deg, #0D2B6B 0%, #1040A0 40%, #1A5CC8 70%, #0B3180 100%) !important;
    min-height: 100vh;
}

.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 900px;
}

/* ---- Header ---- */
.header-wrap {
    position: relative;
    border-radius: 18px;
    padding: 2px;
    margin-bottom: 1.5rem;
    background: linear-gradient(135deg, #5BA3FF, #A78BFA, #38BDF8, #5BA3FF);
    background-size: 300% 300%;
    animation: borderMove 5s ease infinite;
}

@keyframes borderMove {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.header-inner {
    background: linear-gradient(135deg, #0E3A8A 0%, #1652CC 60%, #1A5FD4 100%);
    border-radius: 16px;
    padding: 30px 36px;
}

.header-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.12);
    color: #93C5FD;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    padding: 4px 14px;
    border-radius: 20px;
    border: 1px solid rgba(147, 197, 253, 0.35);
    margin-bottom: 14px;
}

.header-title {
    font-size: 2.2rem;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.03em;
    line-height: 1.2;
    margin: 0 0 10px 0;
}

.header-title span {
    background: linear-gradient(90deg, #93C5FD, #C4B5FD, #67E8F9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.header-sub {
    color: #BFDBFE;
    font-size: 0.9rem;
    line-height: 1.65;
    margin: 0;
    opacity: 0.85;
}

/* ---- Tech Stack Pills ---- */
.tech-grid {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 18px;
}

.tech-pill {
    display: inline-flex;
    align-items: center;
    gap: 5px;
    background: rgba(255, 255, 255, 0.1);
    border: 1px solid rgba(255, 255, 255, 0.2);
    color: #E0F0FF;
    font-size: 12px;
    font-weight: 600;
    padding: 5px 12px;
    border-radius: 8px;
    font-family: 'JetBrains Mono', monospace;
    backdrop-filter: blur(4px);
}

/* ---- Section Label ---- */
.section-label {
    display: flex;
    align-items: center;
    gap: 8px;
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #93C5FD;
    margin-bottom: 10px;
}

.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(147,197,253,0.4), transparent);
}

/* ---- Answer Card ---- */
.answer-card {
    background: linear-gradient(135deg, rgba(10, 40, 110, 0.85) 0%, rgba(20, 60, 160, 0.75) 100%);
    border: 1px solid rgba(147, 197, 253, 0.35);
    border-radius: 14px;
    padding: 26px 30px;
    color: #DBEAFE;
    font-size: 0.9375rem;
    line-height: 1.8;
    box-shadow: 0 8px 32px rgba(10, 30, 100, 0.4), 0 0 0 1px rgba(255,255,255,0.05);
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(8px);
}

.answer-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #60A5FA, #A78BFA, #38BDF8);
    border-radius: 14px 14px 0 0;
}

.answer-label {
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #93C5FD;
    margin-bottom: 14px;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* ---- Analysis Card ---- */
.analysis-card {
    background: linear-gradient(135deg, rgba(10, 50, 80, 0.85) 0%, rgba(15, 60, 140, 0.75) 100%);
    border: 1px solid rgba(56, 189, 248, 0.35);
    border-radius: 14px;
    padding: 26px 30px;
    color: #E0F7FF;
    font-size: 0.9375rem;
    line-height: 1.8;
    box-shadow: 0 8px 32px rgba(10, 30, 100, 0.4), 0 0 0 1px rgba(255,255,255,0.05);
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(8px);
}

.analysis-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, #38BDF8, #60A5FA, #A78BFA);
    border-radius: 14px 14px 0 0;
}

/* ---- Sidebar ---- */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B2B70 0%, #0E3590 60%, #0D2F80 100%) !important;
    border-right: 1px solid rgba(147, 197, 253, 0.15) !important;
}

[data-testid="stSidebar"] .stSelectbox label {
    color: #93C5FD !important;
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.1em !important;
    text-transform: uppercase !important;
}

.sidebar-title {
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #60A5FA;
    margin-bottom: 14px;
}

.sidebar-stack-item {
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 8px 12px;
    border-radius: 8px;
    margin-bottom: 5px;
    background: rgba(255, 255, 255, 0.07);
    border: 1px solid rgba(255, 255, 255, 0.1);
    color: #BFDBFE;
    font-size: 12px;
    font-weight: 500;
    font-family: 'JetBrains Mono', monospace;
}

.dot-accent { color: #67E8F9; }

/* ---- Inputs ---- */
textarea {
    background: rgba(10, 40, 120, 0.6) !important;
    border: 1px solid rgba(147, 197, 253, 0.3) !important;
    border-radius: 10px !important;
    color: #EFF6FF !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
}

textarea::placeholder {
    color: rgba(191, 219, 254, 0.45) !important;
}

textarea:focus {
    border-color: rgba(96, 165, 250, 0.7) !important;
    box-shadow: 0 0 0 3px rgba(96, 165, 250, 0.15) !important;
}

/* ---- Button ---- */
.stButton > button {
    background: linear-gradient(135deg, #1D6FE8 0%, #4F46E5 100%) !important;
    color: #fff !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
    font-size: 0.875rem !important;
    letter-spacing: 0.03em !important;
    padding: 10px 24px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 15px rgba(29, 111, 232, 0.4) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #2D7FF5 0%, #5E56F0 100%) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(29, 111, 232, 0.55) !important;
}

.stButton > button:active {
    transform: translateY(0px) !important;
}

/* ---- Divider ---- */
hr {
    border-color: rgba(147, 197, 253, 0.15) !important;
}

/* ---- Spinner ---- */
.stSpinner > div {
    border-top-color: #60A5FA !important;
}

/* ---- Warning / info ---- */
.stAlert {
    background: rgba(30, 80, 180, 0.4) !important;
    border: 1px solid rgba(147, 197, 253, 0.3) !important;
    border-radius: 10px !important;
    color: #BFDBFE !important;
}

</style>
""", unsafe_allow_html=True)

# =====================
# HEADER
# =====================

st.markdown("""
<div class="header-wrap">
  <div class="header-inner">
    <div class="header-badge">🎓 UIR · Teknik Informatika</div>
    <div class="header-badge">By Andrino Syaddani</div>
    <h1 class="header-title">Research <span>Assistant</span> AI</h1>
    <p class="header-sub">
      Asisten penelitian berbasis AI untuk mendukung metodologi, analisis judul, dan referensi akademik mahasiswa.
    </p>
    <div class="tech-grid">
      <span class="tech-pill">⛓ LangChain</span>
      <span class="tech-pill">🔀 LangGraph</span>
      <span class="tech-pill">🔍 LangSmith</span>
      <span class="tech-pill">🧠 Gemma 3</span>
      <span class="tech-pill">📦 FAISS</span>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# =====================
# SIDEBAR
# =====================

st.sidebar.markdown('<div class="sidebar-title">📂 Navigasi</div>', unsafe_allow_html=True)

mode = st.sidebar.selectbox(
    "Pilih Mode",
    [
        "Tanya Jawab Metodologi",
        "Analisis Judul Penelitian"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown('<div class="sidebar-title">⚙️ Tech Stack</div>', unsafe_allow_html=True)

techs = [
    ("⛓", "LangChain"),
    ("🔀", "LangGraph"),
    ("🔍", "LangSmith"),
    ("🧠", "Gemma 3:4b"),
    ("📦", "FAISS"),
]
for icon, name in techs:
    st.sidebar.markdown(
        f'<div class="sidebar-stack-item"><span class="dot-accent">✦</span> {icon} {name}</div>',
        unsafe_allow_html=True
    )

# =====================
# MODE 1
# =====================

if mode == "Tanya Jawab Metodologi":

    st.markdown('<div class="section-label">💬 Tanya Jawab Metodologi</div>', unsafe_allow_html=True)

    question = st.text_area(
        "Pertanyaan",
        placeholder="Contoh: Apa perbedaan penelitian kualitatif dan kuantitatif?",
        height=130,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns([1, 5])
    with col1:
        ask = st.button("Tanya AI →", use_container_width=True)

    if ask and question.strip():

        with st.spinner("AI sedang memproses pertanyaan..."):

            from graph.workflow import graph

            result = graph.invoke({"question": question})

            st.markdown('<div class="section-label">📌 Jawaban AI</div>', unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="answer-card">
                    <div class="answer-label">✦ Jawaban</div>
                    {result["answer"]}
                </div>
                """,
                unsafe_allow_html=True
            )

    elif ask and not question.strip():
        st.warning("Masukkan pertanyaan terlebih dahulu.")

# =====================
# MODE 2
# =====================

if mode == "Analisis Judul Penelitian":

    st.markdown('<div class="section-label">📝 Analisis Judul Penelitian</div>', unsafe_allow_html=True)

    judul = st.text_area(
        "Judul Penelitian",
        placeholder="Contoh: Pengaruh Media Sosial terhadap Prestasi Belajar Mahasiswa...",
        height=130,
        label_visibility="collapsed"
    )

    col1, col2 = st.columns([1.5, 5])
    with col1:
        analyze = st.button("Analisis Judul →", use_container_width=True)

    if analyze and judul.strip():

        with st.spinner("AI sedang menganalisis judul..."):

            from langchain_ollama import ChatOllama

            llm = ChatOllama(model="gemma3:4b")

            prompt = f"""
Analisis judul penelitian berikut:

{judul}

Tentukan:

1. Jenis penelitian
2. Variabel X
3. Variabel Y
4. Instrumen penelitian
5. Metode analisis data
6. Hipotesis yang mungkin digunakan

Jawab dalam bahasa Indonesia dengan format yang rapi dan jelas.
"""

            hasil = llm.invoke(prompt)

            st.markdown('<div class="section-label">📊 Hasil Analisis</div>', unsafe_allow_html=True)

            st.markdown(
                f"""
                <div class="analysis-card">
                    <div class="answer-label" style="color:#67E8F9;">✦ Hasil Analisis</div>
                    {hasil.content}
                </div>
                """,
                unsafe_allow_html=True
            )

    elif analyze and not judul.strip():
        st.warning("Masukkan judul penelitian terlebih dahulu.")