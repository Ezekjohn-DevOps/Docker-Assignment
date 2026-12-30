# Love Calculator

## What the application does
A web app that takes two names and gives a random compatibility score, just
for fun. It saves the 10 most recent results. Built with Python, Flask,
Redis and Docker Compose.

**Docker Hub:** https://hub.docker.com/r/ezekjohndevops/love-calculator

## How to build and run it
```
git clone https://github.com/Ezekjohn-DevOps/Docker-Assignment.git
cd Docker-Assignment
docker compose up -d --build
```
Open http://localhost:8000

## Starting the application with Docker Compose
| Task | Command |
|---|---|
| Start | `docker compose up -d` |
| Status | `docker compose ps` |
| Logs | `docker compose logs` |
| Stop | `docker compose down` |

## Services
- `web`: the Flask app served by Gunicorn (port 8000 to 5000)
- `redis`: stores the results

## How the Docker volume works
The named volume `love-data` is mounted at `/data` in the Redis container.
Redis records each change there, so results remain after
`docker compose down`. Running `docker compose down -v` deletes them.

## How the containers communicate
Both containers join the `love-net` network. The web app connects to Redis
using the service name `redis` on port 6379, and Docker's DNS resolves that
name to an IP address. Redis publishes no port to the host.

## Screenshots
![Build](screenshots/app-build.png)
![Application](screenshots/app-running.png)
![Images](screenshots/docker-images.png)
![Compose](screenshots/docker-compose.png)
![Volumes](screenshots/docker-volumes.png)
### Network 1.
![Network 1](screenshots/docker-network-1.png)
### Network 2.
![Network 2](screenshots/docker-network-2.png)
![Docker Hub](screenshots/dockerhub-repository.png)
