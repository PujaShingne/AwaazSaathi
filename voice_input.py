
import streamlit as st
from streamlit_mic_recorder import speech_to_text


def get_voice_input(language="English"):

    language_codes = {
        "English": "en-IN",
        "Marathi": "mr-IN",
        "Hindi": "hi-IN"
    }

    selected_language = language_codes.get(
        language, "en-IN"
    )

    result = speech_to_text(
        language=selected_language,
        start_prompt="🎙️ Start Speaking",
        stop_prompt="⏹️ Stop Recording",
        just_once=True,
        key="awaaz_voice"
    )

    if result:
        st.success("Your speech was recognized!")
        st.write("**You said:**", result)

    return result
