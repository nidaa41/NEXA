# NEXA — AI Voice Assistant

NEXA is a Python-based AI voice assistant that combines **speech recognition, a local Large Language Model (LLM), and text-to-speech** to interact with users through natural voice commands.

NEXA uses **Ollama** to run the AI model locally, allowing the assistant to process requests without relying entirely on cloud-based AI services.

## Features

* Voice input and speech recognition
* AI-powered responses using Ollama
* Text-to-speech responses
* Wake-word based activation
* Web search and browser interaction
* Music commands
* News Reporting
* Application launching
* Voice-based computer automation

## How NEXA Works

NEXA follows a simple voice-assistant pipeline:

```text
User speaks
      ↓
Speech Recognition
      ↓
Ollama / Local LLM
      ↓
Command Processing
      ↓
Text-to-Speech
      ↓
NEXA responds
```

The assistant listens for the user's voice, converts speech into text, processes the request using a local AI model through Ollama, performs the required action, and responds using text-to-speech.

## Technologies Used

### Programming Language

* Python

### AI & Voice

* Ollama — Local LLM inference
* SpeechRecognition — Speech-to-text
* PyAudio — Microphone input
* Edge TTS — Text-to-speech

### Utilities & Automation

* Pyperclip — Clipboard operations
* Web browser automation
* Python-based system automation

## Requirements

Before running NEXA, make sure you have:

* Python installed
* Ollama installed and running
* A working microphone
* Internet connection for features that require online services

## Installation

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd NEXA
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

On Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set up Ollama

Make sure Ollama is installed and running.

Then download the model used by NEXA:

```bash
ollama pull YOUR_MODEL_NAME
```

### 6. Run NEXA

```bash
python main.py
```

## Ollama Integration

Ollama provides the local AI component of NEXA.

Instead of sending every AI request to a remote API, NEXA can communicate with an LLM running locally through Ollama.

This allows NEXA to use AI for understanding and generating responses while keeping the core AI processing on the local machine.

## Project Status

**NEXA is an ongoing personal project.**

The project is being improved through new features, performance improvements, bug fixes, and experiments with local AI.

## Future Improvements

* [ ] Improve wake-word detection
* [ ] Improve speech recognition accuracy
* [ ] Reduce response latency
* [ ] Add more voice commands
* [ ] Add more system automation
* [ ] Improve natural-language command understanding
* [ ] Add conversation memory
* [ ] Improve error handling
* [ ] Add a graphical user interface
* [ ] Add more Ollama model options

## What I Learned

Through building NEXA, I have worked with:

* Python virtual environments
* Speech recognition
* Text-to-speech systems
* Local LLMs
* Ollama
* API/client integration
* Audio input and output
* Python automation
* Error handling
* Git and GitHub
* Project organization

## Author

**Nida Sohail**

BCA Student | Developer | AI & Technology Enthusiast

---

⭐ If you find NEXA interesting, consider giving the repository a star!
