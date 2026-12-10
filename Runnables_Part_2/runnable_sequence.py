from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence

load_dotenv()


prompt = PromptTemplate(
    template = 'Write a joke about on {topic}',
    input_variables=['topic']
)

#model create
model = ChatOpenAI()

#parser create

parser = StrOutputParser(),

#ab joke ko explain bhi karenge
prompt2 = PromptTemplate(
    template = 'Explain the following joke - {text}',
    input_variables=['text']
)


#chain create with help og rs saare runnable pas kr do
#isme prompt ka inpt model ko fir parser ko gya
#ab fir prompt2 ko gya fir model ko fir parser ko gyaya

#this is how runnable sequence works
chain = RunnableSequence(prompt, model ,parser, prompt2, model, parser )

#chain invoke
print(chain.invoke({'topic':'AI'}))
