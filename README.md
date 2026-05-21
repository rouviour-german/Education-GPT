<div align="center">

# 🎓 EduGPT
### *The AI That Teaches You — Like a Professor Who Never Gets Tired*

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![LangChain](https://img.shields.io/badge/LangChain-Powered-2C2D72?style=for-the-badge&logo=chainlink&logoColor=white)](https://langchain.com)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4-412991?style=for-the-badge&logo=openai&logoColor=white)](https://openai.com)
[![Gradio](https://img.shields.io/badge/Gradio-UI-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)](https://gradio.app)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)

> **"The best teachers don't just teach — they inspire. EduGPT does both, 24/7."**

[🚀 Quick Start](#-installation) • [📖 How It Works](#-how-it-works) • [🏗️ Architecture](#-architecture) • [🤝 Contributing](#-contributing)

</div>

---

## 🔥 The Problem

Education is broken. You pay $50,000 for a degree, and half the time your professor is reading from slides. Tutors cost $100/hour. Online courses are pre-recorded, static, and forget about your needs the moment you close the tab.

**Learning should be personal. Dynamic. Available at 3am when you're finally ready to understand that concept.**

---

## ⚡ Enter EduGPT

EduGPT is an **AI-powered personalized instructor** that:

1. 🧠 **Designs a custom syllabus** for any topic you want to learn — in seconds
2. 🤝 **Uses two collaborative AI agents** to debate, refine, and structure your learning path
3. 👨‍🏫 **Assigns a dedicated Instructor AI** that teaches you, step-by-step, following YOUR syllabus
4. 💬 **Engages in real conversation** — ask questions, go deeper, request examples
5. ♾️ **Never loses patience** — available 24/7, infinitely knowledgeable

> Built on [LangChain](https://langchain.com) + [OpenAI GPT](https://openai.com) + [CAMEL Architecture](https://github.com/camel-ai/camel)

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🗣️ **Multi-Agent Syllabus Design** | Two AI agents (Instructor + Teaching Assistant) collaborate to architect your perfect course |
| 📋 **Dynamic Syllabus Generation** | AI generates a structured, topic-specific syllabus tailored to your goals |
| 🎓 **Dedicated Instructor Agent** | A specialized agent teaches you topic-by-topic, concept-by-concept |
| ⚡ **Real-Time Streaming** | Responses stream character-by-character for a natural, human-like feel |
| 🖥️ **Beautiful Gradio UI** | Clean, simple web interface — no installation headaches for end users |
| 🌍 **Share Instantly** | One-click public URL sharing via Gradio's built-in tunneling |

---

## 🏗️ Architecture

<img src="diagram.png" width="1000" height="400" alt="EduGPT Architecture Diagram">

### How The Magic Happens

EduGPT operates in **two distinct phases**:

#### Phase 1: Syllabus Forge 🔨
```
User Input (Topic)
       ↓
Task Specifier Agent  →  Refines & Enriches the Learning Objective
       ↓
┌─────────────────────────────────────┐
│  Multi-Agent Collaborative Session  │
│  ┌──────────────┐ ┌───────────────┐ │
│  │  Instructor  │↔│   Teaching    │ │
│  │    Agent     │ │   Assistant   │ │
│  └──────────────┘ └───────────────┘ │
│     (5 rounds of dialogue)           │
└─────────────────────────────────────┘
       ↓
Summarizer Agent  →  Structured Course Syllabus
```

#### Phase 2: Teaching Loop 🎓
```
Syllabus
   ↓
Instructor Agent (GPT-4 powered)
   ↓
Topic-by-Topic Teaching
   ↔
User Q&A and Interaction
   ↓
Continuous Adaptive Instruction
```

### Core Components

| Component | Role |
|---|---|
| `DiscussAgent` | Base agent class — powers the syllabus design dialogue |
| `Task Specifier` | Refines vague user inputs into precise learning objectives |
| `Instructor Agent` | Main teacher — strictly follows the generated syllabus |
| `TeachingGPT Controller` | Orchestrates conversation history + instructor state |
| `Gradio UI` | Two-tab interface: Syllabus Builder + Live Instructor |

---

## 🚀 Installation

### Prerequisites
- Python **3.10+**
- An **OpenAI API key** ([Get one here](https://platform.openai.com/api-keys))

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/rouviour-german/Education-GPT
cd EduGPT

# 2. Create a virtual environment & install dependencies
make venv
# OR manually:
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt

# 3. Configure your API key
echo "OPENAI_API_KEY=sk-your-key-here" > .env
```

---

## 🎮 Usage

### Launch the App

```bash
python src/run.py
```

Then open the **Gradio link** printed in your terminal (e.g., `http://127.0.0.1:7860` or a public share URL).

### Step-by-Step Guide

**Step 1 — Choose Your Topic**
```
Navigate to the "Input Your Information" tab
Enter your desired topic, e.g.: "Machine Learning", "Quantum Physics", "React.js"
Click "Build the Bot!"
```

**Step 2 — Review Your Custom Syllabus**
```
Wait ~30 seconds while AI agents design your personalized curriculum
Your structured syllabus will appear in the output box
```

**Step 3 — Start Learning**
```
Switch to the "AI Instructor" tab
Your instructor is already briefed on YOUR syllabus
Start chatting — ask questions, request examples, go deeper
```

### Example Interaction

```
You: "Teach me about Neural Networks"

📋 EduGPT generates a syllabus:
  Week 1: Perceptrons and Activation Functions
  Week 2: Backpropagation and Gradient Descent
  Week 3: CNNs and RNNs
  ...

🎓 Instructor begins:
  "Welcome! Let's start with the fundamentals.
   A perceptron is the simplest unit of a neural network...
   [detailed explanation with examples]
   
   Does this make sense? Ready to move to Week 2? <END_OF_TURN>"
```

---

## 🛠️ Project Structure

```
EduGPT/
├── src/
│   ├── run.py                  # 🚀 Entry point — Gradio UI
│   ├── generating_syllabus.py  # 🧠 Multi-agent syllabus generation
│   ├── teaching_agent.py       # 🎓 Instructor agent + TeachingGPT controller
│   └── EduGPT.ipynb           # 📓 Jupyter notebook for exploration
├── requirements.txt            # 📦 Dependencies
├── setup.py                    # ⚙️  Package setup
├── Makefile                    # 🔧 Dev shortcuts (make venv, etc.)
├── diagram.png                 # 🗺️  Architecture diagram
└── .env                        # 🔑 Your API keys (not committed)
```

---

## 🤖 Tech Stack

| Technology | Purpose |
|---|---|
| **LangChain** | LLM orchestration, prompt management, chain composition |
| **OpenAI GPT** | The intelligence behind every agent |
| **CAMEL Architecture** | Multi-agent role-playing framework for syllabus design |
| **Gradio** | Web UI with real-time streaming |
| **Python 3.10+** | Core runtime |

---

## 🗺️ Roadmap

- [x] Multi-agent syllabus generation
- [x] Adaptive instructor agent
- [x] Real-time streaming responses
- [x] Gradio web interface
- [ ] 🔄 GPT-4o integration for faster responses
- [ ] 📊 Learning progress tracking dashboard
- [ ] 🎯 Quiz & assessment generation
- [ ] 💾 Session persistence (save & resume learning)
- [ ] 🌐 Multi-language support
- [ ] 📱 Mobile-friendly UI redesign

---

## 🤝 Contributing

Contributions are not just welcome — they're **essential**. EduGPT is a community project.

```bash
# Fork → Clone → Branch → Code → PR
git checkout -b feature/your-amazing-feature
git commit -m "feat: add amazing feature"
git push origin feature/your-amazing-feature
# Open a Pull Request ✨
```

Please follow our coding standards (enforced by `pre-commit` hooks and `flake8`).

---

## 📄 License

MIT License — use it, fork it, build on it. Just don't claim you invented it.

---

<div align="center">

**Built with ❤️ using LangChain + OpenAI**

*"Education is the most powerful weapon which you can use to change the world." — Nelson Mandela*

⭐ **Star this repo if EduGPT helped you learn something new!** ⭐

</div>

---

---

---

## Author & Contact

- **GitHub:** [@rouviour-german](https://github.com/rouviour-german)
- **Email:** [rouviourgermanmeetings@gmail.com](mailto:rouviourgermanmeetings@gmail.com)
- **Profile:** https://github.com/rouviour-german

