import openai

with open("./Chat Completion Models.txt","r",encoding="utf-8") as fp:
    chatCompletions_model = fp.read()

def chat_model(messages):
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo-16k-0613",
        messages=messages
    )
    message = response.choices[0].message.content
    messages.append({"role": "assistant", "content": message})
    return message



# 定义初始消息
messages = [
    {"role": "system", "content": chatCompletions_model},
    {"role": "user", "content": "你好！"},
    {"role": "assistant", "content": "你好！我是你的智能助手，有什么我可以帮助你的，都可以向我提问。"}
]

# 多轮对话
while True:
    user_input = input("User: ")
    if user_input == "exit":
        break
    messages.append({"role": "user", "content": user_input})
    assistant_response = chat_model(messages)
    print("Assistant:", assistant_response)