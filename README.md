# MathsGPT - Text To Math Problem Solver

A Streamlit web app that solves math problems, answers logic-based questions, and searches Wikipedia for relevant information — powered by Groq's Llama 3.1 and LangChain agents.

![App Screenshot](app-screenshot.png)

## Features

- **Calculator** — Evaluates mathematical expressions using `LLMMathChain` with automatic fallback when parsing fails.
- **Reasoning** — Solves logic-based and multi-step word problems with detailed step-by-step explanations.
- **Wikipedia Search** — Looks up factual information from Wikipedia to support answers.
- **Chat History** — Maintains conversation context within a session.

## How It Works

The app uses a LangChain **Zero-Shot ReAct Agent** that decides which tool to use based on the user's question:

1. The user enters a math or logic question in the text area.
2. The agent analyzes the question and selects the appropriate tool (Calculator, Reasoning, or Wikipedia).
3. The tool processes the question and returns a response.
4. The response is displayed in the chat UI.

## Tech Stack

| Component        | Technology              |
| ---------------- | ----------------------- |
| Frontend         | Streamlit               |
| LLM              | Llama 3.1 8B (via Groq) |
| Agent Framework  | LangChain               |
| Knowledge Search | Wikipedia API           |
| Math Evaluation  | LLMMathChain + numexpr  |

## Prerequisites

- Python 3.10+
- A [Groq API key](https://console.groq.com/keys)

## Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/sothulthorn/MathsGPT.git
   cd MathsGPT
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # Linux/Mac
   .venv\Scripts\activate           # Windows
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**

   Create a `.env` file in the project root:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

   Alternatively, you can enter the API key directly in the app sidebar.

5. **Run the app**

   ```bash
   streamlit run app.py
   ```

   The app will open at `http://localhost:8501`.

## Project Structure

```
MathsGPT/
├── app.py              # Main application (Streamlit + LangChain agent)
├── requirements.txt    # Python dependencies
├── .env                # Groq API key (not committed)
├── .gitignore          # Ignores .venv/ and .env
└── README.md           # This file
```

## Usage

1. Enter your Groq API key in the sidebar.
2. Type a math or logic question in the text area (a sample question is provided by default).
3. Click **Find Answer**.
4. The agent will process your question and display the response.

### Example Questions

- "What is 245 \* 38 + 172?"
- "I have 5 bananas and 7 grapes. I eat 2 bananas and give away 3 grapes. Then I buy a dozen apples and 2 packs of blueberries. Each pack contains 25 berries. How many total pieces of fruit do I have?"
- "What is the Pythagorean theorem?"
