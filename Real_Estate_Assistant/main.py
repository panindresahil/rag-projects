import warnings
warnings.filterwarnings("ignore", message="SOCKS support in urllib3")

import streamlit as st
from rag import process_urls, generate_answer


st.title("Real Estate Research Tool")


url1 = st.sidebar.text_input("URL 1")
url2 = st.sidebar.text_input("URL 2")
url3 = st.sidebar.text_input("URL 3")

placeholder = st.empty()

process_url_button = st.sidebar.button("Process URL")

if process_url_button:
    urls = [url for url in (url1, url2, url3) if url != ""]
    if len(urls) == 0:
        placeholder.text("You must have at least one valid url")
    else:
        for status in process_urls(urls=urls):
            placeholder.text(status)

placeholder = st.empty()

query = st.text_input("Question")

if query:
    answer, source = generate_answer(query)
    st.header("Answer: ")
    st.write(answer)
    if source:
        st.subheader("Sources: ")
        st.write(source)
