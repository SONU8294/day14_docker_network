# Day 14: Docker Networking & Multi-Container Communication

This project demonstrates Docker networking with multiple containers using Docker Compose. 

## Project Structure

day14_docker_network/
├── app/
│ ├── app.py
│ ├── requirements.txt
│ └── Dockerfile
├── docker-compose.yml
└── README.md


## Features
- Flask app communicating with Redis.
- Custom Docker network for container-to-container communication.
- Counter stored in Redis increments on every page refresh.

## How to Run
```bash
docker-compose up --build

Open http://localhost:5000
 in your browser.

Stop and remove containers:

docker-compose down

