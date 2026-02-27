from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

# Connect to PostgreSQL
conn = psycopg2.connect(database="orders_db", user="postgres", password="password", host="order-db", port="5432")
cursor = conn.cursor()

# Create table (if not exists)
cursor.execute("CREATE TABLE IF NOT EXISTS orders (id SERIAL PRIMARY KEY, user_id INT, product TEXT, quantity INT);")
conn.commit()

@app.route('/orders', methods=['GET'])
def get_orders():
    cursor.execute("SELECT id, user_id, product, quantity FROM orders;")
    rows = cursor.fetchall()
    orders = [
        {"id": r[0], "user_id": r[1], "product": r[2], "quantity": r[3]}
        for r in rows
    ]
    return jsonify(orders)

###### below version of get_orders() will return User undefined….  message 
#def get_orders():
#    cursor.execute("SELECT * FROM orders;")
#   orders = cursor.fetchall()
#   return jsonify(orders)

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.json
    cursor.execute("INSERT INTO orders (user_id, product, quantity) VALUES (%s, %s, %s) RETURNING id;", 
                   (data['user_id'], data['product'], data['quantity']))
    conn.commit()
    return jsonify({"message": "Order placed!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
