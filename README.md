# 🧠 Conversational Knowledge Bot

**LangChain + Tools + Memory + Streamlit**

This project implements a **Conversational AI Knowledge Bot** that can:

- 💬 Maintain **conversation memory**
- 🌍 Retrieve factual knowledge using a **Wikipedia tool**
- 🧠 Understand **contextual follow-up questions**
- 🖥️ Run as an interactive **Streamlit chat UI**

It demonstrates **tool-augmented reasoning**, **memory management**, and **agent-based orchestration** using LangChain.

---

## 🚀 Features

✅ Conversational AI with memory  
✅ Context-aware follow-up answers  
✅ Wikipedia search tool integration  
✅ Streamlit-based chat interface  
✅ Persistent session memory  
✅ Controlled tool usage logic

---

## 🏗️ System Architecture

```
User (Streamlit UI)
        │
        ▼
Chat Interface (st.chat_input)
        │
        ▼
LangChain Agent Executor
        │
        ├── 🧠 Memory (ConversationBufferMemory)
        │       • Stores chat history
        │       • Resolves pronouns & context
        │
        ├── 🤖 LLM (ChatOpenAI)
        │       • Reasoning engine
        │       • Decides whether to use tool
        │
        └── 🌍 Tool: WikipediaQueryRun
                • Fetches external knowledge
```

---

## 🔄 Conversation Flow

1. User sends a message
2. Message stored in Streamlit session state
3. Agent receives:
   - User input
   - Conversation memory
4. Agent decides:
   - Use memory if context exists
   - Use Wikipedia tool if knowledge missing
5. Response returned and stored in memory

---

## 🧠 Memory Design

We use:

```
ConversationBufferMemory(return_messages=True)
```

It stores full conversation and enables pronoun resolution.

Example:

| User                      | Bot                  |
| ------------------------- | -------------------- |
| Who is the CEO of OpenAI? | Sam Altman           |
| Where did he study?       | Refers to Sam Altman |

---

## 🛠️ Tools Used

| Tool                     | Purpose                     |
| ------------------------ | --------------------------- |
| WikipediaQueryRun        | Retrieves factual knowledge |
| ChatOpenAI               | LLM reasoning               |
| ConversationBufferMemory | Chat memory                 |
| Streamlit                | UI                          |

---

## 📦 Installation

### Clone Repo

```
git clone https://github.com/emohitkumarpatro/conversational-knowledge-bot.git
cd conversational-knowledge-bot
```

### Create Virtual Environment

```
py -3.11 -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

### Install Dependencies

```
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
OPENAI_API_KEY=your_openai_key_here
```

---

## ▶️ Run the App

```
streamlit run main.py
```

Open in browser:

```
http://localhost:8501
```

---

## 🧪 Example Conversation

```
User: Who is the CEO of OpenAI?
Bot: Sam Altman is the CEO of OpenAI.

User: Where did he study?
Bot: He studied at Stanford University.

User: What did I ask first?
Bot: You first asked about the CEO of OpenAI.
```

---

## 🎯 Key Concepts Demonstrated

- Tool-augmented LLM reasoning
- Conversational memory injection
- Agent decision-making
- Context-aware dialogue
- Streamlit chat interface

---

## 📁 Project Structure

```
├── main.py
├── requirements.txt
├── README.md
└── .env
```

---

## 🎥 Demo Video Script (Optional)

1. Introduce project
2. Show architecture
3. Run Streamlit app
4. Ask CEO → Follow-up → Memory question
5. Explain memory + tool usage

---

## ⭐ Bonus Improvements (Optional)

- Add persistent chat storage
- Add more tools
- Deploy online
- Multi-user sessions

---

## 🏆 Assignment Criteria Covered

| Requirement           | Status |
| --------------------- | ------ |
| Conversational memory | ✅     |
| Tool integration      | ✅     |
| Contextual Q&A        | ✅     |
| Streamlit UI          | ✅     |
| GitHub-ready project  | ✅     |

---

This project showcases how **LLMs, tools, and memory** combine to create intelligent conversational systems — a key pattern in modern AI applications.
