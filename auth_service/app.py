from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    if not data:
        return jsonify({'message': 'Bad Request: Missing JSON body'}), 400
        
    username = data.get('username')
    password = data.get('password')
    
    if username == 'user1' and password == 'password123':
        return jsonify({'message': 'Login successful', 'token': 'fake-jwt-token'}), 200
    
    return jsonify({'message': 'Invalid credentials'}), 401

@app.route('/validate', methods=['GET'])
def validate_token():
    auth_token = request.headers.get('Authorization')
    
    if auth_token == 'fake-jwt-token':
        return jsonify({'message': 'Token is valid'}), 200
    
    return jsonify({'message': 'Invalid token'}), 403

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
