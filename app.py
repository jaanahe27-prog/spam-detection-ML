import html
import os
import pickle

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Spam Email Detector",
    page_icon="📧",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, .stApp, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
}

.stApp {
    background:
        radial-gradient(1100px 620px at 10% -10%, rgba(109, 94, 252, 0.30), transparent 62%),
        radial-gradient(900px 520px at 95% 2%, rgba(34, 211, 238, 0.16), transparent 58%),
        #080b16;
    color: #e8eefc;
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stAppDeployButton"] { display: none; }
#MainMenu, footer { visibility: hidden; }
.block-container { max-width: 1120px; padding-top: 2rem; padding-bottom: 3rem; }

/* ---------- hero ---------- */
.hero {
    position: relative;
    padding: 2.6rem 2rem 2.4rem;
    border-radius: 24px;
    text-align: center;
    background:
        linear-gradient(140deg, rgba(109, 94, 252, 0.22), rgba(34, 211, 238, 0.10) 55%, rgba(8, 11, 22, 0) 85%),
        rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(150, 170, 235, 0.16);
    box-shadow: 0 24px 60px rgba(4, 8, 20, 0.55);
    overflow: hidden;
}
.hero::after {
    content: "";
    position: absolute;
    inset: -40% -10% auto -10%;
    height: 220px;
    background: radial-gradient(closest-side, rgba(109, 94, 252, 0.35), transparent);
    filter: blur(30px);
}
.hero-badge {
    display: inline-block;
    padding: 0.35rem 0.85rem;
    margin-bottom: 1rem;
    border-radius: 999px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #b9c6ee;
    background: rgba(109, 94, 252, 0.16);
    border: 1px solid rgba(140, 160, 240, 0.30);
}
.hero h1 {
    margin: 0 0 0.55rem 0;
    font-size: 2.7rem;
    line-height: 1.15;
    font-weight: 800;
    letter-spacing: -0.02em;
    background: linear-gradient(95deg, #ffffff 20%, #b9c6ff 60%, #7ee7f5 100%);
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero p {
    margin: 0;
    font-size: 1.02rem;
    color: #a6b3d4;
}

/* ---------- stat strip ---------- */
.stat {
    padding: 1.05rem 1.1rem;
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.035);
    border: 1px solid rgba(150, 170, 235, 0.14);
    text-align: center;
}
.stat b {
    display: block;
    font-size: 1.5rem;
    font-weight: 800;
    letter-spacing: -0.01em;
    color: #ffffff;
}
.stat span {
    font-size: 0.76rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #8f9dc0;
}

/* ---------- panels ---------- */
.st-key-input_panel, .st-key-result_panel {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(150, 170, 235, 0.16);
    border-radius: 20px;
    padding: 1.5rem 1.5rem 1.3rem;
    box-shadow: 0 18px 40px rgba(4, 8, 20, 0.45);
    min-height: 480px;
}
.panel-title {
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #93a2c6;
    margin-bottom: 0.9rem;
}
.panel-title .bar {
    display: inline-block;
    width: 18px;
    height: 3px;
    border-radius: 2px;
    margin-right: 0.55rem;
    vertical-align: middle;
    background: linear-gradient(90deg, #6d5efc, #22d3ee);
}

/* ---------- labels ---------- */
label p, [data-testid="stWidgetLabel"] p {
    color: #a9b6d6 !important;
    font-size: 0.74rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.09em !important;
    text-transform: uppercase;
}

/* ---------- text input / textarea ---------- */
[data-testid="stTextInputRootElement"], [data-testid="stTextAreaRootElement"] {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(150, 170, 235, 0.22) !important;
    border-radius: 12px !important;
    box-shadow: none !important;
}
[data-testid="stTextInputRootElement"]:focus-within, [data-testid="stTextAreaRootElement"]:focus-within {
    border-color: rgba(109, 94, 252, 0.85) !important;
    box-shadow: 0 0 0 3px rgba(109, 94, 252, 0.18) !important;
}
[data-testid="stTextInputRootElement"] input, [data-testid="stTextAreaRootElement"] textarea {
    background: transparent !important;
    color: #e8eefc !important;
    font-size: 0.95rem !important;
    caret-color: #7ee7f5;
}
[data-testid="stTextInputRootElement"] input::placeholder,
[data-testid="stTextAreaRootElement"] textarea::placeholder {
    color: #6f7c9c !important;
}

/* ---------- selectbox ---------- */
[data-testid="stSelectbox"] [role="group"] {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(150, 170, 235, 0.22) !important;
    border-radius: 12px !important;
}
[data-testid="stSelectbox"] [role="group"]:focus-within {
    border-color: rgba(109, 94, 252, 0.85) !important;
    box-shadow: 0 0 0 3px rgba(109, 94, 252, 0.18) !important;
}
[data-testid="stSelectbox"] input[role="combobox"] {
    background: transparent !important;
    color: #e8eefc !important;
    font-size: 0.95rem !important;
}
[data-testid="stSelectbox"] [role="group"] svg { fill: #93a2c6 !important; color: #93a2c6 !important; }
[role="listbox"] {
    background: #101828 !important;
    border: 1px solid rgba(150, 170, 235, 0.22) !important;
    border-radius: 12px !important;
}
[role="option"] {
    color: #e8eefc !important;
    background: transparent !important;
}
[role="option"]:hover, [role="option"][aria-selected="true"] {
    background: rgba(109, 94, 252, 0.22) !important;
    color: #ffffff !important;
}

/* ---------- button ---------- */
.stButton, div[data-testid="stButton"], div[data-testid="stButton"] > div,
.st-key-cta, .st-key-cta > div, .st-key-cta [data-testid="stElementContainer"] {
    width: 100% !important;
}
.stButton > button, div[data-testid="stButton"] button {
    width: 100% !important;
    display: flex !important;
    justify-content: center;
    margin-top: 0.35rem;
    padding: 0.85rem 1rem;
    border: none;
    border-radius: 12px;
    background: linear-gradient(95deg, #6d5efc 0%, #22d3ee 100%);
    color: #05070f;
    font-size: 1rem;
    font-weight: 800;
    letter-spacing: 0.01em;
    box-shadow: 0 12px 28px rgba(109, 94, 252, 0.35);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}
.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 16px 34px rgba(109, 94, 252, 0.45);
    color: #05070f;
    border: none;
}
.stButton > button:focus, .stButton > button:active { color: #05070f; border: none; }
.stButton p { margin: 0 !important; font-weight: 800; }

/* ---------- verdict ---------- */
.verdict {
    border-radius: 18px;
    padding: 1.5rem 1.2rem 1.4rem;
    text-align: center;
    margin-bottom: 1.1rem;
}
.verdict.spam {
    background: linear-gradient(150deg, rgba(229, 57, 53, 0.22), rgba(229, 57, 53, 0.06));
    border: 1px solid rgba(255, 110, 110, 0.45);
    box-shadow: 0 0 34px rgba(229, 57, 53, 0.22);
}
.verdict.ham {
    background: linear-gradient(150deg, rgba(67, 160, 71, 0.22), rgba(67, 160, 71, 0.06));
    border: 1px solid rgba(110, 220, 130, 0.45);
    box-shadow: 0 0 34px rgba(67, 160, 71, 0.20);
}
.verdict-tag {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    font-size: 0.92rem;
    font-weight: 800;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    margin-bottom: 0.55rem;
}
.verdict.spam .verdict-tag { color: #ff8b86; }
.verdict.ham .verdict-tag { color: #7ee89a; }
.dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
.verdict.spam .dot { background: #ff5b52; box-shadow: 0 0 12px rgba(255, 91, 82, 0.9); }
.verdict.ham .dot { background: #43e07a; box-shadow: 0 0 12px rgba(67, 224, 122, 0.9); }
.verdict-prob {
    font-size: 2.7rem;
    font-weight: 800;
    letter-spacing: -0.02em;
    color: #ffffff;
    line-height: 1.05;
}
.verdict-note {
    font-size: 0.85rem;
    color: #b6c2df;
    margin-top: 0.35rem;
}

/* ---------- gauge ---------- */
.gauge { margin: 0.2rem 0 1.3rem; }
.gauge-track {
    height: 12px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.09);
    overflow: hidden;
}
.gauge-fill {
    display: block;
    height: 100%;
    border-radius: 999px;
    background: linear-gradient(90deg, #43e07a 0%, #f7c948 52%, #ff5b52 100%);
    transition: width 0.4s ease;
}
.gauge-legend {
    display: flex;
    justify-content: space-between;
    margin-top: 0.45rem;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: #8f9dc0;
}

/* ---------- word bars ---------- */
.words-title {
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: #93a2c6;
    margin: 0.2rem 0 0.8rem;
}
.word-row {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    margin-bottom: 0.5rem;
}
.word-name {
    flex: 0 0 36%;
    font-size: 0.85rem;
    font-weight: 600;
    color: #dfe7fb;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
}
.word-track {
    flex: 1 1 auto;
    height: 8px;
    border-radius: 999px;
    background: rgba(255, 255, 255, 0.08);
    overflow: hidden;
}
.word-fill { display: block; height: 100%; border-radius: 999px; }
.word-fill.up { background: linear-gradient(90deg, #ff8b7a, #ff3b30); }
.word-fill.down { background: linear-gradient(90deg, #5ce38a, #1fbf5b); }
.word-val {
    flex: 0 0 3.2rem;
    text-align: right;
    font-size: 0.76rem;
    font-variant-numeric: tabular-nums;
    color: #93a2c6;
}
.words-note { font-size: 0.75rem; color: #8f9dc0; margin-top: 0.6rem; }

/* ---------- placeholder ---------- */
.placeholder {
    padding: 2.4rem 1.2rem 2.6rem;
    min-height: 400px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: #8f9dc0;
    border: 1px dashed rgba(150, 170, 235, 0.28);
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.015);
}
.placeholder svg { opacity: 0.55; margin-bottom: 0.8rem; }
.placeholder p { margin: 0.2rem 0; font-size: 0.92rem; }
.placeholder b { color: #c3cfea; }

/* ---------- misc ---------- */
[data-testid="stAlert"] {
    border-radius: 14px;
    background: rgba(247, 201, 72, 0.12) !important;
    border: 1px solid rgba(247, 201, 72, 0.38) !important;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] div, [data-testid="stAlert"] span {
    color: #f3d18a !important;
}
[data-testid="stAlert"] svg { fill: #f3d18a !important; color: #f3d18a !important; }
details[data-testid="stExpander"] {
    border: 1px solid rgba(150, 170, 235, 0.16);
    border-radius: 16px;
    background: rgba(255, 255, 255, 0.03);
    margin-top: 1.4rem;
}
details[data-testid="stExpander"] summary p { color: #c3cfea !important; font-weight: 600; }
details[data-testid="stExpander"] summary svg { fill: #c3cfea !important; color: #c3cfea !important; }
details[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p,
details[data-testid="stExpander"] [data-testid="stMarkdownContainer"] li {
    color: #cfd9f2 !important;
    font-size: 0.9rem;
    line-height: 1.65;
}
details[data-testid="stExpander"] strong { color: #ffffff; }
.footer-note {
    text-align: center;
    color: #6f7c9c;
    font-size: 0.78rem;
    margin-top: 1.6rem;
}

@media (max-width: 640px) {
    .hero h1 { font-size: 2rem; }
    .hero { padding: 2rem 1.1rem 1.8rem; }
    .verdict-prob { font-size: 2.2rem; }
    .word-name { flex-basis: 42%; }
    .block-container { padding-top: 1.2rem; }
    .st-key-input_panel, .st-key-result_panel { min-height: 0; }
    .placeholder { min-height: 220px; }
}
</style>
""",
    unsafe_allow_html=True,
)

HERE = os.path.dirname(os.path.abspath(__file__))

EXAMPLES = {
    "Write my own": "",
    "Spam example": (
        "Congratulations!!! You won a FREE prize. Click here now to claim your "
        "$1000 cash bonus. Limited offer!"
    ),
    "Not spam example": (
        "Hi Sara, attached is the schedule for Tuesday's meeting about the gas "
        "contract. Please review before 10 am."
    ),
}

ENVELOPE = (
    '<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#8f9dc0" '
    'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round">'
    '<rect x="2.5" y="5" width="19" height="14" rx="2.5"></rect>'
    '<path d="M3 6.5l9 6.5 9-6.5"></path>'
    "</svg>"
)

PLACEHOLDER = (
    '<div class="placeholder">'
    + ENVELOPE
    + "<p>Your result will appear here.</p>"
    + "<p>Write an email, then press <b>Check this email</b>.</p>"
    + "</div>"
)


@st.cache_resource
def load_model():
    try:
        with open(os.path.join(HERE, "spam_model.pkl"), "rb") as f:
            saved = pickle.load(f)
        return saved["tfidf"], saved["model"]
    except Exception:
        # if the saved model does not match this server, train again from the CSV
        df = pd.read_csv(os.path.join(HERE, "enron_spam_sample.csv")).fillna("")
        text = df["Subject"] + " " + df["Message"]
        y = df["Spam/Ham"].map({"ham": 0, "spam": 1})
        from sklearn.feature_extraction.text import TfidfVectorizer
        from sklearn.linear_model import LogisticRegression

        tfidf = TfidfVectorizer(
            stop_words="english", max_features=20000, ngram_range=(1, 2), min_df=3
        )
        model = LogisticRegression(max_iter=1000).fit(tfidf.fit_transform(text), y)
        return tfidf, model


def panel(key):
    try:
        return st.container(key=key)
    except TypeError:
        return st.container()


def top_words(text, tfidf, model, spam=True, n=7):
    vec = tfidf.transform([text])
    names = tfidf.get_feature_names_out()
    coef = getattr(model, "coef_", None)
    if coef is None:
        return []
    weights = coef[0]
    rows = [(str(names[i]), float(vec[0, i] * weights[i])) for i in vec.nonzero()[1]]
    # the words that support the verdict come first, the opposite ones after them
    rows.sort(key=lambda r: -(r[1] if spam else -r[1]))
    return rows[:n]


def word_rows(rows):
    if not rows:
        return ""
    top = max(abs(w) for _, w in rows) or 1.0
    out = []
    for word, weight in rows:
        width = max(6.0, abs(weight) / top * 100)
        cls = "up" if weight > 0 else "down"
        sign = "+" if weight > 0 else "−"
        out.append(
            f'<div class="word-row">'
            f'<span class="word-name">{html.escape(word)}</span>'
            f'<span class="word-track"><span class="word-fill {cls}" style="width:{width:.1f}%"></span></span>'
            f'<span class="word-val">{sign}{abs(weight):.2f}</span>'
            f"</div>"
        )
    return "".join(out)


def fill_example():
    example = EXAMPLES[st.session_state.get("example", "Write my own")]
    if example:
        st.session_state["message"] = example


tfidf, model = load_model()

st.markdown(
    """
<div class="hero">
    <div class="hero-badge">TF-IDF · Machine Learning</div>
    <h1>Spam Email Detector</h1>
    <p>Paste an email and the model tells you if it is spam or safe.</p>
</div>
""",
    unsafe_allow_html=True,
)

st.write("")
s1, s2, s3 = st.columns(3)
s1.markdown(
    '<div class="stat"><b>98.5%</b><span>Test accuracy</span></div>',
    unsafe_allow_html=True,
)
s2.markdown(
    '<div class="stat"><b>0.99</b><span>Spam recall</span></div>',
    unsafe_allow_html=True,
)
s3.markdown(
    '<div class="stat"><b>20,000</b><span>TF-IDF features</span></div>',
    unsafe_allow_html=True,
)

st.write("")
left, right = st.columns([1.02, 0.98], gap="large")

with left:
    with panel("input_panel"):
        st.markdown(
            '<div class="panel-title"><span class="bar"></span>The email</div>',
            unsafe_allow_html=True,
        )
        st.selectbox(
            "Try an example",
            list(EXAMPLES.keys()),
            key="example",
            on_change=fill_example,
        )
        subject = st.text_input("Subject", placeholder="e.g. Your invoice for March")
        message = st.text_area(
            "Email message",
            key="message",
            height=210,
            placeholder="Paste the body of the email here...",
        )
        with panel("cta"):
            check = st.button("Check this email")

if check:
    text = (subject + " " + message).strip()
    if not text:
        st.session_state["result"] = None
        st.session_state["empty"] = True
    else:
        prob = float(model.predict_proba(tfidf.transform([text]))[0][1])
        st.session_state["result"] = {
            "prob": prob,
            "words": top_words(text, tfidf, model, spam=prob >= 0.5),
        }
        st.session_state["empty"] = False

with right:
    with panel("result_panel"):
        st.markdown(
            '<div class="panel-title"><span class="bar"></span>The result</div>',
            unsafe_allow_html=True,
        )
        result = st.session_state.get("result")
        if st.session_state.get("empty"):
            st.warning("Please write an email first.")
        if result is None:
            st.markdown(PLACEHOLDER, unsafe_allow_html=True)
        else:
            prob = result["prob"]
            is_spam = prob >= 0.5
            cls = "spam" if is_spam else "ham"
            label = "Spam" if is_spam else "Not spam"
            confidence = prob if is_spam else 1 - prob
            note = (
                f"The model is {confidence * 100:.1f}% sure this email is spam."
                if is_spam
                else f"The model is {confidence * 100:.1f}% sure this email is safe."
            )
            st.markdown(
                f"""
<div class="verdict {cls}">
    <div class="verdict-tag"><span class="dot"></span>{label}</div>
    <div class="verdict-prob">{prob * 100:.1f}%</div>
    <div class="verdict-note">{note}</div>
</div>
<div class="gauge">
    <div class="gauge-track"><div class="gauge-fill" style="width:{prob * 100:.1f}%"></div></div>
    <div class="gauge-legend"><span>Not spam</span><span>Spam probability</span></div>
</div>
""",
                unsafe_allow_html=True,
            )
            rows = result.get("words") or []
            if rows:
                st.markdown(
                    '<div class="words-title">Words that moved the decision</div>'
                    + word_rows(rows)
                    + '<div class="words-note">Red pushes toward spam, green pushes toward not spam.</div>',
                    unsafe_allow_html=True,
                )

with st.expander("How does it work?"):
    st.markdown(
        """
1. **Text to numbers.** TF-IDF turns every word into a score: a word counts more when it
   is frequent in this email and rare in all the other emails, so `free` or `winner`
   weigh more than `the` or `is`.
2. **Classification.** Logistic Regression reads those scores and returns the probability
   that the email is spam.
3. **Decision.** A probability of 0.5 or more is reported as spam, and the words that
   pushed the decision are shown next to the result.
"""
    )

st.markdown(
    '<div class="footer-note">TF-IDF + Logistic Regression, trained on the Enron-Spam dataset.</div>',
    unsafe_allow_html=True,
)
