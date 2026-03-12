from langchain.agents import create_agent

from dotenv import load_dotenv
load_dotenv()

agent = create_agent(
    model="deepseek:deepseek-chat"
)

# print(agent)
#langgraph.graph.state.CompiledStateGraph
# Graph: nodes - edges 网状

# print(agent.nodes)
#{
# '__start__': <langgraph.pregel._read.PregelNode object at 0x0000026CA7ECE010>, 
# 'model': <langgraph.pregel._read.PregelNode object at 0x0000026CA7ECE2D0>
#}

## pregel: google 2010 发布的技术

results = agent.invoke({"messages":[{"role":"user", "content":"What is the weather in SF"}]})
print(results)
#{'messages': [
# HumanMessage(content='What is the weather in SF', additional_kwargs={}, response_metadata={}, id='ee12f384-3c3f-406f-89c4-4d82c8b37661'), 
# AIMessage(content='I can\'t access real-time data, but you can check the current weather in San Francisco by:\n\n1. **Weather websites/apps:** Try Weather.com, AccuWeather, or your phone\'s weather app.\n2. **Search:** Type "weather San Francisco" into Google or another search engine for an instant forecast.\n3. **Voice assistant:** Ask Siri, Google Assistant, or Alexa.\n\nWould you like help with anything else, like typical SF weather patterns or what to pack for a trip?', additional_kwargs={'refusal': None}, response_metadata={'token_usage': {'completion_tokens': 102, 'prompt_tokens': 10, 'total_tokens': 112, 'completion_tokens_details': None, 'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 0}, 'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 10}, 'model_provider': 'deepseek', 'model_name': 'deepseek-chat', 'system_fingerprint': 'fp_eaab8d114b_prod0820_fp8_kvcache', 'id': '5ac2f69e-da37-46a3-926e-c32412c138ba', 'finish_reason': 'stop', 'logprobs': None}, id='lc_run--019bde78-6fa4-77d1-ab6c-45d24b15bb39-0', tool_calls=[], invalid_tool_calls=[], usage_metadata={'input_tokens': 10, 'output_tokens': 102, 'total_tokens': 112, 'input_token_details': {'cache_read': 0}, 'output_token_details': {}})]}

messages = results["messages"]
print(f"历史消息：{len(messages)} 条")
for message in messages:
    message.pretty_print()