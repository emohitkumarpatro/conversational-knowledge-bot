import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.agents import initialize_agent, AgentType
from langchain.schema import SystemMessage, HumanMessage, AIMessage
import json

load_dotenv()

# ---------------- LLM ----------------
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# ---------------- TOOL ----------------
wiki_tool = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
tools = [wiki_tool]

# ---------------- STREAMLIT UI ----------------
st.set_page_config(page_title="Conversational Knowledge Bot", page_icon="🤖")
st.title("🤖 Conversational Knowledge Bot")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.chat_history = []

if "memory_initialized" not in st.session_state:
    # Initialize memory with existing chat history
    st.session_state.memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        chat_memory_key="chat_history_messages"
    )
    
    # Load previous messages into memory
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            st.session_state.memory.chat_memory.add_user_message(msg["content"])
        elif msg["role"] == "assistant":
            st.session_state.memory.chat_memory.add_ai_message(msg["content"])
    
    st.session_state.memory_initialized = True

# ---------------- AGENT WITH BEHAVIOR RULES ----------------
agent_executor = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
    memory=st.session_state.memory,
    verbose=True,
    max_iterations=3,
    early_stopping_method="generate",
    agent_kwargs={
        "system_message": """
You are a conversational AI assistant with memory and access to Wikipedia.

RULES:
1. Use previous conversation context to resolve pronouns like he, she, it, they.
2. If the answer is already known from chat history, DO NOT use a tool.
3. Use Wikipedia ONLY when the information is missing.
4. Give clear and direct answers.
5. Keep your responses concise and helpful.
6. Always maintain context from the conversation history.
"""
    },
)

# Display chat messages
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).markdown(msg["content"])

user_input = st.chat_input("Ask me anything...")

if user_input:
    # Add user message to chat
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    with st.spinner("Thinking..."):
        try:
            # Get response from agent
            response = agent_executor.run(input=user_input)
            
            # Add AI response to chat
            st.chat_message("assistant").markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
            
        except Exception as e:
            error_msg = f"Sorry, I encountered an error: {str(e)}"
            st.chat_message("assistant").markdown(error_msg)
            st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Add a button to clear chat history
with st.sidebar:
    st.header("Chat Controls")
    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.session_state.memory.clear()
        st.session_state.memory_initialized = False
        st.rerun()
    
    st.header("Memory Status")
    if st.session_state.memory:
        memory_length = len(st.session_state.memory.chat_memory.messages)
        st.write(f"Messages in memory: {memory_length}")