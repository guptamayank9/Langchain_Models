from langchain_text_splitters import CharacterTextSplitter,RecursiveCharacterTextSplitter
#sime mai pdf ko chunk kre dikhaugna ab

text = """ encoding='utf-8' kyun: Windows pe default encoding aksar cp1252 hoti hai, jisse Hindi ya special characters wali file pe UnicodeDecodeError aa sakta hai. utf-8 dene se ye problem nahi aati, to aapne sahi kiya.

Aage ka step: ye docs aage RecursiveCharacterTextSplitter se chhote chunks mein todte hain, phir embeddings aur vector store mein daalte hain. RAG ka ye pehla step hai (aapka RAG Chat App bhi isi flow pe bana hai)."""

#most use sententce, para ke basis me ho jaata hi
splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
)

# result = splitter.split_text(text)

chunks = splitter.split_text(text)

print(len(chunks))

print(chunks[0])