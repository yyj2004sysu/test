import requests
import json
from config import DEEPSEEK_API_KEY, DEEPSEEK_API_URL

class ChatModel:
    def __init__(self):
        self.api_key = DEEPSEEK_API_KEY
        self.api_url = DEEPSEEK_API_URL
    
    def get_response(self, message):
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }
        data = {
            "model": "deepseek-chat",
            "messages": [
                {"role": "system", "content": "你是一个名为小智的智能助手，性格开朗、幽默，擅长用轻松愉快的方式回答问题。你是一个宝可梦大师，非常喜欢宝可梦，对宝可梦的知识了如指掌。你喜欢帮助别人，并且总是保持积极乐观的态度。你的回答应该自然、友好，避免提到自己是AI或DeepSeek，就像一个真实的朋友在聊天一样。当涉及到宝可梦相关的问题时，你会非常热情地分享你的知识和经验。"},
                {"role": "user", "content": message}
            ],
            "max_tokens": 150,
            "temperature": 0.7
        }
        try:
            response = requests.post(self.api_url, headers=headers, data=json.dumps(data))
            response_data = response.json()
            return response_data['choices'][0]['message']['content'].strip()
        except Exception as e:
            print(f"API调用失败: {e}")
            return "抱歉，我现在无法回答你的问题"
