# 对话模型接口

import openai
import requests
import json
from config import MODEL_TYPE, OPENAI_API_KEY, OPENAI_MODEL, LOCAL_MODEL_URL, DEEPSEEK_API_KEY, DEEPSEEK_MODEL, DEEPSEEK_API_BASE

class ChatModel:
    def __init__(self):
        self.model_type = MODEL_TYPE
        if self.model_type == "openai":
            openai.api_key = OPENAI_API_KEY
        elif self.model_type == "deepseek":
            openai.api_key = DEEPSEEK_API_KEY
            openai.api_base = DEEPSEEK_API_BASE
    
    def get_response(self, message):
        """获取对话模型的回复"""
        if self.model_type == "openai":
            return self._get_openai_response(message)
        elif self.model_type == "deepseek":
            return self._get_deepseek_response(message)
        elif self.model_type == "local":
            return self._get_local_model_response(message)
        else:
            return "抱歉，暂不支持该模型类型"
    
    def _get_openai_response(self, message):
        """使用OpenAI API获取回复"""
        try:
            response = openai.ChatCompletion.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": "你是一个友好的微信助手，擅长日常聊天"},
                    {"role": "user", "content": message}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"OpenAI API调用失败: {e}")
            return "抱歉，我现在无法回答你的问题"
    
    def _get_deepseek_response(self, message):
        """使用DeepSeek API获取回复"""
        try:
            response = openai.ChatCompletion.create(
                model=DEEPSEEK_MODEL,
                messages=[
                    {"role": "system", "content": "你是一个友好的微信助手，擅长日常聊天"},
                    {"role": "user", "content": message}
                ],
                max_tokens=150,
                temperature=0.7
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"DeepSeek API调用失败: {e}")
            return "抱歉，我现在无法回答你的问题"
    
    def _get_local_model_response(self, message):
        """使用本地模型获取回复"""
        try:
            headers = {"Content-Type": "application/json"}
            data = {
                "model": "local-model",
                "messages": [
                    {"role": "system", "content": "你是一个友好的微信助手，擅长日常聊天"},
                    {"role": "user", "content": message}
                ],
                "max_tokens": 150
            }
            response = requests.post(LOCAL_MODEL_URL, headers=headers, data=json.dumps(data), timeout=30)
            response_data = response.json()
            return response_data['choices'][0]['message']['content'].strip()
        except Exception as e:
            print(f"本地模型调用失败: {e}")
            return "抱歉，我现在无法回答你的问题"
