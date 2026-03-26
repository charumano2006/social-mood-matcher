# 🎯 Social Mood Matcher

## 📌 Overview
Social Mood Matcher is an AI-powered web application that analyzes user-uploaded images and generates meaningful insights such as captions, sentiment, and hashtags. The system uses deep learning models to understand visual content and convert it into human-readable text, making it useful for social media users, marketers, and content creators.

---

## 🚀 Objectives
- To automatically generate captions from images using AI
- To analyze the emotional tone (sentiment) of the generated caption
- To suggest relevant hashtags for social media engagement
- To build an interactive and user-friendly interface

---

## 🧠 How It Works
The application follows a simple pipeline:

1. **Image Upload**
   - User uploads an image through the interface

2. **Image Captioning**
   - The system uses a pre-trained AI model to generate a caption

3. **Sentiment Analysis**
   - The generated caption is analyzed to determine the mood:
     - Positive 😊
     - Negative 😡
     - Neutral 😐

4. **Hashtag Generation**
   - Keywords from the caption are extracted and converted into hashtags

---

## 🛠️ Technologies Used

### 👨‍💻 Programming Language
- Python

### 🌐 Framework
- Streamlit (for web interface)

### 🤖 AI & Machine Learning
- Hugging Face Transformers
- BLIP (Bootstrapped Language Image Pretraining) Model
- PyTorch (Deep Learning framework)

### 📦 Libraries
- transformers
- torch
- streamlit
- PIL (Python Imaging Library)

---

## 📂 Project Structure
