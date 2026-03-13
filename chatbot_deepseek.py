import requests

API_KEY = "sk-b1b00cf834ea4462915dab4d90327a0c"  # 这里替换成你的真实 API Key
BASE_URL = "https://api.deepseek.com/v1/chat/completions"

conversation_history = []  # 维护对话历史

def chat(message):
    conversation_history.append({"role": "user", "content": message})
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "deepseek-chat",
        "messages": conversation_history,
        "temperature": 0.7
    }
    try:
        response = requests.post(BASE_URL, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        reply = result["choices"][0]["message"]["content"]
        conversation_history.append({"role": "assistant", "content": reply})
        return reply
    except Exception as e:
        return f"出错了: {str(e)}"

if __name__ == "__main__":
    print("DeepSeek Chatbot 已启动！输入 'quit' 退出。")
    while True:
        user_input = input("你: ")
        if user_input.lower() == "quit":
            print("Chatbot: 再见！")
            break
        reply = chat(user_input)
        print(f"Chatbot: {reply}")