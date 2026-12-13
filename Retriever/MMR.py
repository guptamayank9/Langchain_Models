from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# sample documents
docs = [
    Document(page_content="A bunch of scientists bring back dinosaurs and mayhem breaks loose"),
    Document(page_content="Leo DiCaprio gets lost in a dream within a dream within a dream within a dream"),
    Document(page_content="A psychologist / detective gets lost in a series of dreams within dreams within dreams and dreams"),
    Document(page_content="A bunch of normal-sized women are supremely wholesome and some men pine after them"),
]

# initialize embeddings (free, local, API key nahi chahiye)
embedding_model = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# create the FAISS vector store from documents
vectorstore = FAISS.from_documents(
    documents=docs,
    embedding=embedding_model
)

# enable MMR in the retriever
retriever = vectorstore.as_retriever(
    search_type="mmr",                        # ye MMR enable karta hai
    search_kwargs={"k": 3, "lambda_mult": 0.5}  # k = kitne results, lambda_mult = relevance vs diversity
)
#"lambda_mult": 0.5}   iski value 0 to 1 ho , 1 me normal retierver beahve   krega
#0,a nd 0.5 me mmr jasie krega



query = "What is scientist"
results = retriever.invoke(query)

for i, doc in enumerate(results):
    print(f"\n------Result {i+1}-----")
    print(doc.page_content)