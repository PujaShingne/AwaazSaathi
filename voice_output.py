
from io import BytesIO
from gtts import gTTS
import streamlit as st


def speak_text(text, language="English"):
    """Generate speech using Google Translate TTS."""

    language_codes = {
        "English": "en",
        "Marathi": "mr",
        "Hindi": "hi"
    }

    lang = language_codes.get(language, "en")

    try:
        audio_buffer = BytesIO()

        speech = gTTS(
            text=str(text),
            lang=lang,
            slow=False
        )

        speech.write_to_fp(audio_buffer)
        audio_buffer.seek(0)

        labels = {
            "English": "Listen to Answer",
            "Marathi": "उत्तर ऐका",
            "Hindi": "जवाब सुनें"
        }

        st.markdown(f"### 🔊 {labels.get(language, 'Listen to Answer')}")
        st.audio(audio_buffer, format="audio/mp3")

    except Exception as error:
        st.error(
            "Voice generation failed. Please check your internet connection."
        )
        st.write("Error:", str(error))
