from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader
 #import here domt loader


loader  =DirectoryLoader(
    path='books',#this is folder name where all files pdf are
    glob="*.pdf",# means saari files le aao
    loader_cls = PyPDFLoader#kaun si class hai loader pydf hai
)
docs = loader.load()

# docs = loader.lazy_load()

# for document in docs:
#     print(document.metadata)



print(docs)
print(len(docs))#lenthd count kr skteh ho
print(docs[0].page_content)
print(docs[0].metadata)
