# Agentic-AI-Argumentation-Engine
# 

Agentic AI Debate Arena is a multi-agent AI system where autonomous AI agents debate each other on a given topic.

Instead of a single model generating answers, the system orchestrates multiple specialized AI agents that perform different roles in a structured debate.

Each agent has a specific responsibility such as generating arguments, responding to opponents, and judging the final debate.

This project demonstrates the concept of **Agentic AI systems**, where multiple intelligent agents collaborate and compete to produce complex reasoning.

---

## 🚀 Key Features

- Multi-agent AI debate system
- Role-based AI agents (Pro, Con, Judge)
- Structured multi-round debates
- Rebuttal and counter-argument stages
- AI judge evaluation with scoring
- Turn-based AI conversation simulation
- ChatGPT-style typing animation
- Interactive web interface

---

## 🧠 Agent Architecture

The system is designed using an **agent workflow graph** where each agent performs a specific task.

User Topic
↓
PRO Agent (Argument Generator)
↓
CON Agent (Counter Argument Agent)
↓
PRO Rebuttal Agent
↓
CON Rebuttal Agent
↓
PRO Closing Agent
↓
CON Closing Agent
↓
Judge Agent


Each agent receives the state of the debate and produces the next response.

This architecture demonstrates **agent collaboration and competition** within a controlled reasoning pipeline.

---

## ⚙️ Technologies Used

- Python
- Flask
- LangGraph
- Groq API
- HTML
- CSS
- JavaScript

LangGraph is used to coordinate the multi-agent workflow and manage the debate state.

---

## 📂 Project Structure
Agentic-AI-Debate-Arena
│
├── app.py
├── debate_graph.py
│
├── templates
│ ├── index.html
│ └── result.html


---

## 🖥️ How the System Works

1. The user enters a debate topic.
2. The PRO agent generates supporting arguments.
3. The CON agent attacks those arguments.
4. Rebuttal agents respond to the opponent’s claims.
5. Final agents deliver closing statements.
6. The Judge agent evaluates both sides and declares a winner.

The debate is displayed as a **turn-based AI conversation**.

---

Enter a topic and watch the AI agents debate.

---

## 🧪 Example Topics

- Will AI replace human programmers?
- Should remote work become permanent?
- Messi vs Ronaldo
- Is social media harmful to society?

---

## 🎯 Purpose of the Project

This project demonstrates key concepts of **Agentic AI systems**:

- Multi-agent collaboration
- Role-based AI reasoning
- Structured argumentation
- Agent orchestration workflows

It can be used as a learning project for understanding **agentic architectures and AI reasoning systems**.

---

## 🔮 Future Improvements

Potential upgrades:

- Multiple AI models competing simultaneously
- Agent strategy and debate memory
- Debate leaderboard and analytics
- Real-time streaming responses
- Voice-based debates

---

## 👨‍💻 Author

Developed as an experimental project exploring **Agentic AI systems and multi-agent debate architectures**.

