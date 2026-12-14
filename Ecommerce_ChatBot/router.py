from semantic_router import Route, RouteLayer
from semantic_router.encoders import HuggingFaceEncoder

encoder = HuggingFaceEncoder(name="sentence-transformers/all-MiniLM-L6-v2")

faq = Route(
    name='faq',
    utterances=[
        "What is the return policy of the products?",
        "Do I get discount with the HDFC credit card?",
        "How can I track my order?",
        "What payment methods are accepted?",
        "How long does it take to process a refund?",
        "What if I receive a damaged product?",
        "My item arrived defective, what should I do?",
        "Can I replace a broken or wrong item?",
        "I want to pay using Bitcoin"
    ]
)

sql = Route(
    name='sql',
    utterances=[
        "Show me Nike shoes under Rs. 3000",
        "I want Puma shoes between 1000 and 5000",
        "Which Campus shoes have a rating above 4?",
        "List Adidas shoes with more than 50% discount",
        "What are the top 5 rated shoes?",
        "Show the cheapest running shoes for women",
        "Which shoes have the highest discount?",
        "Find walking shoes under 1500",
        "Show me Red Tape sneakers",
        "What is the average price of Sparx shoes?",
        "How many Skechers shoes are available?",
    ]
)

router = RouteLayer(encoder=encoder, routes=[faq, sql])


if __name__ == "__main__":
    print(router("What should I do if I receive a damaged product?").name)
    print(router("Can you give me top 3 shoes by ratings?").name)