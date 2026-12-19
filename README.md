# Advanced Portfolio Website — Python Flask + MySQL + Docker

## Technology
- Frontend: HTML, CSS, JavaScript, served by Nginx
- Backend: Python 3.12 + Flask REST API
- Database: MySQL 8.4
- Database UI: phpMyAdmin
- Containers: Docker + Docker Compose

## Run
Install and start Docker Desktop. Extract this project, open a terminal in this folder, then run:

```bash
docker compose up --build -d
docker compose ps
```

Open:
- Portfolio: http://localhost:8080
- API health: http://localhost:5000/api/health
- Projects API: http://localhost:5000/api/projects
- phpMyAdmin: http://localhost:8081

Submit the portfolio contact form. The message is inserted into the MySQL `portfolio.contacts` table.

## phpMyAdmin development login
- Server: `mysql`
- Username: `portfolio_user`
- Password: `portfolio_dev_password`
- Database: `portfolio`

## Useful commands
```bash
docker compose logs -f
docker compose logs -f backend
docker compose restart
docker compose down
```

To remove containers and delete the database volume (permanently deletes saved messages):
```bash
docker compose down -v
```

## API endpoints
- `GET /api/health`
- `GET /api/projects`
- `POST /api/contact`
- `GET /api/contact` (demo-only; protect with authentication before public deployment)

## Customize
Edit the website in `frontend/`. Edit project data in `backend/app/projects.py`.
After backend changes, rebuild:
```bash
docker compose up --build -d backend
```
After frontend changes, rebuild:
```bash
docker compose up --build -d frontend
```

## Production security
The credentials in `docker-compose.yml` are for local development only. Before public deployment, use strong secrets, HTTPS, restricted CORS, authentication for listing messages, request rate limiting, and do not expose phpMyAdmin publicly. This starter does not yet implement production-grade authentication or rate limiting.
