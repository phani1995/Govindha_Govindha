# Named Entity Recognition (NER) for Chat Messages

This project provides a set of tools to perform Named Entity Recognition (NER) on chat messages to extract numerical amounts. It includes scripts for parsing chat logs, a core script for running inference with a Large Language Model (LLM), and a web-based application for manual data labeling.

## Features

*   **Chat Log Parser**: Parses raw chat logs into a structured CSV format.
*   **LLM-based NER**: Uses a Hugging Face transformer model to extract numerical amounts from messages.
*   **Data Labeling UI**: A Flask web application to manually label chat messages with corresponding amounts.
*   **Voice-related functionalities** (as suggested by `voice.py`).
*   **Utility functions and constants** for modularity and maintainability.

## How to Use

### 1. Installation

First, ensure you have Python 3.13 or higher installed. Then, install the required dependencies using `uv`:

```bash
pip install uv
uv pip install -r requirements.txt
```

*Note: You may need to create a `requirements.txt` file from the `pyproject.toml` dependencies if one does not exist.*

### 2. Parse Chat Logs

Place your raw chat log file at `data/_chat.txt`. Then, run the parser to generate a CSV file:

```bash
python src/parse_chat.py
```

This will create `chat_logs.csv` in the `data` directory.

### 3. Run NER Inference

To run the main NER script and extract amounts using the LLM, execute:

```bash
python src/main.py
```

The script will process `data/chat_logs.csv`, and the output will be logged to the console and/or log files.

### 4. Use the Labeling Web App

To manually label the data, navigate to the `labeling-web-app` directory and run the Flask application:

```bash
cd labeling-web-app
python app.py
```

The application will be available at `http://127.0.0.1:5000`. You can use the interface to label the amounts from the chat messages. The labeled data will be saved in `labeling-web-app/data/labeled_amounts.csv`.

## Project Structure

```
D:\Practice\Govindha_Govindha\
├───.gitignore
├───.python-version
├───constants.py
├───pyproject.toml
├───README.md
├───uv.lock
├───.cache\
├───.git\
├───.venv\
├───data\
├───labeling-web-app\
│   ├───app.py
│   ├───data\
│   └───templates\
│       └───label.html
├───logs\
└───src\
    ├───constants.py
    ├───llm_inference.py
    ├───main.py
    ├───parse_chat.py
    ├───utils.py
    └───voice.py
```


### Key Files

*   `src/main.py`: The main entry point for running the NER inference.
*   `src/parse_chat.py`: Parses the raw chat logs from `data/_chat.txt`.
*   `src/llm_inference.py`: Handles the logic for interacting with the LLM.
*   `labeling-web-app/app.py`: The Flask application for data labeling.
*   `pyproject.toml`: Defines project dependencies.
*   `constants.py`: Stores constant values used across the project.
*   `src/utils.py`: Contains utility functions.
*   `src/voice.py`: For voice-related functionalities.