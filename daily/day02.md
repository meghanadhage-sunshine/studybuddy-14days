# Day 02: First LLM API Call

Date: 22 December 2026

Challenge: 14 Days of AI Agents

## 1. Objective

Set up a Python development environment,
connect to Groq using LangChain,
and perform the first LLM API call.

## 2. Tools Used

- Python
- VS Code
- LangChain
- Groq API
- python-dotenv
- GitHub

## 3. Environment Setup

Created a Python virtual environment.

Installed:
- langchain
- langchain-groq
- python-dotenv

Configured GROQ_API_KEY using .env.

## 4. First LLM Call

Model:
openai/gpt-oss-20b

System Message:
You are a patient teacher for absolute beginners.

Human Message:
Explain what an LLM is in 3 short lines.

Response:

1. **LLM** = Large Language Model – a computer program that learns from huge amounts of text.  
2. It can read a prompt and then write or answer in natural, human‑like language.  
3. Think of it as a very smart, text‑based helper that can chat, explain, and create.

## 5. System Prompt Experiment

### Patient Teacher

Response:

1. An LLM (Large Language Model) is a computer program that learns patterns in text from huge amounts of data.  
2. It can then generate new sentences, answer questions, or help write things that sound natural.  
3. Think of it as a very smart, text‑reading robot that can chat, explain, and even create stories.

### Strict Examiner

Response:

1. LLM = Large Language Model, a deep neural network trained on extensive text corpora.  
2. It learns statistical patterns to predict or generate natural language.  
3. It is applied to translation, summarization, dialogue, and other NLP tasks.

### Cricket Friend

Response:

1️⃣ Think of an LLM as a giant cricket team that’s read every match commentary ever—so it knows how to predict the next play.  
2️⃣ It learns patterns from millions of sentences, just like a bowler learns a batsman’s habits from countless overs.  
3️⃣ When you ask it a question, it “fires” the best possible answer, just as a captain calls the perfect shot in the final over.

## 6. Observations

Which response was easiest to understand?

Patient Teacher

The Patient Teacher provided the easiest explanation to understand. It used simple, beginner-friendly language and described an LLM as a "smart, text-reading robot." The explanation avoided complex technical terminology, making it accessible to someone without prior AI knowledge.

Which response was most technically precise?

Strict Examiner

The Strict Examiner delivered the most technically precise response. It described an LLM as a deep neural network trained on extensive text datasets and explained its ability to learn statistical patterns for language prediction and generation. It also highlighted practical NLP applications such as translation, summarization, and dialogue.

Which response was most creative?

Cricket Friend

The Cricket Friend provided the most creative and engaging explanation by connecting LLM concepts to cricket. It compared learning language patterns to a bowler studying a batsman's habits and generating responses to making decisions during a cricket match. These analogies made the technical concept more relatable and memorable.

## 7. Temperature Experiment

### Temperature 0

Response:

- An LLM is a chef who’s tried every recipe in the world.
- When you ask a question, it blends the best ingredients to cook an answer.
- The more recipes it knows, the tastier and more surprising the dish becomes.

Observation:

At temperature 0, the LLM generated a simple, concise explanation using a cooking analogy. It compared an LLM to a chef combining familiar ingredients to create new dishes.

The response followed the instruction to explain the concept in three short lines.

The model consumed 420 output tokens, including 359 reasoning tokens, and completed successfully.

### Temperature 1

Response:

Think of an LLM as a city’s memory palace, a gigantic, well-tended library where every story, fact, and conversation is stored in its streets and alleys.

When you ask a question, the palace’s librarians (the model’s internal math) quickly wander through the maze of books, pulling together the most relevant passages.

The result is a freshly written paragraph that feels like a conversation with a well-read friend, even though it’s entirely new.

Observation:

At temperature 1, the LLM generated a more imaginative explanation using a city's memory palace as an analogy.

The response was descriptive and creative, introducing concepts such as librarians, streets, alleys, and a library to illustrate language generation.

However, it was longer than the requested three short lines.

The model consumed 177 output tokens, including 69 reasoning tokens, and completed successfully.

## 8. Temperature Observations

1. Wording

At temperature 0, the response used straightforward language and a familiar cooking analogy.

At temperature 1, the response included more descriptive expressions such as "city's memory palace," "well-tended library," and "maze of books."

Observation: Temperature 1 produced more elaborate wording in this experiment.

2. Creativity

Both responses demonstrated creativity through analogies.

Temperature 0: Used a chef combining ingredients to explain how LLMs generate text.
Temperature 1: Used a fictional memory palace with librarians navigating books.

Observation: Temperature 1 produced a more imaginative and detailed analogy in this run.

3. Consistency

Temperature 0 followed the requested three-line format and provided a concise explanation.

Temperature 1 also produced three lines, but each line contained significantly more detail.

Across earlier temperature 1 executions, the model generated different analogies involving libraries, chefs, and cookbooks.

Observation: The results illustrate variation in wording and explanation style. Additional repeated runs at both temperatures would be needed to compare consistency reliably.

4. Accuracy

Both responses communicated the general idea that LLMs generate text using patterns learned during training.

However, both analogies simplify the actual process.

LLMs do not literally store every book or retrieve passages from a library. They generate text by predicting tokens based on learned statistical relationships.

Observation: Both responses were useful introductory explanations, but neither should be interpreted as a technically exact description of LLM architecture.

## 9. Key Learnings

1. Virtual environments isolate dependencies.
2. LangChain provides a standard interface to LLMs.
3. API keys must be stored securely.
4. System prompts influence model behavior.
5. Temperature influences response variation.

## 10. Completion Checklist

✅ Created virtual environment -> .venv created and activated
✅ Installed packages -> LangChain, Groq, dotenv installed
✅ Configured Groq API key -> GROQ_API_KEY loaded securely
✅ Executed first LLM call -> Model returns a response
✅ Tested three system prompts -> Three responses captured
✅ Compared temperature 0 and 1 -> Results for 0 and 1 captured
✅ Implemented get_llm() -> studybuddy/llm.py created
✅ Updated requirements.txt -> requirements.txt verified successfully
✅ Verified .gitignore -> .env excluded from Git
✅ Pushed code to GitHub -> Day 2 files committed
✅ Published LinkedIn post -> Screenshot and learning shared