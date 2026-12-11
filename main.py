from dotenv import load_dotenv #load these variables
import os # import environment variables
from langchain_core.prompts import PromptTemplate
from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain.tools import tool
from langchain.messages import HumanMessage, AIMessage, SystemMessage
from tavily import TavilyClient
from langchain_tavily import TavilySearch


load_dotenv()
""" 
tavily= TavilyClient()
@tool
def search(query: str)-> str:
    
    Tool that searches over internet
    Args:
         query: The query to search for
    Returns:
         The search result
    
    print (f"Searching for{query}")
    return tavily.search(query=query)

llm = ChatOllama(model="qwen3:1.7b")
tools=[search]
agent = create_agent(model=llm, tools=tools)

We need to implement the function on our own using tavilly sdk
"""

llm = ChatOllama(model="qwen3:1.7b")
tools=[TavilySearch()]
agent = create_agent(model=llm, tools=tools)


def main():
    print("Hello from agent course")
    result= agent.invoke({"messages":HumanMessage(content="search for 3 job postings for ai engineer using langchain in the bay area on linkedin and list their details?")})
    
    print(result)



if __name__ == "__main__":
    main()

