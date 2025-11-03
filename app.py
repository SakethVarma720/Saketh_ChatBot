# import streamlit as st
# from chatbot_logic import llm
# from langchain_core.messages import HumanMessage


# st.set_page_config(page_title="Saketh's BOT", page_icon="🤖")
# st.title("👻 Saketh's BOT")

# if "message_history" not in st.session_state:
#     st.session_state['message_history'] = []

# user_input = st.chat_input("Type your message...")

# if user_input:
#     st.session_state['message_history'].append({'role':'user','content':user_input})
#     with st.chat_message('user'):
#       st.text(user_input)
    
#     response=llm.invoke({'messages':[HumanMessage(content=user_input)]})
#     ai_message = response['messages'][-1].content
#     st.session_state['message_history'].append({'role':'assistant','content':ai_message})
#     with st.chat_message('assistant'):
#       st.text(ai_message)

import streamlit as st
from chatbot_logic import llm
from langchain_core.messages import HumanMessage, AIMessage

# Page setup
st.set_page_config(page_title="Chat bot", page_icon="🤖")
st.title("👻 Saketh's BOT")

# Initialize message history
if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

# Display all previous messages
for msg in st.session_state["message_history"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Add user message
    st.session_state["message_history"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare conversation history for LLM
    messages = []
    for msg in st.session_state["message_history"]:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))

    # Get LLM response (includes context)
    response = llm.invoke(messages)

    ai_message = response.content

    # Add AI response to history
    st.session_state["message_history"].append({"role": "assistant", "content": ai_message})
    with st.chat_message("assistant"):
        st.markdown(ai_message)
