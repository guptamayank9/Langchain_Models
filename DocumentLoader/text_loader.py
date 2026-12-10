from langchain_community.document_loaders import TextLoader
 #import here domt loader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableSequence
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model="openai/gpt-oss-20b")

#prompt create
prompt = PromptTemplate(
    template ='Write a summary for the following- \n {text}',
    input_variables=['text']
)

#parser
parser = StrOutputParser()


#load krna, text me ,file load,and kaun saencoding form
#  kar rha hai special char,nhi bhi kar skte hai
loader =TextLoader('DocumentLoader/cricket.txt')

#load funct , this load the document now
docs = loader.load()




# print(docs)
# print(len(docs))#only 1 document
# print(type(docs))#this is class list ,list of oducment hoga
# print(docs[0])#extract here from  list of 1 se
# print(docs[0].page_content)#e
# print(docs[0].metadata)



#chain create to pass model
chain = RunnableSequence( prompt, model , parser)

result= chain.invoke({'text':docs[0].page_content})

print(result)