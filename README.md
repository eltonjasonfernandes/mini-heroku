# Mini Heroku

A self-hosted mini PaaS inspired by Heroku.

## Features

- Deploy apps from GitHub repos
- Async deployment workers
- Redis job queue
- FastAPI backend
- Kubernetes-ready architecture

## Stack

- FastAPI
- Redis
- PostgreSQL
- Docker
- Kubernetes (K3s)
- RQ Workers

## Architecture

API → Redis Queue → Worker → Docker → Kubernetes
