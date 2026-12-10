from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda,RunnableBranch

load_dotenv()


prompt1 = PromptTemplate(
    template = 'Write a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Summarize the following text in under 100 words \n {text}',
    input_variables=['text']
)

model = ChatGroq(model="openai/gpt-oss-20b")

parser =StrOutputParser()

#sequenital chain
report_gen_chain = prompt1 | model | parser  #RunnableSequence(prompt1, model, parser), | ,
#pipe operator krke bhi use kree skte hai runable sequence ko

#branch chain
branch_chain = RunnableBranch(
    (lambda x : len(x.split())>200, RunnableSequence(prompt2, model, parser) ),
    RunnablePassthrough()#direct nhi hua toh print
)

final_chain = RunnableSequence(report_gen_chain, branch_chain)

result = final_chain.invoke({'topic':'Russia vs Ukraine'})

print(result)
print("\nFinal output words:", len(result.split()))