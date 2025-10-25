from flask import Flask, jsonify, request
from blockchain_chain import Blockchain

# Створюємо Flask-додаток
app = Flask(__name__)

# Ініціалізуємо блокчейн
blockchain = Blockchain()

# Токен для базової авторизації
API_TOKEN = "mysecrettoken123"


@app.route('/')
def index():
    return "Flask Blockchain API працює! Доступні маршрути: /add_transaction, /mine_block, /chain, /validate"


@app.route('/add_transaction', methods=['POST'])
def add_transaction():
    """
    Додає нову транзакцію у пул.
    Очікує токен у заголовку Authorization та JSON із полями: sender, receiver, amount.
    """
    # Перевірка токена авторизації
    token = request.headers.get("Authorization")
    if token != API_TOKEN:
        return jsonify({'error': 'Невірний або відсутній токен авторизації.'}), 401

    # Отримуємо JSON-дані запиту
    data = request.get_json()
    required_fields = ['sender', 'receiver', 'amount']

    # Перевіряємо, чи всі поля передані
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Відсутні необхідні поля (sender, receiver, amount).'}), 400

    sender = data['sender']
    receiver = data['receiver']
    amount = data['amount']

    blockchain.add_transaction(sender, receiver, amount)
    return jsonify({'message': f'Транзакцію від {sender} до {receiver} на суму {amount} додано до пулу.'}), 201


@app.route('/mine_block', methods=['GET'])
def mine_block():
    """
    Запускає процес майнінгу блоку.
    Після успішного майнінгу новий блок додається до ланцюга.
    """
    # Перевірка: чи є транзакції в пулі
    if not blockchain.pending_transactions:
        return jsonify({'message': 'Немає транзакцій для майнінгу.'}), 400

    # Запускаємо майнінг нового блоку
    blockchain.mine_block()

    # Отримуємо останній блок
    last_block = blockchain.get_last_block()

    response = {
        'message': 'Новий блок успішно змайнено та додано до ланцюга.',
        'index': last_block.index,
        'timestamp': str(last_block.timestamp),
        'transactions': last_block.data,
        'hash': last_block.hash,
        'previous_hash': last_block.previous_hash
    }

    return jsonify(response), 200


@app.route('/chain', methods=['GET'])
def get_chain():
    """
    Повертає повну інформацію про блокчейн:
    усі блоки та транзакції, що містяться у кожному.
    """
    chain_data = []
    for block in blockchain.chain:
        block_info = {
            'index': block.index,
            'timestamp': str(block.timestamp),
            'transactions': block.data,
            'previous_hash': block.previous_hash,
            'hash': block.hash
        }
        chain_data.append(block_info)

    response = {
        'length': len(chain_data),
        'chain': chain_data
    }
    return jsonify(response), 200


@app.route('/validate', methods=['GET'])
def validate_chain():
    """
    Перевіряє цілісність ланцюга.
    """
    is_valid = blockchain.is_chain_valid()
    return jsonify({'valid': is_valid}), 200


if __name__ == '__main__':
    app.run(debug=True)
