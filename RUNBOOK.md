# Runbook: Containerizing a Flask App with Docker

A simple hands-on demo from the inaugural **CNCF Puducherry** meetup at **Sri Manakula Vinayagar Engineering College, Puducherry**.

This repository shows how to run a Flask application using Docker, compare a regular Python image with an optimized multi-stage Distroless image, and start multiple independent containers.

## Prerequisites

- [Git](https://git-scm.com/)
- [Docker](https://docs.docker.com/get-docker/) installed and running
- Python 3.13 (optional, only to run the app without Docker)

Check that Docker is ready with `docker version`.

## 1. Clone the project

```bash
git clone https://github.com/kabilankavi131/CNCF-Puducherry.git
cd CNCF-Puducherry
```

## 2. Run without Docker (optional)

```bash
python -m pip install -r requirements.txt
python app.py
```

Open **http://localhost:8080**.

Stop the Flask server with **Ctrl+C** when you finish the local demo. On systems where `python` is unavailable, use `python3`.

## 3. Build and run the normal Docker image

```bash
docker build -f Dockerfile.normal -t flask-app:normal .
docker run -d --name flask-normal -p 127.0.0.1:8081:8080 flask-app:normal
```

Open **http://localhost:8081**.

The basic syntax is `-p HOST_PORT:CONTAINER_PORT`. Adding `127.0.0.1:` restricts access to your own machine. The Flask application listens on **8080 inside the container**; **8081** is the port you access on your laptop.

## 4. Inspect and debug

```bash
docker ps
docker logs flask-normal
docker inspect flask-normal
docker exec -it flask-normal sh
```

Inside the normal container, you can try `python --version` or `ls`. Type `exit` to leave its shell.

## 5. Build and run the optimized image

The optimized Dockerfile uses a **multi-stage build** and a **Distroless Python runtime** to avoid shipping unnecessary build-time tools.

```bash
docker build -f Dockerfile.optimized -t flask-app:optimized .
docker run -d --name flask-optimized -p 127.0.0.1:8082:8080 flask-app:optimized
```

Open **http://localhost:8082**.

Compare the resulting image sizes:

```bash
docker images flask-app
```

Image sizes depend on the downloaded base-image versions and your platform. Distroless images do **not** include a shell, so `docker exec -it flask-optimized sh` is expected to fail. Use `docker logs flask-optimized` to view logs instead.

## 6. Run multiple containers from one image

Each container runs the same app on its own internal port 8080, but has a different host port.

```bash
docker run -d --name flask-3 -p 127.0.0.1:8083:8080 flask-app:optimized
docker run -d --name flask-4 -p 127.0.0.1:8084:8080 flask-app:optimized
docker ps
```

Visit **http://localhost:8082**, **http://localhost:8083**, and **http://localhost:8084**.

Try clicking the app's cheer button in different tabs. The demo keeps its counter in memory, so each container has its own independent count. These are separate instances; Docker does **not** automatically load-balance requests between them.

## 7. Check the health endpoint

```bash
curl http://localhost:8081/health
curl http://localhost:8082/health
```

Both return JSON containing the application's status, stage, and hostname.

## 8. Stop and clean up

```bash
docker stop flask-normal flask-optimized flask-3 flask-4
docker rm flask-normal flask-optimized flask-3 flask-4
```

Optional: remove the demo images.

```bash
docker rmi flask-app:normal flask-app:optimized
```

## Troubleshooting

| Problem | Solution |
| --- | --- |
| Docker daemon is not running | Start Docker Desktop or the Docker service. |
| Port is already allocated | Choose another host port; keep container port 8080. |
| Container name already exists | Remove your old demo container with `docker rm -f flask-normal` (or the relevant name), or choose a different name. |
| Container exits unexpectedly | Run `docker ps -a` and `docker logs <container-name>`. |
| Shell not found in Distroless | Expected behavior. Use `docker logs flask-optimized`. |
| Browser cannot connect | Check container status, logs, and the host port. |

Both Dockerfiles use Python 3.13 with Debian 13 (Trixie) to keep the builder and runtime compatible. Flask is pinned to version 3.1.2.

This app uses Flask's development server and an in-memory counter for learning purposes, not production deployment.

## Quick reference

| Command | What it does |
| --- | --- |
| `docker build` | Builds an image from a Dockerfile |
| `docker run` | Creates and starts a container |
| `docker ps` | Lists running containers |
| `docker images` | Lists local images |
| `docker logs` | Displays container logs |
| `docker exec` | Runs a command in an existing container |
| `docker inspect` | Shows detailed JSON metadata |
| `docker stop` | Stops a running container |
| `docker rm` | Removes a stopped container |

---

**Session:** Containerizing a Flask Application with Docker  
**Community:** CNCF Puducherry  
**Organizers:** Kabilan, Suraj, and Praveen  
**Event volunteer:** Vishal
