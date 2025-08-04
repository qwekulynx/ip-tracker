import os
import psycopg2
import requests
from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"]
    )

def get_geolocation(ip):
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}").json()
        return {
            "city": response.get("city"),
            "country": response.get("country")
        }
    except Exception as e:
        print(f"Geo lookup error: {e}")
        return {"city": None, "country": None}

@app.route('/login', methods=['GET'])
def login():
    ip = request.remote_addr
    location = get_geolocation(ip)
    city = location.get("city")
    country = location.get("country")
    timestamp = datetime.utcnow()

    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO logins (ip, city, country, timestamp)
            VALUES (%s, %s, %s, %s)
        """, (ip, city, country, timestamp))
        conn.commit()
        cur.close()
        conn.close()
    except Exception as e:
        return f"Database error: {e}", 500

    return {
        "ip": ip,
        "city": city,
        "country": country,
        "timestamp": timestamp.isoformat()
    }

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

