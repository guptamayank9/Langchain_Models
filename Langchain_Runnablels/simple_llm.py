from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
#abhi mhum flashback me hai jb llm use hua krte the
#Initiliaze the llm
llms = OpenAI(model_name = 'gpt-3.5-turbo', temperature=0.7)


#creaet a prompt  template
prompt = PromptTemplate(
    input_variables = ['topic'],
    template = 'Suggest a catchy blog title about {topic}',
)

#define the input from user
topic = input('Enter a topic')

#foramt the prompt manually using PromptTempalte , prompt ko bhj rhe hai
formatted_prompt=  prompt.format(topic=topic)

#call the llm directlt
blog_title = llms.predict(formatted_prompt)

#print the output, user ko dikha rhe hai
print("Generated Blog Title: ", blog_title)