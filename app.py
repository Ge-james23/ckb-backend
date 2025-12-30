from flask import Flask, request, jsonify
from flask_cors import CORS
from snownlp import SnowNLP
import os

app = Flask(__name__)
# 允许所有域名访问 (解决跨域问题)
CORS(app)

@app.route('/', methods=['GET'])
def home():
    return "✅ CKB AI Backend is Running!", 200

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.json
        text = data.get('text', '')

        if not text:
            return jsonify({'error': '内容为空'}), 400

        # AI 分析逻辑
        s = SnowNLP(text)
        score = s.sentiments

        return jsonify({
            'score': score,
            'message': 'Success',
            'status': 'ok'
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # 适配 Render 云环境的端口
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)