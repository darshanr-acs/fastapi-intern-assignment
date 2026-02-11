# FastAPI Intern Assignment

A simple FastAPI application with three endpoints, containerized with Docker and deployed with CI/CD.

## 🚀 Features

- **v1/helloworld**: Returns a hello world message
- **v1/whoami**: Returns server hostname and IP address
- **v1/gif**: Returns a random GIF URL

## 📋 Prerequisites

- Python 3.11+
- Docker
- Git

## 🛠️ Local Development

### Without Docker

1. Clone the repository:
```bash
git clone <your-repo-url>
cd fastapi-intern-assignment
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4. Access the API:
- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### With Docker

1. Build the image:
```bash
docker build -t fastapi-assignment .
```

2. Run the container:
```bash
docker run -d -p 8000:8000 --name fastapi-app fastapi-assignment
```

3. View logs:
```bash
docker logs -f fastapi-app
```

## 📚 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/helloworld` | GET | Returns hello world message |
| `/v1/whoami` | GET | Returns server information |
| `/v1/gif` | GET | Returns random GIF URL |
| `/health` | GET | Health check endpoint |

## 🏗️ Project Structure
```
fastapi-intern-assignment/
│
├── app/
│   ├── __init__.py
│   └── main.py
│
├── .github/
│   └── workflows/
│       └── ci-cd.yml
│
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## 🚢 Deployment

The application is automatically deployed using GitHub Actions CI/CD pipeline.

### CI/CD Pipeline

- Triggered on push to `main` branch
- Builds Docker image
- Pushes to Docker Hub
- Deploys to cloud server

## 🔐 Security

- IP whitelisting configured
- Reverse proxy setup with Nginx

## 📝 License

MIT

## 👨‍💻 Author

Your Name