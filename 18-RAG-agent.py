from langchain.agents import create_agent
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain.tools import tool

# 嵌入模型
embedding = OllamaEmbeddings(
    model="nomic-embed-text",
    base_url="https://u565343-9d95-2ebccaab.bjb2.seetacloud.com:8443"
)
# 向量库
vector_store=Chroma(
    collection_name="rag_collection",
    embedding_function=embedding,
    persist_directory="./chroma_rag_db"
)

@tool(response_format="content_and_artifact")
def retrieve_context(query: str):
    """
    retrive_context 的 Docstring
    
    :param query: 说明
    :type query: str
    Retrieve information to help answer a query
    """ 
    retrived_docs = vector_store.similarity_search(query, k=2)
    content = '\n\n'.join(
        (f"Source:{doc.metadata}\nContent:{doc.page_content}") for doc in retrived_docs 
    )
    return content, retrived_docs


from dotenv import load_dotenv
load_dotenv()

system_prompt = """
    你可以使用信息检索工具，回答用户的问题
"""

agent = create_agent(
    model="deepseek:deepseek-chat",
    tools=[retrieve_context],
    system_prompt=system_prompt
)

results = agent.invoke(
    {"messages":[{"role":"user", "content": "讲一下 3i/Atlas"}]}
)

messages = results["messages"]
print(f"历史消息: {len(messages)} 条")
for message in messages:
    message.pretty_print()

# 出现大量 AI Message 和 Tool Message 的核心原因是 Agent 的 “迭代式检索逻辑”
# 你的代码配置了 retrieve_context 工具，Agent 会自动判断 “当前检索到的信息是否足够回答问题”，如果不够就反复调用工具补充检索，直到认为信息充分才停止。