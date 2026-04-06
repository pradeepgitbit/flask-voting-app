from flask import Flask
import psycopg2
import time

app = Flask(__name__)

def get_votes():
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

    cur.execute("SELECT vote, COUNT(*) FROM votes GROUP BY vote;")

    results = cur.fetchall()

    cur.close()
    conn.close()

    return results


@app.route("/")
def result():
    results = get_votes()

    output = "<h1>Voting Results</h1>"

    for row in results:
        output += f"<p>{row[0]}: {row[1]}</p>"

    return output


if __name__ == "__main__":
    while True:
        try:
            app.run(host="0.0.0.0", port=80)
        except:
            time.sleep(2)