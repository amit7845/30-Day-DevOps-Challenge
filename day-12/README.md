# Day 12 – Docker Multi-Stage Builds

## Objective
Build a Go application using Docker multi-stage builds to create a smaller production-ready image.

## Project Structure

- main.go – Go HTTP server application
- Dockerfile – Multi-stage Docker build
- README.md – Project documentation

## Dockerfile Stages

### Stage 1: Builder
- Base image: golang:1.26-alpine
- Copies the Go source code.
- Compiles the application into a binary.

### Stage 2: Runtime
- Base image: alpine:3.22
- Copies only the compiled binary using COPY --from=builder.
- Does not include the Go compiler or build tools.

## Build Command

docker build -t day12-go-multistage day-12/

## Run Command

docker run -d --name day12-app -p 8080:8080 day12-go-multistage

## Test Application

curl http://localhost:8080

Expected response:

Hello! Day 12 - Docker Multi-Stage Build is working!

## Image Size Comparison

| Image | Disk Usage |
|---|---:|
| golang:1.26-alpine | 365 MB |
| alpine:3.22 | 12.9 MB |
| day12-go-multistage | 25.8 MB |

## Verification

Command:

docker run --rm day12-go-multistage sh -c "which go || echo 'Go compiler not found in final image'"

Output:

Go compiler not found in final image

## Key Learnings

1. Understanding Docker multi-stage builds.
2. Separating build and runtime environments.
3. Compiling Go applications inside Docker.
4. Using COPY --from to transfer build artifacts.
5. Reducing final image size.
6. Keeping compilers and build tools out of production images.

## Conclusion

Successfully built and tested a Go application using Docker multi-stage builds. The final image is 25.8 MB and does not contain the Go compiler.
