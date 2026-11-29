# 🎙️ AwaazSaathi – Your Voice, Your Rights

AwaazSaathi is a multilingual, voice-based platform that helps people discover information about government schemes in simple language.

## 🌟 Problem

Many people find it difficult to understand government schemes because information can be complicated, difficult to access, or unavailable in their preferred language.

## 💡 Solution

AwaazSaathi makes government scheme information easier to access through voice input, text search, and audio responses.

## ✨ Features

- Voice-based search
- Supports English, Marathi and Hindi
- Text-based scheme search
- Information about scheme benefits
- Eligibility details
- Required documents
- Application guidance
- Audio answers using text-to-speech
- Official government website links

## 🛠️ Technologies Used

- Python 3.11
- Streamlit
- Streamlit Mic Recorder
- Google Text-to-Speech (gTTS)
- JSON
- Docker

## 📂 Project Structure

```text
AwaazSaathi/
├── app.py
├── voice_input.py
├── voice_output.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .gitignore
└── data/
    └── schemes.json
```

## ▶️ Run Locally

1. Clone this repository.
2. Open the project folder.
3. Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the application:

```bash
streamlit run app.py
```

## 🐳 Run with Docker

### Prerequisites

- Docker Desktop installed and running.

### Clone the Repository

```bash
git clone https://github.com/PujaShingne/AwaazSaathi.git
cd AwaazSaathi
```

### Build and Start the Application

```bash
docker compose up --build
```

Open your browser:

http://localhost:8501

### Stop the Application

```bash
docker compose down
```

## 🔐 Environment Variables and API Keys

The current Docker Compose configuration does not define any environment variables or require user-provided API keys to start the application.

An internet connection is required for gTTS audio generation.

## 🌍 Supported Languages

- English
- Marathi
- Hindi

## 🔊 Voice Technology

Voice input uses browser-based speech recognition through Streamlit Mic Recorder. Audio responses are generated using gTTS and require an internet connection.

## ⚠️ Disclaimer

AwaazSaathi is a prototype. Scheme information is provided for awareness and educational purposes. Users should verify eligibility, documents and application procedures through official government portals.

## 👩‍💻 Developed By

**Puja Shingne**

BCA Third Year | Artificial Intelligence & Machine Learning Artificial Intelligence & Machine Learning
