from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

#嵌入模型
embedding = OllamaEmbeddings(
    model="nomic-embed-text",
    base_url="https://u565343-kyy9-17580248.bjb2.seetacloud.com:8443"
)

#向量库（知识库）
vector_store=Chroma(
    collection_name="example_collection",
    embedding_function=embedding,
    persist_directory="./chroma_langchain_db"
)

#1.相似度查询
results = vector_store.similarity_search(
    "what is the main idea of the passage?"
)

for index, results in enumerate(results):
    print(index)
    print(results.page_content[:100])

#2.带分数的相似度查询
results = vector_store.similarity_search_with_score(
    "what is the main idea of the passage?"
) 

for (doc, score) in results:  #unpacking
    print(score)
    print(doc.page_content[:100])

#3.用向量进行相似度查询
print("用向量进行相似度查询")
vector = embedding.embed_query(
    "what is the main idea of the passage?"
)

results = vector_store.similarity_search_by_vector(
    vector
) 

for index, results in enumerate(results):
    print(index)
    print(results.page_content[:100])

# 4.chain: langchain:大模型， 提示词模板，tools,output，runnable
print("用检索器进行相似度查询")
from typing import List

from langchain_core.documents import Document
from langchain_core.runnables import chain

@chain

def retriever(query: str) -> List[Document]:
    return vector_store.similarity_search(query, k=1)

results = retriever.invoke("what is the main idea of the passage?")
for index, results in enumerate(results):
    print(index)
    print(results.page_content[:100])