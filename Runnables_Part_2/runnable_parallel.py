from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel

load_dotenv()

#two runnable generate
#one gentter tweet
#another post genrate

prompt1 = PromptTemplate(
    template='Generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a Linkdn post about {topic}',
    input_variables=['topic'],
)

#model, dono kaam same model se
#model create
model = ChatGroq(model="openai/gpt-oss-20b")

#parser, string me karenge anse
parser = StrOutputParser()

#runnable paralle chain bnayenge, for m in dict 
parallel_chain = RunnableParallel({
    'tweet':RunnableSequence(prompt1,model, parser),
    'linkdn':RunnableSequence(prompt2, model, parser)

})
#yha se dono string milegei, in form dict 

result =parallel_chain.invoke({'topic':'AI'})

# print(result)
# or like this, asie bhi kar skte hai
print(result['tweet'])
print(result['linkdn'])