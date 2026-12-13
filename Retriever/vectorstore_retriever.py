from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

# step 1: source documents
documents = [
    Document(page_content="A bunch of scientists bring back dinosaurs and mayhem breaks loose"),
    Document(page_content="Leo DiCaprio gets lost in a dream within a dream.")
]

# step 2: initialize embedding model
embeddings_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# step 3: create chroma vector store
vector_store = Chroma.from_documents(
    documents=documents,
    embedding=embeddings_model,
    persist_directory="./chroma_db"
)

# retriever
retriever = vector_store.as_retriever(search_kwargs={"k": 2})


query = "What is Leo DiCaprio?"
results = retriever.invoke(query)


# direct vector store similarity se bhi kar sakte hain
results = vector_store.similarity_search(query, k=2)


for i, doc in enumerate(results):
    print(f"\n----Results {i+1}------")
    print(doc.page_content)


# Runnable hai: retriever ek Runnable hota hai, to chains mein seedha lag jata hai (retriever | prompt | model | parser). Aap Runnables pehle seekh chuke ho, wahi concept yahan kaam aata hai. similarity_search ek normal method hai, usse chain mein nahi jod sakte.
# Alag sources, same use: Wikipedia retriever (jo aapne pichle message mein chalaya) aur vector store retriever dono .invoke(query) se chalte hain. Vector store ke bina bhi retriever ban sakta hai.