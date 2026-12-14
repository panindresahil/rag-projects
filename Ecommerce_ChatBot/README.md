## E-Commerce Chatbot

A chatbot that answers store FAQs and women's footwear product questions. It is built **without LangChain**, using the Groq chat API directly.

### Architecture
![Architecture diagram](resources/architecture-diagram.png)

A semantic router detects the intent of each query and sends it to one of two chains:

| Chain | Handles | How it works |
|---|---|---|
| `faq_chain` | Returns, payments, refunds, tracking | Retrieves the 2 closest FAQs from ChromaDB, then the LLM answers from them |
| `sql_chain` | Product search by brand, price, rating, discount | The LLM writes a MySQL query, the query runs, then the LLM formats the result |

### Demo
<img src="resources/image.png" alt="Chatbot screenshot" width="450">

### Tech Stack
- **UI:** Streamlit
- **LLM:** Groq API (model set by `GROQ_MODEL`)
- **Intent routing:** semantic-router with `sentence-transformers/all-MiniLM-L6-v2`
- **Vector store:** ChromaDB
- **Database:** MySQL

### Key Files
| File | Purpose |
|---|---|
| `main.py` | Streamlit app |
| `router.py` | Intent routes |
| `faq.py` | FAQ retrieval and answering |
| `sql.py` | Text-to-SQL and answer formatting |
| `data_ingestion/` | ChromaDB ingestion and MySQL query execution |

### Database
Table `product`: `index`, `product_link`, `title`, `brand`, `price`, `discount` (0.5 = 50%), `avg_rating`, `total_ratings`.

### Setup
From this project's folder:
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Create a `.env` file (never commit it):
```
GROQ_API_KEY=your_key_here
GROQ_MODEL=your_model_name
# Add your MySQL connection settings used in data_ingestion/mysql_db.py
```

Load the product data into your MySQL `product` table. FAQ data is ingested automatically when the app starts.

### Run
```bash
streamlit run main.py
```

### Example Questions
- What payment methods are accepted?
- What should I do if I receive a damaged product?
- Give me the top 3 Nike shoes under Rs. 5000

### Security Note
The app runs LLM-generated SQL. Connect with a MySQL user that has only `SELECT` access.