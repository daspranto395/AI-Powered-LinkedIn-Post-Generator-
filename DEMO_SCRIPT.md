# Demo video script (2–3 minutes)

**Before recording:** Start VS Code, open this folder, and ensure the virtual environment and `.env` are configured. Hide `.env` and all API keys from the screen.

## 0:00–0:20 — Introduction
“Hi, this is my AI-Powered LinkedIn Post Generator. It takes a topic and a language, classifies the topic as Tech or General, and sends it to the matching writer agent.”

Show the architecture in README.md.

## 0:20–0:45 — Code walkthrough
Show `app.py`. Briefly point out:
- `TopicRoute` defines the two allowed categories.
- `router` classifies the topic.
- `tech_writer` and `general_writer` have separate writing instructions.
- `RunnableBranch` performs the conditional handover.

## 0:45–1:20 — Tech example
Run `python app.py`.

Enter:
- Topic: `AI in Healthcare`
- Language: `English`

Show the category, selected writer, and generated English post. Mention that the post is generated dynamically and should have 2–4 short paragraphs.

## 1:20–1:55 — General example
Run `python app.py` again.

Enter:
- Topic: `Remote Work Productivity`
- Language: `Bengali`

Show the category, selected writer, and generated Bengali post.

## 1:55–2:20 — Wrap-up
“The routing agent chooses the writer based on the topic. The selected writer receives the topic and requested language, and generates a professional LinkedIn post with a thoughtful closing question or call-to-action.”

End recording.
