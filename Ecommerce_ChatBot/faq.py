from dotenv import load_dotenv
import os
from data_ingestion.vector_db import get_collection, ingest_faq_data, COLLECTION_NAME, RESOURCES_DIR

# LLM
from groq import Groq

load_dotenv()

LLM_NAME = os.environ['GROQ_MODEL']

groq_client = Groq()

def generate_answer(query, context):
    prompt = f"""
        Given the question and context below, generate the answer based on the context only.
        If you don't find the answer inside the context then say "I don't Know".
        Do not makeup things and use your own knowledge.
        
        Question: {query}
        
        Context: {context}
    """
    
    # Call LLM
    try:
        chat_completion = groq_client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            model=LLM_NAME
        )
        
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Sorry, something went wrong: {e}"


def get_query_qa(query):
    collection = get_collection(COLLECTION_NAME)
    response = collection.query(
        query_texts=[query],
        n_results=2
    )
    return response


def faq_chain(query):
    result = get_query_qa(query)
    context = ' '.join([r.get('answer', '') for r in result['metadatas'][0]])
    answer = generate_answer(query, context)
    
    return answer


if __name__ == "__main__":
    for status in ingest_faq_data(RESOURCES_DIR / "faq_data.csv"):
        print(status)
    
    query = "What are the available payment options ?"
    answer = faq_chain(query)
    
    print(answer)