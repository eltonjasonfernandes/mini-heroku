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

API>>RedisQueue>>Worker>>Docker>>k8s

Features:

buildpacks or Dockerfile detection
deploy button/API
logs viewer
autoscaling
rollback support

Tech:

Docker
K3s
FastAPI
Redis
Prometheus
Grafana
