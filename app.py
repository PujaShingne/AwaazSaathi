
import json
from pathlib import Path

import streamlit as st
from voice_input import get_voice_input
from voice_output import speak_text

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AwaazSaathi",
    page_icon="🎙️",
    layout="wide"
)

# ---------------- LANGUAGE SETTINGS ----------------


LANGUAGES = {
    "English": {
        "welcome": "Your Voice, Your Rights",
        "tagline": "Government schemes made simple, accessible and understandable.",
        "ask": "Ask AwaazSaathi",
        "intro": "Speak in English, Marathi or Hindi to discover government schemes.",
        "voice": "Speak your question",
        "search": "Find Government Schemes",
        "search_info": "Search using a scheme name, category or your question.",
        "question": "Enter a scheme name or category",
        "find": "Find Schemes",
        "found": "scheme(s) found.",
        "no_results": "No schemes found. Please try another search.",
        "benefit": "Benefits",
        "eligibility": "Eligibility",
        "documents": "Required Documents",
        "application": "How to Apply",
        "official": "Official Website",
        "listen": "Listen to Answer"
    },
    "Marathi": {
        "welcome": "तुमचा आवाज, तुमचे अधिकार",
        "tagline": "सरकारी योजना सोप्या भाषेत, सर्वांसाठी उपलब्ध.",
        "ask": "आवाजसाथीला विचारा",
        "intro": "सरकारी योजना जाणून घेण्यासाठी मराठी, हिंदी किंवा इंग्रजीमध्ये बोला.",
        "voice": "तुमचा प्रश्न बोला",
        "search": "सरकारी योजना शोधा",
        "search_info": "योजनेचे नाव, प्रकार किंवा तुमचा प्रश्न लिहून शोधा.",
        "question": "योजनेचे नाव किंवा प्रकार लिहा",
        "find": "योजना शोधा",
        "found": "योजना सापडल्या.",
        "no_results": "कोणतीही योजना सापडली नाही. कृपया दुसरा शब्द वापरून शोधा.",
        "benefit": "फायदे",
        "eligibility": "पात्रता",
        "documents": "आवश्यक कागदपत्रे",
        "application": "अर्ज कसा करावा",
        "official": "अधिकृत वेबसाइट",
        "listen": "उत्तर ऐका"
    },
    "Hindi": {
        "welcome": "आपकी आवाज़, आपके अधिकार",
        "tagline": "सरकारी योजनाएं सरल भाषा में, सभी के लिए सुलभ।",
        "ask": "आवाज़साथी से पूछें",
        "intro": "सरकारी योजनाओं को जानने के लिए हिंदी, मराठी या अंग्रेज़ी में बोलें।",
        "voice": "अपना सवाल बोलें",
        "search": "सरकारी योजनाएं खोजें",
        "search_info": "योजना का नाम, श्रेणी या अपना सवाल लिखकर खोजें।",
        "question": "योजना का नाम या श्रेणी लिखें",
        "find": "योजनाएं खोजें",
        "found": "योजनाएं मिलीं।",
        "no_results": "कोई योजना नहीं मिली। कृपया कोई दूसरा शब्द खोजें।",
        "benefit": "लाभ",
        "eligibility": "पात्रता",
        "documents": "आवश्यक दस्तावेज",
        "application": "आवेदन कैसे करें",
        "official": "आधिकारिक वेबसाइट",
        "listen": "जवाब सुनें"
    }
}


# ---------------- LOAD SCHEME DATA ----------------

DATA_FILE = Path(__file__).parent / "data" / "schemes.json"


