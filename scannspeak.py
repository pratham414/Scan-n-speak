import streamlit as st
from PIL import Image
import pytesseract
from docx import Document
from gtts import gTTS
import os

# Title
st.title("🗣️ Text Reader & Speaker")

# File uploader
uploaded_file = st.file_uploader("Upload a .txt, .docx, or image file", type=["txt", "docx", "png", "jpg", "jpeg"])

text = ""

if uploaded_file:
    file_type = uploaded_file.type

    # Handle TXT
    if file_type == "text/plain":
        text = uploaded_file.read().decode("utf-8")

    # Handle DOCX
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        doc = Document(uploaded_file)
        text = "\n".join([para.text for para in doc.paragraphs])

    # Handle Image
    elif "image" in file_type:
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
        image = Image.open(uploaded_file)
        text = pytesseract.image_to_string(image)

    # Display extracted text
    st.subheader("📄 Extracted Text")
    st.text_area("Text Content", text, height=300)

    # Save text to file
    with open("extracted_text.txt", "w", encoding="utf-8") as f:
        f.write(text)

    # Convert to speech
    if st.button("🔊 Speak Text"):
        tts = gTTS(text=text, lang='en')
        tts.save("spoken_text.mp3")
        audio_file = open("spoken_text.mp3", "rb")
        st.audio(audio_file.read(), format="audio/mp3")