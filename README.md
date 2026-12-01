# Spam vs Not Spam Email Classifier

Machine learning project that classifies an email as **spam** or **not spam (ham)**.

- **Data:** Enron-Spam dataset (random sample of 12,000 emails in `enron_spam_sample.csv`)
- **Method:** TF-IDF text features + Naive Bayes / Logistic Regression / Linear SVM
- **App:** Streamlit web app (`app.py`) that uses the saved model `spam_model.pkl`

## Files
| File | What it is |
|---|---|
| `spam_detection.ipynb` | Step-by-step notebook: cleaning, charts, models, evaluation |
| `app.py` | Streamlit app |
| `spam_model.pkl` | Saved model made by the notebook |
| `enron_spam_sample.csv` | Data |
| `requirements.txt` | Libraries |

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Upload all these files to a **public** GitHub repository (Add file > Upload files).
2. Go to share.streamlit.io > Create app.
3. Repository: your repo, Branch: `main`, Main file path: `app.py`.
4. Click Deploy.
