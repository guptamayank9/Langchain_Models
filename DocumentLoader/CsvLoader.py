from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader,WebBaseLoader,CSVLoader
 #import here domt loader
loader = CSVLoader(file_path='Socila.csv')


docs = loader.load()

#har row ke liye alag doceumtn bnate ehai
#also use lazy loading
print(len(docs))

#ek row ka print
print(docs[0])