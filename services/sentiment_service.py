import streamlit as st
from transformers import pipeline

@st.cache_resource
def load_sentiment_model():
    return pipeline(
        "sentiment-analysis",
        model="distilbert-base-uncased-finetuned-sst-2-english"
    )

def detect_sentiment(text):

    sentiment_model = load_sentiment_model()

    result = sentiment_model(text)[0]

    return result["label"]