def load_schemes():
    """Load scheme information from the local JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        st.error("Scheme database was not found.")
        return []
    except json.JSONDecodeError:
        st.error("Scheme database contains invalid JSON.")
        return []


# ---------------- SEARCH FUNCTION ----------------

def search_schemes(schemes, query):
    """Smart multilingual search for government schemes."""

    query = query.strip().lower()

    if not query:
        return []

    keyword_map = {
        # Farmers
        "शेतकरी": ["farmer", "farmers", "pm-kisan"],
        "शेतकऱ्यांसाठी": ["farmer", "farmers", "pm-kisan"],
        "किसान": ["farmer", "farmers", "pm-kisan"],
        "किसानों": ["farmer", "farmers", "pm-kisan"],
        "farmer": ["farmer", "farmers", "pm-kisan"],
        "agriculture": ["farmer", "farmers"],

        # Women
        "महिला": ["women", "woman", "ujjwala"],
        "महिलांसाठी": ["women", "woman", "ujjwala"],
        "महिलाओं": ["women", "woman", "ujjwala"],
        "स्त्रिया": ["women", "woman", "ujjwala"],
        "women": ["women", "woman", "ujjwala"],
        "gas": ["ujjwala", "gas"],
        "गॅस": ["ujjwala", "gas"],
        "उज्ज्वला": ["ujjwala"],
        "ujjwala": ["ujjwala"],

        # PM-KISAN
        "pm kisan": ["pm-kisan", "pm kisan"],
        "pm-kisan": ["pm-kisan", "pm kisan"],
        "शेतकरी सन्मान": ["pm-kisan"],
    }

    stop_words = {
        "show", "me", "find", "search", "for",
        "the", "scheme", "schemes", "please",
        "tell", "about", "give",
        "मला", "दाखवा", "शोधा", "योजना", "साठी",
        "मुझे", "दिखाओ", "खोजो", "बताओ", "के", "लिए"
    }

    searchable_query = query

    # Replace matching Marathi/Hindi terms with English keywords.
    for word, keywords in keyword_map.items():
        if word in query:
            searchable_query += " " + " ".join(keywords)

    words = [
        word.strip(".,?!।")
        for word in searchable_query.split()
        if word.strip(".,?!।") not in stop_words
    ]

    results = []

    for scheme in schemes:
        searchable_text = " ".join([
            str(scheme.get("name", "")),
            str(scheme.get("category", "")),
            str(scheme.get("description", "")),
            str(scheme.get("benefit", "")),
        ]).lower()

        # Match any meaningful keyword.
        if any(word in searchable_text for word in words):
            if scheme not in results:
                results.append(scheme)

    return results



# ---------------- DISPLAY SCHEME ----------------


def display_scheme(scheme, labels, language):
    """Display scheme information in the selected language."""

    # Get translated information.
    translated = scheme.get("translations", {}).get(language, {})

    # Use English information if translation is unavailable.
    name = translated.get("name", scheme.get("name", "Government Scheme"))
    description = translated.get("description", scheme.get("description", ""))

    benefits = translated.get(
        "benefit",
        scheme.get("benefit", "Information unavailable.")
    )

    eligibility = translated.get(
        "eligibility",
        scheme.get("eligibility", [])
    )

    documents = translated.get(
        "documents",
        scheme.get("documents", [])
    )

    application = translated.get(
        "application",
        scheme.get("application", "Please check the official portal.")
    )

    def readable(value):
        if isinstance(value, list):
            return ", ".join(str(item) for item in value)
        return str(value)

    # Display scheme information.
    st.subheader(name)
    st.write(description)

    st.markdown(f"**{labels['benefit']}**")
    st.info(readable(benefits))

    st.markdown(f"**{labels['eligibility']}**")
    st.write(readable(eligibility))

    st.markdown(f"**{labels['documents']}**")
    st.write(readable(documents))

    st.markdown(f"**{labels['application']}**")
    st.write(application)

    official_url = scheme.get("official_url", "")
    if official_url:
        st.markdown(f"[{labels['official']}]({official_url})")

    # Prepare voice answer in the selected language.
    spoken_summary = f"""
    {name}.
    {labels['benefit']}: {readable(benefits)}.
    {labels['eligibility']}: {readable(eligibility)}.
    {labels['documents']}: {readable(documents)}.
    {labels['application']}: {application}.
    """
    
    speak_text(spoken_summary, language)


# ---------------- MAIN APPLICATION ----------------


def main():

    language = st.sidebar.selectbox(
        "Choose Language / भाषा निवडा",
        ["English", "Marathi", "Hindi"]
    )

    labels = LANGUAGES[language]

    st.markdown(f"""
        <div style="
            background: linear-gradient(120deg, #064e3b, #0f766e);
            padding: 28px;
            border-radius: 16px;
            color: white;
            text-align: center;
        ">
            <h1>🎙️ AwaazSaathi</h1>
            <h3>{labels["welcome"]}</h3>
            <p>{labels["tagline"]}</p>
        </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.markdown(f"""
        <div>
            <h3>🎤 {labels["ask"]}</h3>
            <p>{labels["intro"]}</p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown(f"### 🎙️ {labels['voice']}")

    voice_result = get_voice_input(language)

    voice_search_pending = False

    if voice_result:
        st.session_state["search_query"] = voice_result
        voice_search_pending = True

    st.divider()

    st.markdown(f"""
    <div style="
        background-color: #f8fafc;
        padding: 18px;
        border-radius: 12px;
        border-left: 5px solid #0f766e;
    ">
        <h3 style="color: #134e4a;">🔎 {labels["search"]}</h3>
        <p style="color: #475569;">
            {labels["search_info"]}
        </p>
    </div>
    """, unsafe_allow_html=True)

    schemes = load_schemes()

    query = st.text_input(
        labels["question"],
        placeholder="Example: Farmers, PM-KISAN, Women",
        key="search_query"
    )

    search_clicked = st.button(labels["find"], type="primary")

    if search_clicked or voice_search_pending:
        results = search_schemes(schemes, query)

        if results:
            st.success(f"✅ {len(results)} {labels['found']}")

            for scheme in results:
                translated = scheme.get("translations", {}).get(language, {})
                scheme_name = translated.get("name", scheme["name"])

                with st.expander(f"📋 {scheme_name}", expanded=True):
                    display_scheme(scheme, labels, language)

        else:
            st.warning(labels["no_results"])

    st.divider()

    st.caption(
        "AwaazSaathi | Your Voice, Your Rights | "
        "Prototype information: verify eligibility on official portals."
    )


if __name__ == "__main__":
    main()
