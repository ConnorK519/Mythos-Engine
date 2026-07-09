from ollama import chat
from tools.definitions import tools
from generators.npc_generator import generate_npc

AVAILABLE_TOOLS = {
    "generate_npc": generate_npc
}

# Define a system prompt
system_prompt = "You are my assistant aiding me setting up tooling for you to use."

messages = [
    {'role': 'system', 'content': system_prompt},
]

chatting = True

# Chat with a system prompt
while chatting:
    user_input = input("What do you want to say? ")
    print(user_input)
    if user_input == "bye":
        break
    user_message = {
        'role': 'user',
        'content': user_input
    }
    messages.append(user_message)
    response = chat('llama3.1', messages=messages, tools=tools)
    llm_response = response.message.content
    print(llm_response)
    llm_message = {
        'role': 'assistant',
        'content': llm_response
    }
    messages.append(llm_message)
    if response.message.tool_calls:
        for call in response.message.tool_calls:
            func_name = call.function.name
            func_args = call.function.arguments
            tool_res = AVAILABLE_TOOLS[func_name](func_args)
            print(tool_res)

