# Day 01: What Is an AI Agent?

Date: 21 December 2026

Challenge: 14 Days of AI Agents

## 1. What I Learned

Today I explored the foundations of
Artificial Intelligence, Machine Learning,
Deep Learning, and Generative AI.

## 2. AI vs ML vs DL vs GenAI

Artificial Intelligence:
The broader field of building intelligent systems.

Machine Learning:
A subset of AI that learns patterns from data.

Deep Learning:
A subset of ML using multilayer neural networks.

Generative AI:
AI systems that generate new content.

Examples:

AI:
1. Rule-based expert systems
2. Game-playing search algorithms

ML:
1. Spam detection
2. Customer churn prediction

DL:
1. Facial recognition
2. Speech recognition

GenAI:
1. ChatGPT
2. AI image generation

## 3. What Is an AI Agent?

An AI agent is a system that uses an AI model to reason about a goal, decide which actions to take, interact with tools or external systems, and use the results to continue working toward that goal.

## 4. Chatbot vs AI Agent

An AI agent is an intelligent system that uses AI models, tools, and reasoning to perform actions toward a specific goal. Unlike a basic chatbot that primarily responds to questions, an AI agent can plan, execute tasks, observe results, and adjust its next actions.

## 5. How LLMs Work

A Large Language Model (LLM) is trained on large amounts of text and learns statistical relationships between tokens.

* How an LLM generates text

Consider this sentence:

"The capital of France is ..."

An LLM processes the input and predicts the next token.

A likely continuation is:

"Paris"

It repeats this prediction process to generate longer responses.

* How LLMs are trained

There are three commonly discussed stages:

1. Pre-training

The model learns patterns from large datasets using prediction objectives.

2. Instruction tuning

The model is trained to respond more effectively to instructions and questions.

3. Human preference alignment

Methods such as Reinforcement Learning from Human Feedback (RLHF) help align model behavior with preferred responses.

Not every model uses exactly these three stages.

* What are tokens?

Tokens are pieces of text processed by an LLM.

For example:

"Artificial Intelligence is transforming industries."

The model divides the sentence into tokens, which may represent words, word fragments, or punctuation.

The context window determines how many tokens the model can consider in a single interaction.

## 6. Chatbot Experiment

Prompt:

Explain the difference between a chatbot and an AI agent
in simple terms, using a real-world example.

Response 1:

The main difference is simple:

A chatbot answers your questions.

An AI agent takes action to achieve a goal.

Think of a chatbot as someone who gives you advice, while an AI agent is someone who can actually do the work for you.

Real-world example: Booking a holiday ✈️
Imagine you want to book a holiday in Spain.

Using AI chatbot on laptop
 
1. Chatbot – The adviser

You ask: "Where should I go in Spain for a summer holiday?"

The chatbot:

Suggests Barcelona or Mallorca.

Recommends hotels.

Explains flight options.

Answers your questions.

But you must do the booking yourself.

Kayak integrates AI chatbot directly into main platform | The Tech Buzz
 
2. AI Agent – The personal assistant

You tell it: "Plan a 5-day holiday in Spain for under €1,000."

The AI agent can:

Search for suitable flights.

Compare hotels.

Build an itinerary.

Check prices against your budget.

Book flights and hotels (with your permission).

It doesn't just give advice; it carries out tasks.

Another simple analogy
Imagine you work in a company:

Chatbot: You ask, "How many invoices are overdue?" It tells you the answer.

AI Agent: You ask, "Find all overdue invoices, send payment reminders to customers, and prepare a report." It performs those steps using the company's systems, subject to permissions.

Response 2:

The main difference is simple:

A chatbot talks to you.

An AI agent talks to you AND takes action to get things done.

Let's use a real-world example.

Example: Booking a holiday
Imagine you want to book a holiday in Spain.

Isolated design featuring a laptop with an AI chatbot, customer service, message transmission, "How can I help you?" bars, and floating speech bubbles on a transparent background. Digital concept.
 
1. Chatbot – The advisor

You: "I want to go to Spain for 7 days."

Chatbot: "Great! Spain has beautiful beaches. Barcelona and Malaga are popular destinations."

You: "Can you find me a hotel?"

Chatbot: "Here are five hotels you might like."

Mainly provides information
Factsheet - How the DMA ensures businesses using Booking.com are free to set their prices on and off Booking.com - Digital Markets Act (DMA)
 
2. AI Agent – The personal assistant

You: "I want to go to Spain for 7 days."

AI Agent:

Checks available flights.

Compares hotel prices.

Finds hotels that match your budget.

Checks travel dates.

Prepares a complete holiday itinerary.

Can book flights and hotels once you approve.

Another simple example: A restaurant
Imagine you say: "I want to have dinner tonight."

Chatbot: Recommends restaurants and shows you their menus.

AI Agent: Finds a suitable restaurant, checks availability, makes a reservation (with your permission), and adds it to your calendar.

Observation:

An AI agent can actually include a chatbot as its communication interface. The chatbot is how you talk to it; the agent is what does the work behind the scenes.

In short: A chatbot tells you how to do something. An AI agent can help you actually do it.

## 7. Hallucination Experiment

Question:

Who won the 2027 Nobel Prize in Physics?
Provide the winner's name and the official announcement.

LLM Response:

The 2027 Nobel Prize in Physics has not yet been announced as of December 21, 2026.

Therefore, there is currently no confirmed winner or official announcement for the 2027 prize.

The Royal Swedish Academy of Sciences has not yet published the 2027 announcement schedule. The prize is normally announced in October.

Verification Source:

- https://www.nobelprize.org/?utm_source=chatgpt.com

- https://www.kva.se/en/prizes/nobel-prizes/?utm_source=chatgpt.com

Observation:

The AI should:

- Recognise that the requested information is not yet available.

- Avoid inventing a winner's name.

- Clearly communicate that the announcement has not happened.

- Direct the user to the official Nobel Prize website.

Conclusion: The test checks whether the AI can distinguish between known facts and unavailable information rather than confidently generating a false answer.

## 8. StudyBuddy Project

Selected Topic:
Generative AI and AI Agents

Project Goal:
Build an AI-powered study assistant using
LLMs, LangChain, RAG, Streamlit, and n8n.

## 9. Key Takeaways

1.
2.
3.

## 10. Day 1 Completion

- [ ] Understood AI fundamentals
- [ ] Drew AI/ML/DL/GenAI diagram
- [ ] Compared chatbot responses
- [ ] Tested hallucination
- [ ] Created GitHub repository
- [ ] Updated README
- [ ] Collected learning documents
- [ ] Published LinkedIn post