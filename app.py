import os
import pickle
import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

st.set_page_config(page_title="Spam Detector", page_icon="📧", layout="centered")

st.markdown("""
<style>
.big-title {font-size: 2.4rem; font-weight: 800; text-align: center;}
.sub {text-align: center; color: #888; margin-bottom: 1.5rem;}
.card {padding: 1.2rem; border-radius: 14px; text-align: center; font-size: 1.6rem; font-weight: 700;}
.spam {background: #ffebee; color: #c62828; border: 2px solid #e53935;}
.ham {background: #e8f5e9; color: #2e7d32; border: 2px solid #43a047;}
</style>
""", unsafe_allow_html=True)

HERE = os.path.dirname(os.path.abspath(__file__))


@st.cache_resource
def load_model():
    try:
        with open(os.path.join(HERE, "spam_model.pkl"), "rb") as f:
            d = pickle.load(f)
        return d["tfidf"], d["model"]
    except Exception:
        # if the saved model does not match this server, train again from the CSV
        df = pd.read_csv(os.path.join(HERE, "enron_spam_sample.csv")).fillna("")
        text = df["Subject"] + " " + df["Message"]
        y = df["Spam/Ham"].map({"ham": 0, "spam": 1})
        tfidf = TfidfVectorizer(stop_words="english", max_features=20000, ngram_range=(1, 2), min_df=3)
        model = LogisticRegression(max_iter=1000).fit(tfidf.fit_transform(text), y)
        return tfidf, model


tfidf, model = load_model()

st.markdown('<div class="big-title">📧 Spam Detector</div>', unsafe_allow_html=True)
st.markdown('<div class="sub">Paste an email and the model tells you if it is spam or not</div>', unsafe_allow_html=True)

examples = {
    "Write my own": "",
    "Spam example": "Congratulations!!! You won a FREE prize. Click here now to claim your $1000 cash bonus. Limited offer!",
    "Not spam example": "Hi Sara, attached is the schedule for Tuesday's meeting about the gas contract. Please review before 10 am.",
}
choice = st.selectbox("Try an example", list(examples.keys()))
subject = st.text_input("Subject")
message = st.text_area("Email message", value=examples[choice], height=200)

if st.button("Check email", type="primary", use_container_width=True):
    text = subject + " " + message
    if not text.strip():
        st.warning("Please write an email first.")
    else:
        p = float(model.predict_proba(tfidf.transform([text]))[0][1])
        if p >= 0.5:
            st.markdown(f'<div class="card spam">🚨 SPAM ({p*100:.1f}%)</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="card ham">✅ NOT SPAM ({(1-p)*100:.1f}%)</div>', unsafe_allow_html=True)
        st.progress(p, text=f"Spam probability: {p*100:.1f}%")

        vec = tfidf.transform([text])
        names = tfidf.get_feature_names_out()
        idx = vec.nonzero()[1]
        contrib = sorted(((names[i], vec[0, i] * model.coef_[0][i]) for i in idx), key=lambda x: -abs(x[1]))[:8]
        if contrib:
            st.subheader("Words that affected the decision")
            st.bar_chart(pd.DataFrame(contrib, columns=["word", "effect"]).set_index("word"))
            st.caption("Positive = pushes toward spam, negative = pushes toward not spam.")

st.divider()
st.caption("Model: TF-IDF + Logistic Regression, trained on the Enron-Spam dataset.")
