## checkpointer: 检查点管理器，存储
## checkpoint：检查点，状态图的总体状态快照
## thread_id 管理
## 作用：记忆管理、时间旅行（time travel）、pause（human-in-the-loop）、容错

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver #checkpointer

from langchain_core.runnables import RunnableConfig
from typing import Annotated
from typing_extensions import TypedDict
from operator import add

# 表达状态： 是整个状态图的状态
class State(TypedDict):
    foo: str
    bar: Annotated[list[str], add]

def node_a(state: State):
    return {"foo":"a", "bar":["a"]}

def node_b(state: State):
    return {"foo":"a", "bar":["b"]}

# 构建状态图
workflow = StateGraph(State)
workflow.add_node(node_a)
workflow.add_node(node_b)
workflow.add_edge(START, "node_a")
workflow.add_edge("node_a", "node_b")
workflow.add_edge("node_b", END)

# 检查点管理器
checkpointer = InMemorySaver()

# 配置
config: RunnableConfig = {
    "configurable":{"thread_id":"1"}
}

# 编译
graph = workflow.compile(checkpointer=checkpointer)

# 调用
results = graph.invoke({"foo":""}, config)
print(results)
# {'foo': 'a', 'bar': ['a', 'b']}

## 状态查看
# print(graph.get_state(config))
# StateSnapshot(
# values={'foo': 'a', 'bar': ['a', 'b']}, 
# next=(), 
# config={'configurable': {'thread_id': '1', 'checkpoint_ns': '', 'checkpoint_id': '1f0fb63e-e993-6fed-8002-7a7fc162068e'}}, 
# metadata={'source': 'loop', 'step': 2, 'parents': {}}, created_at='2026-01-27T09:38:27.184023+00:00', 
# parent_config={'configurable': {'thread_id': '1', 'checkpoint_ns': '', 'checkpoint_id': '1f0fb63e-e993-6fec-8001-73002cd4b1fe'}}, 
# tasks=(), 
# interrupts=())

for chekcpoint_tuple in checkpointer.list(config):
    print()
    print(chekcpoint_tuple[2]["step"])
    print(chekcpoint_tuple[2]["source"])
    print(chekcpoint_tuple[1]["channel_values"])
# CheckpointTuple(
# config={'configurable': {'thread_id': '1', 'checkpoint_ns': '', 'checkpoint_id': '1f0fb646-4ba8-6b24-8002-af33a0859669'}}, 
# checkpoint={  'v': 4, 
#              'ts': '2026-01-27T09:41:45.373366+00:00', 
#              'id': '1f0fb646-4ba8-6b24-8002-af33a0859669', 
#              'channel_versions': {
#                   '__start__': '00000000000000000000000000000002.0.5454108310400327', 
#                   'foo': '00000000000000000000000000000004.0.03810818468159849', 
#                   'branch:to:node_a': '00000000000000000000000000000003.0.7113438442482714', 
#                   'bar': '00000000000000000000000000000004.0.03810818468159849', 
#                   'branch:to:node_b': '00000000000000000000000000000004.0.03810818468159849'
#                   }, 
#              'versions_seen': {
#                   '__input__': {}, 
#                   '__start__': {'__start__': '00000000000000000000000000000001.0.37199060184420174'}, 
#                   'node_a': {'branch:to:node_a': '00000000000000000000000000000002.0.5454108310400327'}, 
#                   'node_b': {'branch:to:node_b': '00000000000000000000000000000003.0.7113438442482714'}
#                   }, 
#               'updated_channels': ['bar', 'foo'], 
#               'channel_values': {'foo': 'a', 'bar': ['a', 'b']}
# }, 
# metadata={
#           'source': 'loop', 
#           'step': 2,  
#           'parents': {}
# }, 
# parent_config={
#           'configurable': {'thread_id': '1', 'checkpoint_ns': '', 'checkpoint_id': '1f0fb646-4ba6-6417-8001-010f2c880c51'}}, 
# pending_writes=[]
# 
# )