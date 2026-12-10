from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.runnables import RunnableSequence,RunnableParallel,RunnablePassthrough,RunnableLambda

load_dotenv()


#func crate that count words

def word_counter(text):
    return len(text.split())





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

#joke_generetate wla chain
joke_gen_chain = RunnableSequence(prompt,model,parser)

#parallel chain that genrate the owrd count,sath me joke print krega passtrhough se

parallel_chain = RunnableParallel({
    'joke':RunnablePassthrough(),
    'word_count':RunnableLambda(word_counter)# or (lambda X: len(x.split())) ye direct bhj skte ho
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)


result = final_chain.invoke({'topic':'AI'})

final_result= """{} \n word count - {}""".format(result['joke'], result['word_count'])

print(final_result)
