
.PHONY: up down build swarm-up swarm-down

build:
  docker compose build

up:
  docker compose up --build

down:
  docker compose down -v

swarm-up:
  docker swarm init || true
  docker stack deploy -c stack.yml msdemo

swarm-down:
  docker stack rm msdemo || true
  docker swarm leave --force || true
