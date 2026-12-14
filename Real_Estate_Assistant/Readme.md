# RAG Projects

## 1. Chat Assistant: News Research Tool

A Retrieval-Augmented Generation (RAG) app for asking questions about news articles. Add up to 3 URLs, process them into a vector database, and get answers with source links.

![Research Tool screenshot](images/research-tool.png)

### Features
- Accepts up to 3 article URLs
- Extracts and indexes the article text in a vector database
- Answers questions using the retrieved content
- Shows the source URL for each answer

### How It Works
1. **Load:** fetch text from the URLs
2. **Split:** break the text into chunks
3. **Embed and store:** save chunk embeddings in the vector database
4. **Retrieve:** find the chunks most relevant to your question
5. **Generate:** the LLM answers from those chunks and cites the source

### Tech Stack
| Component | Tool |
|---|---|
| UI | Streamlit |
| Framework | `<LangChain>` |
| LLM | `<openai/gpt-oss-20b>` |
| Embeddings | `<all-MiniLM-L6-v2>` |
| Vector database | `<Chroma>` |

### Setup
```bash
git clone https://github.com/panindresahil/rag-projects.git
cd rag-projects/<project-folder>

python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file with your API key, and add `.env` to `.gitignore`:
```
<PROVIDER>_API_KEY=your_key_here
```

### Run
```bash
streamlit run main.py
```

### Usage
1. Paste up to 3 article URLs in the sidebar.
2. Click **Process URL** and wait for processing to finish.
3. Type your question, for example: *What happened in West Bengal?*
4. Read the answer and check the source link.

### Limitations
- Pages behind paywalls, logins or heavy JavaScript may not load correctly.
- Answers depend on the processed articles. Verify important facts at the source.