# Практическая работа №3 — микросервисы, Docker, NGINX, Swarm

**Что входит:**
- Два микросервиса (FastAPI, Python 3.11)
- Проект‑приёмник (Flask) — имитирует «ваш проект», который принимает данные от сервисов
- NGINX как reverse‑proxy
- `docker-compose.yml` для локального запуска
- `stack.yml` для Docker Swarm (реплики, сети, конфиги)
- Makefile с быстрыми командами
- REPORT.md — шаблон отчёта (куда вставлять скрины)

## Быстрый старт (локально)

```bash
# 1) Склонируй репо и зайди в него
docker compose up --build
# Откроется:
# - main-app: http://localhost:8080 (просмотр событий: /api/events)
# - user-service через nginx: http://localhost:8081/svc/users/ping
# - metrics-service через nginx: http://localhost:8081/svc/metrics/ping

# Отправить события в проект (через микросервисы):
curl -X POST http://localhost:8081/svc/users/send -H "Content-Type: application/json" -d '{"user_id": 42, "action": "login"}'
curl -X POST http://localhost:8081/svc/metrics/send
```

## Swarm (демо)

```bash
# инициализация (один раз)
docker swarm init

# деплой стека
docker stack deploy -c stack.yml msdemo

# посмотреть
docker service ls
docker service ps msdemo_user
docker service ps msdemo_metrics
docker stack services msdemo

# удалить
docker stack rm msdemo
docker swarm leave --force
```

## Структура

```
services/
  user-service/
    app.py
    requirements.txt
    Dockerfile
  metrics-service/
    app.py
    requirements.txt
    Dockerfile
main-app/
  app.py
  requirements.txt
  Dockerfile
gateway/
  nginx.conf
docker-compose.yml
stack.yml
Makefile
REPORT.md
```

## Что проверять в рамках 3.1/3.2
- (3.1) два микросервиса + Dockerfiles + docker-compose + проверка работы, код загружен в хостинг.  
- (3.2) настройка NGINX и Docker Swarm для микросервисов, отчёт со скриншотами и ссылкой на репозиторий.
```