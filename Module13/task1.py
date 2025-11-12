from flask import Flask, jsonify
import mysql.connector

app = Flask(__name__)

#task1_prime
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True

@app.route('/prime_number/<int:number>', methods=['GET'])
def check_prime(number):
    return jsonify({"Number": number, "isPrime": is_prime(number)})

#task2_DB
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="1998",
        database="airportdb"
    )

@app.route('/airport/<icao>', methods=['GET'])
def get_airport(icao):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT ident, name, municipality FROM airport WHERE ident = %s", (icao.upper(),))
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if result:
        return jsonify({
            "ICAO": result['ident'],
            "Name": result['name'],
            "Location": result['municipality']
        })
    else:
        return jsonify({"Error": "Airport not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)