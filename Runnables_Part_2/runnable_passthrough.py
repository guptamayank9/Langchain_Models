from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough

load_dotenv()


# passthrough = RunnablePassthrough()

# print(passthrough.invoke({'name','mayank'}))

prompt = PromptTemplate(
    template = 'Write a joke about on {topic}',
    input_variables=['topic']
)

#model create
model = ChatGroq(model="openai/gpt-oss-20b")

#parser create

parser = StrOutputParser()

#ab joke ko explain bhi karenge
prompt2 = PromptTemplate(
    template = 'Explain the following joke - {text}',
    input_variables=['text']
)


joke_gen_chain = RunnableSequence(prompt, model, parser)

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'explanation':RunnableSequence(prompt2, model, parser)
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

print(final_chain.invoke({'topic':'cricket'}))