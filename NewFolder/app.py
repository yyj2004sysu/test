from flask import Flask, render_template, request, jsonify, redirect, url_for
import sys
import os

# 添加当前目录到Python路径
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils.chat_model import ChatModel
from models.note import NoteModel

app = Flask(__name__)

# 初始化模型
chat_model = ChatModel()
note_model = NoteModel()

# 访问控制中间件
@app.before_request
def restrict_access():
    # 允许本地访问和用户的IP
    allowed_ips = ['127.0.0.1', '::1', '172.29.97.72', '10.0.71.54']
    if request.remote_addr not in allowed_ips:
        return "Access denied", 403

# 主页面
@app.route('/')
def index():
    return render_template('index.html')

# 聊天页面
@app.route('/chat')
def chat():
    return render_template('chat.html')

# 处理聊天请求
@app.route('/api/chat', methods=['POST'])
def handle_chat():
    message = request.json.get('message')
    if not message:
        return jsonify({'error': 'Message is required'}), 400
    response = chat_model.get_response(message)
    return jsonify({'response': response})

# 记事本页面
@app.route('/notes')
def notes():
    notes = note_model.get_all_notes()
    return render_template('notes.html', notes=notes)

# 创建笔记
@app.route('/api/notes', methods=['POST'])
def create_note():
    title = request.json.get('title')
    content = request.json.get('content')
    if not title or not content:
        return jsonify({'error': 'Title and content are required'}), 400
    note_id = note_model.create_note(title, content)
    return jsonify({'id': note_id, 'title': title, 'content': content})

# 获取笔记
@app.route('/api/notes/<int:note_id>')
def get_note(note_id):
    note = note_model.get_note(note_id)
    if not note:
        return jsonify({'error': 'Note not found'}), 404
    return jsonify({'id': note[0], 'title': note[1], 'content': note[2]})

# 更新笔记
@app.route('/api/notes/<int:note_id>', methods=['PUT'])
def update_note(note_id):
    title = request.json.get('title')
    content = request.json.get('content')
    if not title or not content:
        return jsonify({'error': 'Title and content are required'}), 400
    note_model.update_note(note_id, title, content)
    return jsonify({'id': note_id, 'title': title, 'content': content})

# 删除笔记
@app.route('/api/notes/<int:note_id>', methods=['DELETE'])
def delete_note(note_id):
    note_model.delete_note(note_id)
    return jsonify({'success': True})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')
