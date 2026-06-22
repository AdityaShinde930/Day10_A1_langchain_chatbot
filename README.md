# AI Chatbot with Persistent Memory and Web Search

## Overview

AI Chatbot is a command-line conversational assistant built using Groq's Llama 3.3 70B model and LangChain. The chatbot supports persistent memory, allowing it to remember previous conversations across sessions, and integrates real-time web search using DuckDuckGo for answering current events and live information queries.

## Features

* AI-powered conversational chatbot
* Persistent memory using JSON storage
* Remembers user information across sessions
* Real-time web search integration
* Automatic detection of queries requiring live information
* Memory reset functionality
* Environment variable support using `.env`
* Simple command-line interface

## Project Structure

```text
AI-Chatbot/
│
├── chatbot.py          # Main chatbot application
├── memory.json         # Stores conversation history
├── requirements.txt   # Project dependencies
├── .env               # API keys (not uploaded to GitHub)
├── .gitignore         # Ignored files and folders
└── .venv/             # Virtual environment (not uploaded)
```

## Entry Point

```bash
python chatbot.py
```

## Functions

### load_memory()

Loads previous conversation history from `memory.json`.

### save_memory()

Saves chat history to `memory.json` after every interaction.

### search_web(query)

Searches DuckDuckGo and retrieves relevant real-time information.

### needs_search(user_input)

Determines whether a user query requires a web search.

### chat(user_input, llm, chat_history)

Handles conversation flow, memory management, web search integration, and AI response generation.

### main()

Initializes the chatbot and manages user interactions.

## Technologies Used

* Python
* LangChain
* Groq API
* Llama 3.3 70B Versatile
* DuckDuckGo Search (DDGS)
* JSON
* python-dotenv

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/AI-Chatbot.git
cd AI-Chatbot
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows**

```bash
.venv\Scripts\activate
```

**Linux / macOS**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a .env File

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Running the Application

```bash
python chatbot.py
```

## Commands

| Command | Description            |
| ------- | ---------------------- |
| quit    | Exit the chatbot       |
| /clear  | Clear all saved memory |

## Example

```text
You: My name is Aditya

Bot: Hello Aditya! Nice to meet you.

You: What is my name?

Bot: Your name is Aditya.
```

## Future Improvements

* SQLite-based memory storage
* Conversation summarization
* Streamlit web interface
* Voice input and output
* Multiple memory profiles
* Advanced search triggering using AI

## Author

Aditya Shinde
