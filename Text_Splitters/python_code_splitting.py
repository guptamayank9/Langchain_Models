from langchain_text_splitters import CharacterTextSplitter,RecursiveCharacterTextSplitter,Language
#sime mai pdf ko chunk kre dikhaugna ab

text = """ splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0,
)

# result = splitter.split_text(text) Python ka code hai ye , iisko spllit kareneege

chunks = splitter.split_text(text)

print(len(chunks))

print(chunks[0])"""

#most use sententce, para ke basis me ho jaata hi
splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    #kaun si lang use kar rhe hai, bahut saari lang use kr skte hia htmml, ajva
    chunk_size=1000,
    chunk_overlap=0,
   
)


chunks = splitter.split_text(text)

print(len(chunks))

print(chunks[0])