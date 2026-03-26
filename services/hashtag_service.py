import streamlit as st

@st.cache_data
def load_hashtags():

    hashtags = {
        "POSITIVE": ["#happy", "#vibes", "#goodtimes", "#smile"],
        "NEGATIVE": ["#sad", "#mood", "#feels"],
        "NEUTRAL": ["#life", "#moment", "#photo"]
    }

    return hashtags


def get_hashtags(sentiment):

    hashtags = load_hashtags()

    return hashtags.get(sentiment, ["#photo", "#post"])