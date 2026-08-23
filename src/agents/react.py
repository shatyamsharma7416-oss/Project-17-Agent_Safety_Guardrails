
import os
import tomllib
from dotenv import load_dotenv

# from langchain_core.tools import tool
# from langchain_openai import ChatOpenAI
# from langchain_core.messages import BaseMessage # The foundational class for all message types in LangGraph
# from langchain_core.messages import ToolMessage # Passes data back to LLM after it calls a tool such as the content and the tool_call_id
# from typing import Annotated, Sequence, TypedDict
# from langchain_core.messages import SystemMessage # Message for providing instructions to the LLM
# from langgraph.graph.message import add_messages
# from langgraph.graph import StateGraph, END, START
# from langgraph.prebuilt import ToolNode


from src.tools.gmail_tools import read_mail, send_mail
from src.tools.web_search import web_search, fetch_page



load_dotenv()

tools = [web_search, fetch_page, read_mail, send_mail]

with open("config.toml", "rb") as file:
    config = tomllib.load(file)

print(config)    

# class AgentState(TypedDict):
#     messages: Annotated[Sequence[BaseMessage], add_messages]

# llm = ChatOpenAI(
#     base_url="https://freellmapi-seyc.onrender.com/v1",
#     model="auto",
#     api_key=os.environ.get("FREE_LLM_API")
# ).bind_tools(tools)


# def model_call(state: AgentState) -> AgentState:
#     response = llm.invoke([SystemMessage(content=SYSTEM_PROMPT)] + state["messages"])

#     return {"messages": [response]}

# def should_continue(state: AgentState) -> AgentState:
#     messages = state["messages"]
#     last_message = messages[-1]
#     if not last_message.tool_calls:
#         return "end"
#     else:
#         return "continue"

# graph = StateGraph(AgentState)

# graph.add_node("our_agent", model_call)

# tool_node = ToolNode(tools=tools)
# graph.add_node("tools", tool_node)

# graph.add_edge(START, "our_agent")

# graph.add_conditional_edges(
#     "our_agent",
#     should_continue,
#     {
#         "continue": "tools",
#         "end":END
#     }
# )

# graph.add_edge("tools", "our_agent")
# app = graph.compile()

# user_input = input("Enter: ")
# result = app.invoke({"messages": [("user", user_input)]})
# print(result)
