# 微信对话机器人主文件 - 使用itchat

import itchat
from chat_model import ChatModel
from config import BOT_NAME, MAX_MESSAGE_LENGTH

# 初始化对话模型
chat_model = ChatModel()

@itchat.msg_register(itchat.content.TEXT)
def text_reply(msg):
    """处理文本消息"""
    # 获取发送者昵称
    sender_name = msg['User']['NickName'] if 'NickName' in msg['User'] else '未知用户'
    
    # 获取消息内容
    message = msg['Text']
    
    # 打印接收到的消息
    print(f"收到来自 {sender_name} 的消息: {message}")
    
    # 限制消息长度
    if len(message) > MAX_MESSAGE_LENGTH:
        return "消息太长了，我有点跟不上呢！"
    
    # 获取回复
    try:
        reply = chat_model.get_response(message)
        print(f"回复 {sender_name}: {reply}")
        return reply
    except Exception as e:
        print(f"回复失败: {e}")
        return "抱歉，我现在有点忙，稍后再和你聊"

@itchat.msg_register([itchat.content.PICTURE, itchat.content.VOICE, itchat.content.VIDEO])
def media_reply(msg):
    """处理媒体消息"""
    return "抱歉，我目前只能处理文字消息哦！"

def login_callback():
    """登录成功后的回调函数"""
    print(f"{BOT_NAME} 登录成功！")
    # 获取自己的微信信息
    self_info = itchat.search_friends()
    if self_info:
        print(f"机器人账号信息：{self_info[0]['NickName']} ({self_info[0]['UserName']})")
        print("请使用你的个人微信添加此账号为好友，添加后即可在好友列表中找到并聊天")
    # 发送问候消息给文件传输助手
    itchat.send(f"你好！我是{BOT_NAME}，很高兴为你服务。请使用你的个人微信添加此账号为好友，添加后即可在好友列表中找到并聊天。", toUserName='filehelper')

if __name__ == "__main__":
    print(f"{BOT_NAME} 启动中...")
    print("请扫描二维码登录微信")
    
    # 登录微信，设置登录回调函数
    itchat.auto_login(hotReload=False, enableCmdQR=2, loginCallback=login_callback)
    
    print(f"{BOT_NAME} 已启动，正在监听消息...")
    
    # 运行机器人
    itchat.run()
