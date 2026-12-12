from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# Documents (video mein text kata hua tha, isliye sentences maine poore kiye hain)
doc1 = Document(
    page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history. Known for his aggressive batting style and fitness, he has scored more runs than any other player.",
    metadata={"team": "Royal Challengers Bangalore"}
)
doc2 = Document(
    page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles. He is known for his calm leadership and elegant batting.",
    metadata={"team": "Mumbai Indians"}
)
doc3 = Document(
    page_content="MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings to multiple IPL titles. His finishing skills, wicketkeeping and match awareness are legendary.",
    metadata={"team": "Chennai Super Kings"}
)
doc4 = Document(
    page_content="Jasprit Bumrah is considered one of the best fast bowlers in T20 cricket. Playing for Mumbai Indians, he is known for his yorkers and death-over bowling.",
    metadata={"team": "Mumbai Indians"}
)

docs = [doc1, doc2, doc3, doc4]
ids = ["1", "2", "3", "4"]   # fixed ids, taaki dobara run karne pe duplicate na bane

# Embedding model (free, local)
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# Vector store
vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="./chroma_db",
    collection_name="sample",
)

# Add
vector_store.add_documents(docs, ids=ids)

# View
print("\n--- ALL DOCS ---")
data = vector_store.get(include=["documents", "metadatas"])
print(data)

# Search
print("\n--- SIMILARITY SEARCH ---")
for d in vector_store.similarity_search("Who among these is a bowler?", k=1):
    print(d.page_content)

# Search with score (score jitna KAM, utna zyada similar)
print("\n--- WITH SCORE ---")
for d, score in vector_store.similarity_search_with_score("Who among these is a bowler?", k=2):
    print(round(score, 3), "|", d.page_content[:60])

# Metadata filter
print("\n--- FILTER: Mumbai Indians ---")
for d in vector_store.similarity_search("Who among these is a bowler?", k=2, filter={"team": "Mumbai Indians"}):
    print(d.metadata, "|", d.page_content[:60])

# Update
updated_doc1 = Document(
    page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history, and the all-time leading run scorer of the league.",
    metadata={"team": "Royal Challengers Bangalore"}
)
vector_store.update_document(document_id="1", document=updated_doc1)

# Delete
vector_store.delete(ids=["4"])

# Final view
print("\n--- AFTER UPDATE + DELETE ---")
print(vector_store.get(include=["documents", "metadatas"]))