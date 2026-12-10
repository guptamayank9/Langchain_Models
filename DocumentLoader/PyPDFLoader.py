from langchain_community.document_loaders import PyPDFLoader
 #import here domt loader


loader = PyPDFLoader("DocumentLoader/Big_Data_Unit3_Hive_and_Pig_Notes.pdf")

docs = loader.lazy_load()

print(docs)
# print(len(docs))#13
print(docs[0].page_content)
print(docs[1].metadata)