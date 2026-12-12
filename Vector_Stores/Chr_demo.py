from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# create langchain doc for players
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

# list form
docs = [doc1, doc2, doc3, doc4]

# vector store
vector_store = Chroma(  # chroma obj
    embedding_function=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2"),  # kaun sa model convert karega
    persist_directory="./chroma_db",  # kis location me store karna hai
    collection_name="sample"
)

# add documents (ids fixed di hain taaki dobara run karne pe duplicate na bane)
vector_store.add_documents(docs, ids=["1", "2", "3", "4"])

# view documents
print(vector_store.get(include=["embeddings", "documents", "metadatas"]))

# search docs
print(vector_store.similarity_search(
    query="Who among these is a bowler?",
    k=1  # kitne results dikhayega
))

# search with similarity score
print(vector_store.similarity_search_with_score(
    query="Who among these is a bowler?",
    k=2
))

# meta data filtering
print(vector_store.similarity_search(
    query="Who among these is a bowler?",
    k=2,
    filter={"team": "Mumbai Indians"}
))

# update document
updated_doc1 = Document(
    page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history, and the all-time leading run scorer of the league.",
    metadata={"team": "Royal Challengers Bangalore"}
)
vector_store.update_document(document_id="1", document=updated_doc1)

# delete document
vector_store.delete(ids=["4"])

# view documents
print(vector_store.get(include=["embeddings", "documents", "metadatas"]))