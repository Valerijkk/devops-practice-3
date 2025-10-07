# REPORT — Практическая №3 (3.1 + 3.2)

## 1. Постановка задачи (кратко)
- Создать **два микросервиса**, которые общаются с **проектом** и передают ему информацию.
- Для каждого микросервиса сделать **Dockerfile**.
- Сделать **docker-compose.yml** для одновременного запуска.
- Запустить и **проверить работу**.
- Загрузить код на хостинг (GitHub).
- Для №3.2 — **настроить NGINX** и **Docker Swarm**, показать настройку и запуск.

## 2. Что и как сделал
1. Реализовал `user-service` (FastAPI) — отправляет события (логины пользователей) в проект.
2. Реализовал `metrics-service` (FastAPI) — отправляет метрики/health.
3. Реализовал `main-app` (Flask) — принимает события от сервисов.
4. Настроен `gateway/nginx.conf` (маршрутизация /svc/** → сервисы, /api/** → проект).
5. `docker-compose.yml` запускает все 4 контейнера и сеть.
6. Для Swarm — `stack.yml` с репликами микросервисов (по 2).
7. Проверка: curl + скриншоты веб‑страниц `/api/events` и `/svc/*/ping` через nginx.

## 3. Команды (копируйте в терминал)
```bash
docker compose up --build
curl -X POST http://localhost:8081/svc/users/send -H "Content-Type: application/json" -d '{"user_id": 42, "action": "login"}'
curl -X POST http://localhost:8081/svc/metrics/send
curl http://localhost:8080/api/events

# Swarm
docker swarm init
docker stack deploy -c stack.yml msdemo
docker stack services msdemo
```
## 4. Скриншоты
- docker compose up [скрин 1](Снимок экрана 2025-10-07 144859.png)
- браузер: http://localhost:8080/api/events (видны события)
- nginx‑маршруты: http://localhost:8081/svc/users/ping, /svc/metrics/ping
- docker swarm: вывод `docker service ls`, `docker stack services msdemo` [скрин 2](Снимок экрана 2025-10-07 144958.png)[скрин 3](Снимок экрана 2025-10-07 145011.png)
