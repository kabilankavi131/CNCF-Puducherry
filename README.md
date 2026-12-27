# CNCF Puducherry – Docker Workshop

**Containerizing a Flask Application with Docker**

Hands-on demo from the inaugural CNCF Puducherry meetup at Sri Manakula Vinayagar Engineering College, Puducherry, on December 26, 2026.

## What you'll learn

- Running a Flask application locally
- Building Docker images and running containers
- Port mapping, logs, exec and inspect
- Multi-stage builds and Distroless images
- Comparing image sizes and running multiple instances

## Getting started

Follow the [step-by-step runbook](./RUNBOOK.md) to reproduce the workshop on your machine.

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | Flask application |
| `templates/index.html` | Meetup cheers interface |
| `requirements.txt` | Python dependency |
| `Dockerfile.normal` | Standard Python image |
| `Dockerfile.optimized` | Multi-stage Distroless image |

## Organizing team

Kabilan, Suraj and Praveen.

**Volunteer:** Vishal

Happy learning!
