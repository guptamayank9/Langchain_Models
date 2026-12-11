from langchain_text_splitters import CharacterTextSplitter
#sime mai pdf ko chunk kre dikhaugna ab

from langchain_community.document_loaders import PyPDFLoader
 #import here domt loader


# text = """ encoding='utf-8' kyun: Windows pe default encoding aksar cp1252 hoti hai, jisse Hindi ya special characters wali file pe UnicodeDecodeError aa sakta hai. utf-8 dene se ye problem nahi aati, to aapne sahi kiya.

# Aage ka step: ye docs aage RecursiveCharacterTextSplitter se chhote chunks mein todte hain, phir embeddings aur vector store mein daalte hain. RAG ka ye pehla step hai (aapka RAG Chat App bhi isi flow pe bana hai)."""


loader = PyPDFLoader("Text_Splitters/Big_Data_Unit3_Hive_and_Pig_Notes.pdf")

docs = loader.load()


#splitter obj

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
    separator=''#jb 10 words ho jaye toh sperate
)

# result = splitter.split_text(text)

res = splitter.split_documents(docs)

# print(result)
#list of chunksse ek chunk nikla ke dengae
print(res[0])
print(res[0].page_content)

#text spliite and loader ko connect kre hai hum sime

# chunk overlap ==> do char ke beech me kitan overlap hoga 
#jitna badhegaoe utan overlap badhega  thats why we take ZEro
#contet loose nhi hoga do char ke beech me

#what iss good number 10to20 this is best for rag apllication