import redis
import psycopg2
import time

redis_host = "redis"

r = redis.Redis(host=redis_host, port=6379)

while True:
    try:
        vote = r.blpop("votes", timeout=0)

        conn = psycopg2.connect(
            host="db",
            database="votes",
            user="postgres",
            password="postgres"
        )

        cur = conn.cursor()

        cur.execute(
            "CREATE TABLE IF NOT EXISTS votes (vote varchar(255));"
        )

        cur.execute(
            "INSERT INTO votes (vote) VALUES (%s);",
            (vote[1].decode(),)
        )

        conn.commit()

        cur.close()
        conn.close()

    except Exception as e:
        print("Error:", e)

    time.sleep(1)