from typing import Annotated, Sequence, TypedDict
from dotenv import load_dotenv
from langchain_core.messages import BaseMessage #foundational class for all message types in langgraph
from langchain_core.messages import ToolMessage #Passes data back to LLM after it calls a tool such aas the content and the response
from langchain_core.messages import SystemMessage #message for providing instructions to the LLM
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langgraph.graph.message import add_messages #A Reducer function
#Rule that controls how updates from nodes are combined with the existing state/
#Tells us how to merge new data into the current state
#w/o a reducer, updates would have replaced the existing values entirely
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode

load_dotenv()

#Annotated =  provides additional context w/o affecting the type itself
#Sequence = To automatically handle the state updates for sequences such as by adding new messages to a chat history

class AgentState(TypedDict):
    messages : Annotated[Sequence[BaseMessage], add_messages]


@tool
def add(a: int, b: int):
    """this is an addition function that adds two nos. together"""
    return a+b
@tool
def subtract(a: int, b: int):
    """this is an subtraction function that subtracts two nos. together"""
    return a-b
@tool
def multiply(a: int, b: int):
    """this is an multiplication function that multiplies two nos. together"""
    return a*b

tools = [add,subtract,multiply]

model = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    # other params...
).bind_tools(tools)

def model_call(state: AgentState) -> AgentState:
    system_prompt = SystemMessage(content="You are my AI assistant, please answer my query to the best of your ability.")
    response = model.invoke([system_prompt] + state["messages"])
    return {"messages":[response]}

def should_continue(state: AgentState):
    messages=  state['messages']
    last_message = messages[-1]
    if not last_message.tool_calls:
        return "end"
    else:
        return "continue"
    

graph = StateGraph(AgentState)
graph.add_node("our_agent",model_call)


tool_node = ToolNode(tools = tools)
graph.add_node("tools", tool_node)

graph.set_entry_point("our_agent")

graph.add_conditional_edges(
    "our_agent",
    should_continue,
    {
        "continue": "tools",
        "end": END
    },
)

graph.add_edge("tools","our_agent")

app = graph.compile()

def print_stream(stream):
    for s in stream:
        message = s["messages"][-1]
        if isinstance(message,tuple):
            print(message)
        else:
            message.pretty_print()
            
inputs = {"messages":[("user", "Add 33 + 41 then subtract 4 from it then multiply 7 and then tell me a joke")]}
print_stream(app.stream(inputs, stream_mode="values"))