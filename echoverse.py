import streamlit as st
import streamlit as st
from gtts import gTTS
import os

# -------------------------------
# 1. Page Config
# -------------------------------
st.set_page_config(page_title="Original vs Rewritten Text", layout="centered")

st.title("📖 Original vs Rewritten Text")

# -------------------------------
# 2. Input Section
# -------------------------------
st.subheader("Enter Your Original Text")
original_text = st.text_area("Original Text", 
                             placeholder="Type or paste your text here...")

# -------------------------------
# 3. Rewrite Function (Simple Demo)
# -------------------------------
def rewrite_text(text):
    if not text.strip():
        return "⚠ Please enter some text to rewrite."
    # Very simple rewrite example (You can integrate AI/LLM later)
    rewritten = text.replace("storm", "wind").replace("forest", "trees") \
                    .replace("fiercely", "wildly").replace("sky", "heavens")
    return rewritten

# -------------------------------
# 4. Process Button
# -------------------------------
if st.button("Rewrite and Generate Audio"):
    if original_text.strip():
        # Generate rewritten text
        rewritten_text = rewrite_text(original_text)

        # Display results side by side
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("### 📝 Original Text")
            st.info(original_text)
        with col2:
            st.markdown("### ✍ Rewritten Text")
            st.success(rewritten_text)

        # -------------------------------
        # 5. Generate Audio (gTTS)
        # -------------------------------
        tts = gTTS(text=rewritten_text, lang="en")
        audio_file = "audiobook.mp3"
        tts.save(audio_file)

        st.subheader("🎧 Listen to Your Audiobook")
        audio_file = open(audio_file, "rb")
        st.audio(audio_file.read(), format="audio/mp3")

        # -------------------------------
        # 6. Download Option
        # -------------------------------
        st.download_button("⬇ Download MP3", 
                           data=open("audiobook.mp3", "rb"), 
                           file_name="audiobook.mp3",
                           mime="audio/mp3")
    else:
        st.warning("Please enter some text before rewriting."