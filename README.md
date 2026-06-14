# Jarvis - AI Voice Assistant

Jarvis is a desktop-based AI Voice Assistant designed to execute various tasks on your Windows machine using voice commands or text input. It features a modern graphical user interface (GUI), speech recognition, text-to-speech feedback, and a custom Machine Learning intent classification model.

## Features

- **Voice Command Processing**: Convert spoken words to text using Speech Recognition.
- **Text-to-Speech**: Jarvis speaks out its responses and confirmations.
- **Application Launcher**: Open popular Windows applications like Chrome, Notepad, Calculator, VS Code, and more.
- **Web Integration**: Open websites (Google, YouTube, Wikipedia) and perform web searches.
- **System Control**: Shutdown, restart, lock, put to sleep, or logout from your PC (requires explicit confirmation for safety).
- **Date & Time Info**: Get the current date and time.
- **Custom Intent Classification**: Uses a trained Machine Learning model (Support Vector Machine with TF-IDF) to accurately classify commands that are not hardcoded.
- **Continuous Listening Mode**: A push-to-talk GUI button that toggles continuous listening.
- **Interactive GUI**: A beautiful desktop interface built with Tkinter featuring an activity timeline, status updates, and a pulsating visual orb.

## Prerequisites

- **OS**: Windows 10/11 (due to Windows-specific commands and app paths).
- **Python**: Python 3.7 or higher (Make sure Python is added to your PATH).

You will need several Python libraries installed. A `requirements.txt` file is provided for easy installation.

*Note: For the microphone to work, `PyAudio` is required. If `pip install pyaudio` fails on Windows (which is common), you can install it using:*
```cmd
pip install pipwin
pipwin install pyaudio
```

## Project Structure

```text
E:\AI_Voice_Assistant_Backup\
├── main.py                     # CLI entry point for the assistant
├── gui.py                      # Desktop GUI application
├── config/
│   └── settings.py             # Global configurations, file paths, and settings
├── actions/
│   ├── app_launcher.py         # Handles opening apps and websites
│   ├── datetime_handler.py     # Date and time retrieval logic
│   ├── system_control.py       # Windows shutdown, lock, restart, etc.
│   └── web_search.py           # Handles search queries (e.g., Google, YouTube)
├── speech/
│   ├── speech_to_text.py       # Microphone listening and STT processing
│   └── text_to_speech.py       # Engine for Jarvis to speak responses
├── nlp/
│   ├── train_model.py          # Script to train the ML intent classifier
│   ├── predict_intent.py       # Module that loads the model and predicts user intent
│   ├── preprocess.py           # Text preprocessing logic (lemmatization, stopwords)
│   └── model.pkl               # Compiled Machine Learning model
├── data/
│   └── training_data.csv       # Training dataset of commands mapped to intents
└── utils/
    └── logger.py               # Logs user commands to a file
```

## Installation & Setup

### 1. Install Dependencies
Open your terminal or command prompt in the project root folder and run:
```cmd
pip install -r requirements.txt
```

### 2. Training the Model
Before running the assistant, ensure the ML model is trained with the latest data in `data/training_data.csv`:
```cmd
py nlp\train_model.py
```

### 2. Running the GUI
To launch the Desktop Graphical Interface:
```cmd
py gui.py
```
- Click the **Listen** button to activate the microphone.
- Alternatively, type commands directly into the bottom command bar and press Enter.

### 3. Running the CLI
If you prefer a command-line interface without the GUI:
```cmd
py main.py
```

## Customization

- **Modify Training Data**: Add new command variations and map them to existing or new intents in `data/training_data.csv`. Remember to retrain the model after saving!
- **Change Application Paths**: Update `SUPPORTED_APPS` or `POPULAR_WINDOWS_APPS` in `actions/app_launcher.py` if your software is installed in a non-standard directory.
- **Adjust Voice Settings**: Tweak `VOICE_RATE`, `VOICE_VOLUME`, or `VOICE_ID` in `config/settings.py` to change how Jarvis sounds.