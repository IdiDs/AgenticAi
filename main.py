from dotenv import load_dotenv #load these variables
import os # import environment variables
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama


def main():
    load_dotenv()

    print("Hello from langchain-course!")
    print("Tracing:", os.getenv("LANGSMITH_TRACING"))
    print("LangSmith key loaded:", bool(os.getenv("LANGSMITH_API_KEY")))
    
    information="""
    Born into the wealthy Musk family in Pretoria, South Africa, Musk emigrated to Canada in 1989; he has Canadian citizenship as his mother Maye was born there. He received bachelor's degrees in 1997 from the University of Pennsylvania before moving to California, United States, to pursue business ventures. In 1995, he co-founded Zip2, a web software company. Following its sale in 1999, he co-founded X.com, an e-commerce payment system that merged with Confinity in March 2000 to form PayPal. Musk also became an American citizen in 2002."
    """
    summary_template= """
    given the information {information} about a person I want you to create:
    1. Short summary.
    2. two interesting facts about them.
    """

    summary_prompt_template= PromptTemplate(
        input_variables=["information"], template=summary_template

    )

    llm = ChatOllama(temperature=0, model="gemma3:270m")
    chain= summary_prompt_template | llm 
    response= chain.invoke(input={"information": information})
    print(response.content)



if __name__ == "__main__":
    main()

