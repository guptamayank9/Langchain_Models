from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader,WebBaseLoader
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
    template ='Write the Answer following question \n {question} from the following - \n {text}',
    input_variables=['text','question']
)

#parser
parser = StrOutputParser()


url = 'https://www.geeksforgeeks.org/devops/apache-hive/'

loader = WebBaseLoader(url)


docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({'question':'What is Apche Hive in 100 words ?', 'text':docs[0].page_content})

print(result)