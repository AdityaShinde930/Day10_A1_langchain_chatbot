# =====================================================
# chatbot.py — Groq + Permanent Memory + Web Search
# Memory is saved to memory.json file
# Even after restart, bot remembers everything!
# =====================================================

# load_dotenv reads your secret key from .env file
from dotenv import load_dotenv

# os is used to read GROQ_API_KEY from .env file
import os

# json is used to save and load memory.json file
import json

# ChatGroq connects your code to Groq's free AI model
from langchain_groq import ChatGroq

# These are 3 types of messages LangChain understands
# HumanMessage = what you type
# AIMessage = what bot replies
# SystemMessage = secret instructions to the bot
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# DDGS is DuckDuckGo search — free, no API key needed
from ddgs import DDGS

# This reads your .env file — must be called first
load_dotenv()

# -------------------------------------------------------
# MEMORY FILE — all messages are saved here permanently
# This file is created automatically in your project folder
# -------------------------------------------------------
MEMORY_FILE = "memory.json"


# -------------------------------------------------------
# LOAD MEMORY FROM FILE
# This runs ONCE when chatbot starts
# It reads memory.json and loads old conversation
# -------------------------------------------------------
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
        messages = []
        for item in data:
            if item["role"] == "human":
                messages.append(HumanMessage(content=item["content"]))
            elif item["role"] == "ai":
                messages.append(AIMessage(content=item["content"]))
        print(f"[Memory loaded — {len(messages)} messages from last session]\n")
        return messages
    else:
        print("[No previous memory found — starting fresh]\n")
        return []


# -------------------------------------------------------
# SAVE MEMORY TO FILE
# This runs AFTER EVERY MESSAGE
# It writes the full chat history to memory.json
# -------------------------------------------------------
def save_memory(chat_history):
    data = []
    for msg in chat_history:
        if isinstance(msg, HumanMessage):
            data.append({"role": "human", "content": msg.content})
        elif isinstance(msg, AIMessage):
            data.append({"role": "ai", "content": msg.content})
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)


# -------------------------------------------------------
# WEB SEARCH FUNCTION
# Searches DuckDuckGo and returns top 3 results as text
# Called only when real-time info is needed
# -------------------------------------------------------
def search_web(query):
    try:
        with DDGS() as ddgs:
            results = ddgs.text(query, max_results=3)
            if results:
                output = ""
                for r in results:
                    output += f"- {r['title']}: {r['body']}\n"
                return output
            else:
                return "No results found."
    except Exception as e:
        return f"Search failed: {e}"


# -------------------------------------------------------
# DECIDE IF SEARCH IS NEEDED
# Checks if message contains real-time keywords
# If yes — search web first, then answer
# If no — answer directly from AI knowledge
# -------------------------------------------------------
def needs_search(user_input):
    realtime_keywords = [
        "today", "now", "current", "latest", "recent",
        "news", "weather", "price", "score", "live",
        "right now", "this week", "2024", "2025", "2026"
    ]
    user_lower = user_input.lower()
    return any(word in user_lower for word in realtime_keywords)


# -------------------------------------------------------
# MAIN CHAT FUNCTION
# This runs every time you send a message
# It handles memory + search + AI reply together
# -------------------------------------------------------
def chat(user_input, llm, chat_history):

    # Step 1: Save your message to memory immediately
    chat_history.append(HumanMessage(content=user_input))

    # Step 2: Check if web search is needed
    search_result = ""
    if needs_search(user_input):
        print("\n[Searching the web...]\n")
        search_result = search_web(user_input)

    # Step 3: System message — secret instructions to the bot
    # The user never sees this, but the AI always follows it
    system_msg = SystemMessage(content=
        "You are a helpful assistant. "
        "You remember everything the user has told you across all conversations. "
        "Answer clearly and honestly. "
        "If search results are provided, use them to answer."
    )

    # Step 4: Build the full message list to send to AI
    # This is how memory works:
    # We send [system instruction] + [ALL past messages] + [search results]
    # The AI reads the full history and can refer to anything said before
    if search_result:
        messages = (
            [system_msg]
            + chat_history
            + [SystemMessage(content=f"Real-time search results:\n{search_result}")]
        )
    else:
        messages = [system_msg] + chat_history

    # Step 5: Send everything to Groq and get reply
    response = llm.invoke(messages)

    # Step 6: Save bot reply to memory
    chat_history.append(AIMessage(content=response.content))

    # Step 7: Write updated memory to memory.json immediately
    save_memory(chat_history)

    return response.content


# -------------------------------------------------------
# MAIN PROGRAM
# This is the entry point — runs when you type:
# python chatbot.py
# -------------------------------------------------------
def main():
    print("=" * 45)
    print("  Groq Chatbot — Permanent Memory + Search")
    print("  'quit' = exit  |  '/clear' = reset memory")
    print("=" * 45 + "\n")

    # Check if API key is present in .env file
    if not os.getenv("GROQ_API_KEY"):
        print("ERROR: GROQ_API_KEY not found in .env file!")
        print("Make sure your .env file has: GROQ_API_KEY=your_key_here")
        return

    # Create the AI model connection
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",  # Groq's latest free model
        temperature=0.7,                   # 0=factual, 1=creative, 0.7=balanced
        groq_api_key=os.getenv("GROQ_API_KEY")
    )

    # Load old conversation from memory.json when starting
    chat_history = load_memory()

    print("Chatbot ready! Start chatting.\n")

    # Keep running until user types quit
    while True:
        user_input = input("You: ").strip()

        # Skip if user pressed Enter with no message
        if not user_input:
            continue

        # Exit the chatbot
        if user_input.lower() == "quit":
            print("Goodbye! Your memory is saved.")
            break

        # Clear memory — deletes memory.json and starts fresh
        if user_input.lower() == "/clear":
            chat_history.clear()
            if os.path.exists(MEMORY_FILE):
                os.remove(MEMORY_FILE)
            print("Bot: Memory cleared! Fresh start.\n")
            continue

        # Send message to AI and print reply
        try:
            response = chat(user_input, llm, chat_history)
            print(f"\nBot: {response}\n")
        except Exception as e:
            print(f"Error: {e}\n")


# This line means: only run main() when you directly
# execute this file with: python chatbot.py
if __name__ == "__main__":
    main()