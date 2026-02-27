from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

# Connect to PostgreSQL
conn = psycopg2.connect(database="users_db", user="postgres", password="password", host="user-db", port="5432")
cursor = conn.cursor()

# Create table (if not exists)
cursor.execute("CREATE TABLE IF NOT EXISTS users (id SERIAL PRIMARY KEY, name TEXT, email TEXT);")
conn.commit()

@app.route('/users', methods=['GET'])
def get_users():
    cursor.execute("SELECT * FROM users;")
    users = cursor.fetchall()
    return jsonify(users)

@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    cursor.execute("INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id;", (data['name'], data['email']))
    conn.commit()
    return jsonify({"message": "User added!"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
