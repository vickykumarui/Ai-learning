# Ai-learning
# Create virtual environment
python -m venv venv

# Activate on Windows PowerShell
.\venv\Scripts\Activate.ps1

# install dependencies
python -m pip install -r requirements.txt


api_key = os.getenv('GROQ_API_KEY'),
    base_url="https://api.groq.com/openai/v1",

     model="openai/gpt-oss-120b",


docker ps
docker ps -a
docker logs -f eta-service
docker exec -it eta-service bash
docker stop eta-service
docker rm eta-service

Command decoder
docker ps
List running containers only. Comes from "process status".
docker ps -a
List ALL containers, including dead/exited ones. ⚠️ Memorise this: if a container crashed, plain ps hides it and you'll think it never existed. -a = "all".
docker logs -f eta-service
Show everything the container has printed. -f = "follow" — keep streaming new lines live (Ctrl+C to stop watching; the container keeps running).
docker exec -it ... bash
"Execute a command inside a running container." The command here is bash — a shell — so you get a terminal INSIDE the box. -it = interactive + terminal, i.e. "let me type." Try ls and cat app.py inside, then exit to come back out.
docker stop / rm
stop = pause the delivery (container still exists, restartable). rm = remove the stopped container entirely. The image is untouched — you can always run a fresh one.
docker exec is the moment it clicks: you are standing inside a tiny, separate Linux world living inside your Mac.


cp .env.example .env         # then put your REAL key inside .env

docker compose up -d --build

docker compose ps -a
docker compose logs app

docker compose exec app python ingest.py

curl.exe -X POST http://localhost:8000/ask `
  -H "Content-Type: application/json" `
  -d '{"query": "What is Docker?"}'