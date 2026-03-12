# from langchain_ollama import ChatOllama

# model = ChatOllama(
#     model="deepseek-r1:1.5b",
#     base_url="https://u565343-kyy9-17580248.bjb2.seetacloud.com:8443",
#     temperature=0.1
# )

#langchain1.0

from langchain.chat_models import init_chat_model

model = init_chat_model(
    model="ollama:llama3.2:3b",
    base_url="https://u565343-kyy9-17580248.bjb2.seetacloud.com:8443",
    temperature=0.1,
    timeout = 30,
    max_token = 2000
)
for chunk in  model.stream("来一段唐词"):
    print(chunk.content, end='',flush=True)