import requests

# 替换成你刚复制的智谱 API Key
API_KEY = "d39624612f7846fb9210c864c55e1d8d.T02KJCXJlr91T9xV"
BASE_URL = "https://open.bigmodel.cn/api/paas/v4/chat/completions"

conversation_history = []

def chat(message):
    conversation_history.append({"role": "user", "content": message})
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "glm-4-flash",  # 免费高速模型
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
    print("GLM Chatbot 已启动! 输入 'quit' 退出。")
    while True:
        user_input = input("你: ")
        if user_input.lower() == "quit":
            print("再见!")
            break
        response = chat(user_input)
        print(f"Chatbot: {response}")