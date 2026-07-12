import pandas as pd
import streamlit as st

from ai_logic import predict_sentiment

st.title("Prediction History with Session State")

if "history" not in st.session_state:
    st.session_state.history = []

message = st.text_area("Customer message")

if st.button("Analyze"):
    prediction = predict_sentiment(message)

    st.session_state.history.append({
        "message": message,
        "label": prediction["label"],
        "score": prediction["score"],
        "safety_flag": prediction["safety_flag"]
    })

if st.session_state.history:
    st.subheader("Prediction history")
    st.dataframe(pd.DataFrame(st.session_state.history))

if st.button("Clear history"):
    st.session_state.history = []
    st.rerun()
