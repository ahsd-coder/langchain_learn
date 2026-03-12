from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()


def get_weather(city: str) -> str:
    """
    get_weather 的 Docstring
    
    :param city: 说明
    :type city: str
    :return: 说明
    :rtype: str
    """
    return f"It's alwasy sunny in {city}!"




agent = create_agent(
    model="deepseek:deepseek-chat",
    tools=[get_weather]
)


print(agent.nodes)
# {'__start__': <langgraph.pregel._read.PregelNode object at 0x0000027FB5069310>, 
#  'model': <langgraph.pregel._read.PregelNode object at 0x0000027FB5069590>, 
#  'tools': <langgraph.pregel._read.PregelNode object at 0x0000027FB5092E10>}




results = agent.invoke({"messages":[
    {"role":"user", "content":"How many people in SF"}]})


messages = results["messages"]
print(f"历史消息：{len(messages)} 条")
for message in messages:
    message.pretty_print()