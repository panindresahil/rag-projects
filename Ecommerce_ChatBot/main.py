import streamlit as st
from router import router
from data_ingestion.vector_db import ingest_faq_data, RESOURCES_DIR
from faq import faq_chain
from sql import sql_chain

st.title("E-Commerce Chatbot")
sub_header = st.empty()

for status in ingest_faq_data(RESOURCES_DIR / "faq_data.csv"):
    print(status)

def ask_query(question):
    route = router(question).name
    if route == "faq":
        return faq_chain(question)
    elif route == "sql":
        return sql_chain(question)
    else:
        return f"Route: {route} not implemented"

question = st.chat_input("Write your query...")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for message in st.session_state.messages:
    with st.chat_message(message['role']):
        st.markdown(message['content'])

if question:
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.messages.append({'role': 'user', 'content': question})
            
    response = ask_query(question)
    
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({'role': 'assistant', 'content': response})
