
from flask import Flask, jsonify
import mysql.connector
import os
import time

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "mysql"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "multiservice_db")
    )

@app.route("/")
def home():
    return jsonify({
        "message": "Multi-Service Docker Application",
        "status": "Running",
        "application": "Python Flask",
        "database": "MySQL",
        "proxy": "Nginx"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/db-test")
def db_test():
    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()

        cursor.close()
        connection.close()

        return jsonify({
            "database_status": "Connected",
            "mysql_version": version[0]
        })

    except Exception as error:
        return jsonify({
            "database_status": "Failed",
            "error": str(error)
        }), 500

@app.route("/visitors")
def visitors():
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "INSERT INTO visitors (message) VALUES (%s)",
            ("Visitor accessed the application",)
        )
        connection.commit()

        cursor.execute("SELECT * FROM visitors ORDER BY id DESC")
        records = cursor.fetchall()

        cursor.close()
        connection.close()

        return jsonify(records)

    except Exception as error:
        return jsonify({"error": str(error)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
