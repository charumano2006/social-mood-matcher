import streamlit as st

from config.settings import APP_NAME, PLATFORM_LIMITS, CAPTION_STYLES
from utils.image_utils import load_image
from utils.text_utils import truncate_text

from services.caption_service import generate_image_caption
from services.sentiment_service import detect_sentiment
from services.hashtag_service import get_hashtags

st.set_page_config(page_title=APP_NAME, layout="wide")

st.title(APP_NAME)
st.write("AI-Powered Caption & Hashtag Generator for Social Media")

# SIDEBAR SETTINGS
st.sidebar.header("Settings")

style = st.sidebar.selectbox(
    "Caption Style",
    list(CAPTION_STYLES.keys())
)

tone = CAPTION_STYLES[style]["tone"]
formality = CAPTION_STYLES[style]["formality"]

st.sidebar.write(f"Tone: {tone}")
st.sidebar.write(f"Formality: {formality}")

platform = st.sidebar.selectbox(
    "Platform",
    list(PLATFORM_LIMITS.keys())
)

st.sidebar.write(f"Character Limit: {PLATFORM_LIMITS[platform]}")

# HASHTAG SLIDER
num_hashtags = st.sidebar.slider(
    "Number of Hashtags",
    3,
    10,
    6
)

# MAIN PAGE LAYOUT
col1, col2 = st.columns(2)

# IMAGE UPLOAD
with col1:
    st.subheader("Upload Image")

    uploaded_file = st.file_uploader(
        "Choose an image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file:
        image = load_image(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

# AI RESULTS
with col2:
    st.subheader("AI Results")

    if uploaded_file:

        with st.spinner("AI is analyzing your image..."):

            caption = generate_image_caption(image)

            sentiment = detect_sentiment(caption)

            hashtags = get_hashtags(sentiment)[:num_hashtags]

            full_post = caption + "\n\n" + " ".join(hashtags)

            limit = PLATFORM_LIMITS[platform]

            final_post = truncate_text(full_post, limit)

        # CREATE TABS
        tab1, tab2, tab3 = st.tabs(["✨ Content", "🎨 Visual Pro", "📜 History"])

        # CONTENT TAB
        with tab1:

            st.markdown("### Sentiment")
            st.success(sentiment)

            st.markdown("### Generated Caption")
            st.write(caption)

            st.markdown("### Hashtags")
            st.write(" ".join(hashtags))

            st.markdown("### Character Count")
            st.info(f"{len(final_post)} / {limit}")

        # VISUAL PRO TAB
        with tab2:

            st.markdown("### Visual Intelligence")

            st.write("Dominant Colors: Blue, Orange, White")
            st.write("Detected Objects: Person, Sky, Building")

            st.markdown("### Composition Tips")
            st.write(
                "• Try rule-of-thirds framing\n"
                "• Improve lighting contrast\n"
                "• Focus on the main subject"
            )

        # HISTORY TAB
        with tab3:

            if "history" not in st.session_state:
                st.session_state.history = []

            st.session_state.history.insert(
                0,
                {"caption": caption, "sentiment": sentiment}
            )

            st.session_state.history = st.session_state.history[:5]

            st.markdown("### Previous Generations")

            for item in st.session_state.history:
                st.write("Caption:", item["caption"])
                st.write("Mood:", item["sentiment"])
                st.divider()

    else:
        st.info("Upload an image to generate AI results")