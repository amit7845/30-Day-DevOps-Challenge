# Day 11 – Docker Image Optimization

## Objective
Learn how to optimize Docker images by using lightweight base images, inspecting image layers, and excluding unnecessary files from the build context.

## Technologies Used
- Docker
- Python 3.12
- Dockerfile
- Docker Alpine Linux
- Ubuntu EC2

## Project Structure

```text
day-11/
├── app.py
├── Dockerfile
├── Dockerfile.optimized
├── .dockerignore
└── README.md
```

## Tasks Completed

### 1. Pulled and inspected the Python image

```bash
docker pull python:3.12-slim
docker images
docker history python:3.12-slim
```

### 2. Created a Python application

Created a simple HTTP server using Python's `http.server` module.

Application port: `8000`

### 3. Built the basic Docker image

```bash
docker build -t day-11-app:basic .
```

Base image: `python:3.12-slim`

### 4. Created an optimized Dockerfile

Used `python:3.12-alpine` as a lightweight base image.

```bash
docker build -f Dockerfile.optimized -t day-11-app:optimized .
```

### 5. Compared Docker image sizes

| Image | Disk Usage |
|---|---:|
| Basic | 177 MB |
| Optimized | 74.1 MB |
| Space saved | 102.9 MB |

**Image size reduction: approximately 58.1%.**

### 6. Tested the optimized container

```bash
docker run -d --name day-11-optimized-test -p 8000:8000 day-11-app:optimized
curl http://localhost:8000
docker logs day-11-optimized-test
```

Expected application response:

```text
Day 11 - Docker Image Optimization!
```

HTTP status: `200 OK`

### 7. Created a .dockerignore file

Excluded unnecessary files from the Docker build context.

```text
.git
.gitignore
__pycache__
*.pyc
.env
venv
node_modules
README.md
```

Rebuilt the optimized image and verified that Docker used cached layers.

## Key Learnings

1. Understanding Docker image layers.
2. Inspecting images using `docker history`.
3. Using lightweight Alpine base images.
4. Comparing Docker image sizes.
5. Creating optimized Dockerfiles.
6. Using `.dockerignore`.
7. Understanding Docker build cache.
8. Testing Docker containers and application logs.

## Final Result

Successfully reduced the Docker image disk usage from **177 MB to 74.1 MB**, achieving approximately **58.1% size reduction** while keeping the Python application functional.

## Conclusion

This practical exercise demonstrated how choosing a lightweight base image and excluding unnecessary build-context files can improve Docker image efficiency.
