from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

orders = []

@app.route('/create_order', methods=['POST'])
def create_order():
    auth_token = request.headers.get('Authorization')
    if not auth_token:
        return jsonify({'message': 'Unauthorized: Missing Authorization header'}), 401

    headers = {'Authorization': auth_token}
    try:
        auth_response = requests.get('http://auth_service:5001/validate', headers=headers)
        if auth_response.status_code != 200:
            return jsonify({'message': 'Authentication failed: Invalid token'}), 403
    except requests.exceptions.RequestException:
        return jsonify({'message': 'Auth service unavailable'}), 503

    data = request.json
    if not data or 'item' not in data:
        return jsonify({'message': 'Bad Request: Missing "item" in JSON body'}), 400

    order_id = len(orders) + 1 
    orders.append({'order_id': order_id, 'item': data.get('item')})
    
    return jsonify({'message': 'Order created', 'order_id': order_id}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
