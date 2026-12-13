from langchain_community.retrievers import WikipediaRetriever

# initialize the retriever
retriever = WikipediaRetriever(top_k_results=2, lang='en')

# define your query
query = 'the geographical history of india and pakistan from the perspective of a chinese'

# get relevant wikipedia documents
docs = retriever.invoke(query)

# print retrieved content
for i, doc in enumerate(docs):
    print(f"\n========Result({i+1})=======")
    print(f"Content: \n{doc.page_content}....")  # truncate for display


#isntall python -m pip install langchain-community wikipedia
#earch krek alata hai wikipedia ke api se
