from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from langchain_classic.retrievers.contextual_compression import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import LLMChainExtractor
from langchain_core.documents import Document
from dotenv import load_dotenv

load_dotenv()

# Documents: har doc mein relevant aur irrelevant, dono tarah ki lines mili hui hain
docs = [
    Document(page_content=(
        """The Grand Canyon is one of the most visited natural wonders in the world.
        Photosynthesis is the process by which green plants convert sunlight into energy.
        Millions of tourists travel to see it every year. The rocks date back millions of years."""
    ), metadata={"source": "Doc1"}),

    Document(page_content=(
        """In medieval Europe, castles were built primarily for defense.
        The chlorophyll in plant cells captures sunlight during photosynthesis.
        Knights wore armor made of metal. Siege weapons were often used to breach castle walls."""
    ), metadata={"source": "Doc2"}),

    # Neeche ke docs screenshot mein nahi dikh rahe the, maine apne se likhe hain
    Document(page_content=(
        """Cricket is one of the most popular sports in India.
        During photosynthesis, plants release oxygen as a by-product.
        The IPL attracts millions of viewers around the world every season."""
    ), metadata={"source": "Doc3"}),

    Document(page_content=(
        """The Great Wall of China stretches thousands of kilometers across the country.
        Plants use chlorophyll to absorb light, which drives photosynthesis in the leaves.
        It was built over many centuries to protect against invasions."""
    ), metadata={"source": "Doc4"}),
]

# embeddings (free, local)
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# vector store + base retriever
vectorstore = FAISS.from_documents(docs, embeddings)
base_retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# LLM jo compression karega
llm = ChatGroq(model="openai/gpt-oss-20b")

# compressor: har document mein se sirf query se related hissa nikalta hai
compressor = LLMChainExtractor.from_llm(llm)


# contextual compression retriever
compression_retriever = ContextualCompressionRetriever(
    base_retriever=base_retriever,
    base_compressor=compressor
)

query = "What is photosynthesis?"

print("\n===== NORMAL RETRIEVER =====")
for i, doc in enumerate(base_retriever.invoke(query)):
    print(f"\n--- Result {i+1} ---")
    print(doc.page_content)

print("\n===== COMPRESSED RETRIEVER =====")
for i, doc in enumerate(compression_retriever.invoke(query)):
    print(f"\n--- Result {i+1} ---")
    print(doc.page_content)