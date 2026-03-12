## 消息列表的内存管理 优点：方便；不用安装额外的工具 缺点：一旦程序运行结束，Memery丢失，无法实现消息的持久化
## 通过 congig 实现多会话管理

from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from dotenv import load_dotenv
load_dotenv()

checkpointer = InMemorySaver()

agent = create_agent(
    model="deepseek:deepseek-chat",
    checkpointer=checkpointer
)

config = {"configurable":{"thread_id":"1"}}

# 第一轮问答
# 问
results = agent.invoke(
    {"messages":[{"role":"user", "content":"来一首宋词"}]},
    config=config
)

# 答
messages = results["messages"]
print(f"历史消息：{len(messages)} 条")
for message in messages:
    message.pretty_print()


# 第二轮问答
# 问
results = agent.invoke(
    {"messages":[{"role":"user", "content":"再来"}]},
    config=config
)

# 答
messages = results["messages"]
print(f"历史消息：{len(messages)} 条")
for message in messages:
    message.pretty_print()