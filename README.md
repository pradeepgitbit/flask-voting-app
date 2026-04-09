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
✅ PostgreSQL workingExcellent! 🎉 App running successfully means your multi-container architecture is working, which is a major milestone. Now we move to real AWS integration.

---

Next step is critical for your DevOps resume:

## 🚀 Step 2 — Build Docker Images & Push to AWS ECR

This step makes your project cloud-ready and is something interviewers often ask about.

🎯 What We Will Do Now

You will:

✅ Create AWS ECR repositories

✅ Tag Docker images

✅ Push images to AWS

✅ Verify images in cloud

- After this step, your app becomes:

👉 Cloud-native

🧾 Services We'll Push to ECR

You will push 3 custom images:

vote
worker
result

These correspond to:

Flask Vote UI
Worker Service
Result Service

Redis and PostgreSQL will use official images.

Step 2.1 — Configure AWS CLI

Run:

aws configure

Enter:

AWS Access Key ID:
AWS Secret Access Key:
Region: ap-south-1
Output: json

Use region:

ap-south-1

(Recommended for India 🇮🇳)

Verify:

aws sts get-caller-identity

If working, you'll see:

Account: xxxxxxxxxxxx
UserId: xxxxxxxxxxxx
Arn: arn:aws:iam::xxxxxxxx:user/...
Step 2.2 — Create ECR Repositories

Run:

aws ecr create-repository --repository-name vote-app --region ap-south-1

Then:

aws ecr create-repository --repository-name worker-app --region ap-south-1

Then:

aws ecr create-repository --repository-name result-app --region ap-south-1

You'll see output like:

123456789012.dkr.ecr.ap-south-1.amazonaws.com/vote-app

⚠️ Save this URL.

You'll need it.

Step 2.3 — Login to AWS ECR

Run:

aws ecr get-login-password \
--region ap-south-1 \
| docker login \
--username AWS \
--password-stdin <your-account-id>.dkr.ecr.ap-south-1.amazonaws.com

Example:

aws ecr get-login-password \
--region ap-south-1 \
| docker login \
--username AWS \
--password-stdin 123456789012.dkr.ecr.ap-south-1.amazonaws.com

Expected:

Login Succeeded
Step 2.4 — Build Docker Images

From project root:

```bash
docker build -t vote-app ./vote
docker build -t worker-app ./worker
docker build -t result-app ./result
```
Verify:

docker images

You should see:

vote-app
worker-app
result-app
Step 2.5 — Tag Images for ECR

Replace:

<ACCOUNT-ID>

with your real AWS Account ID.

Run:

```bash
docker tag vote-app:latest \
<ACCOUNT-ID>.dkr.ecr.ap-south-1.amazonaws.com/vote-app:latest
```

Then:

docker tag worker-app:latest \
<ACCOUNT-ID>.dkr.ecr.ap-south-1.amazonaws.com/worker-app:latest

Then:

docker tag result-app:latest \
<ACCOUNT-ID>.dkr.ecr.ap-south-1.amazonaws.com/result-app:latest
Step 2.6 — Push Images to ECR

Run:

docker push <ACCOUNT-ID>.dkr.ecr.ap-south-1.amazonaws.com/vote-app:latest

Then:

docker push <ACCOUNT-ID>.dkr.ecr.ap-south-1.amazonaws.com/worker-app:latest

Then:

docker push <ACCOUNT-ID>.dkr.ecr.ap-south-1.amazonaws.com/result-app:latest

Wait until push completes.

Step 2.7 — Verify in AWS Console

Go to:

👉 AWS Console
👉 ECR
👉 Repositories

You should see:

✅ vote-app
✅ worker-app
✅ result-app

With:

latest image tag

This is proof of cloud integration.

🎯 Why This Step Matters (Interviewer POV)

Interviewers often ask:

"How did you store container images?"

You answer:

👉 "I used AWS ECR to store and manage container images before Kubernetes deployment."

That answer is very strong.

📌 After This Step

Next we will:

🚀 Step 3 — Terraform AWS Infrastructure

We'll create:

VPC
Subnet
Security Group
EC2 (t3.medium)
Elastic IP

This is where your IaC skills start showing.

---
