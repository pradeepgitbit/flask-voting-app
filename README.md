# 🗳️ Multi-Container Flask Voting App

This project contains 5 services:

1️⃣ Vote (Flask Frontend)
2️⃣ Result (Flask Result App)
3️⃣ Worker (Python Worker)
4️⃣ Redis (Queue)
5️⃣ PostgreSQL (Database)

📂 Project Folder Structure

```Bash
flask-voting-app/

├── vote/
│   ├── app.py
│   ├── requirements.txt
│   ├── templates/
│   │   └── index.html
│   └── Dockerfile
│
├── result/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── worker/
│   ├── worker.py
│   ├── requirements.txt
│   └── Dockerfile
│
└── docker-compose.yml
```

🟢 Vote Service (Frontend)

🔵 Result Service (Result Viewer)
 
🟡 Worker Service

- Moves votes from Redis → PostgreSQL.

🔴 Docker Compose (Local Testing)

This lets you test everything before Kubernetes.

📄 docker-compose.yml

▶️ Run the App Locally

From root folder:

```bash 
docker compose up --build
```

Then open:

http://localhost:8080   → Voting UI
http://localhost:8081   → Results

Vote → refresh results → you’ll see counts.

This verifies:

✅ Multi-container communication
✅ Redis queue working
✅ PostgreSQL working