# AI-Powered LinkedIn Post Generator

A small LangChain project that generates professional LinkedIn posts from a user-provided topic and language. A routing agent classifies the topic as `Tech` or `General`, then conditionally hands it to the corresponding writer agent.

## Features

- Topic and language are entered at runtime.
- Structured routing classification: `Tech` or `General`.
- Separate Tech Writer and General Writer agents.
- Conditional handover implemented with LangChain `RunnableBranch`.
- Posts are instructed to use 2–4 short paragraphs, a professional and engaging tone, and a thoughtful closing question or call-to-action.
- Includes English/Tech and Bengali/General demo scenarios.

## Architecture

```text
User topic + language
        |
        v
Topic Router (structured output: Tech / General)
        |
        +---- Tech ----> Tech Writer Agent ----+
        |                                       |
        +---- General -> General Writer Agent -+
                                                |
                                                v
                                      LinkedIn post output
```

The router only classifies the topic. `RunnableBranch` checks the classification and invokes one writer. The selected writer receives both the original topic and the requested language.

## Requirements

- Python 3.10 or newer
- VS Code
- An OpenAI API key with access to the model configured in `.env`

## Setup in VS Code

1. Download and extract this project folder.
2. Open the folder in VS Code (`File > Open Folder`).
3. Open the integrated terminal (`Terminal > New Terminal`).
4. Create and activate a virtual environment:

   **Windows (PowerShell):**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

6. Copy `.env.example` to `.env` and add your API key:
   - Windows PowerShell: `Copy-Item .env.example .env`
   - macOS/Linux: `cp .env.example .env`

   Edit `.env` and replace `your_api_key_here` with your key. Keep `.env` private; do not commit or share it.

7. Run:
   ```bash
   python app.py
   ```

## Demo examples

### Example 1 — Tech topic in English

Input:
```text
Topic: AI in Healthcare
Language: English
```

Expected route:
```text
Topic category: Tech
Selected agent: Tech Writer Agent
```

The post should be in English, 2–4 short paragraphs, professional and engaging, and end with a question or call-to-action.

### Example 2 — General topic in Bengali

Input:
```text
Topic: Remote Work Productivity
Language: Bengali
```

Expected route:
```text
Topic category: General
Selected agent: General Writer Agent
```

The post should be written in Bengali and follow the same format requirements.

The exact generated wording will vary between runs because the model generates the content dynamically.

## Routing logic

- **Tech**: software, AI, data, cybersecurity, hardware, and other technology-focused topics.
- **General**: leadership, productivity, career development, communication, and other non-technical topics.

The router returns a validated structured result. `RunnableBranch` selects the Tech Writer when the category is `Tech`; otherwise it selects the General Writer. Both writer prompts receive the user's language and are instructed to produce 2–4 short paragraphs with a thoughtful closing.

## Demo video (2–3 minutes)

Record your screen using OBS, Zoom recording, or the built-in screen recorder. Suggested timeline:

- **0:00–0:20** — Introduce the project and show the architecture in this README.
- **0:20–0:45** — Show `app.py`, highlighting the router, the two writer prompts, and `RunnableBranch`.
- **0:45–1:20** — Run the app with `AI in Healthcare` and `English`. Show the Tech classification, Tech Writer handover, and generated post.
- **1:20–1:55** — Run it again with `Remote Work Productivity` and `Bengali`. Show the General classification, General Writer handover, and Bengali post.
- **1:55–2:20** — Briefly explain that the language is passed to whichever writer is selected and that output is generated dynamically.

Keep your API key and `.env` file out of the recording.

## Troubleshooting

- **Missing API key:** ensure `.env` exists in the project root and contains `OPENAI_API_KEY=...`.
- **Import errors:** activate the virtual environment and run `python -m pip install -r requirements.txt`.
- **API/model errors:** verify the key, account access, and `OPENAI_MODEL` value.
- **Bengali output:** the model is prompted to write in Bengali; if it occasionally mixes languages, rerun or specify “Bengali (বাংলা)” as the language.

## Project files

```text
ai_linkedin_post_generator/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```
