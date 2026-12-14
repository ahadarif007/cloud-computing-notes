<img src="./atuLogo2.jpg" height="200" align="centre"/>

# ATU Cloud Native Computing

# Lab: Docker and Spring Boot Containerization

## Lab Objectives

In this lab you'll:

- Containerize a Spring Boot application using Docker
- Compare basic and layered Docker image approaches
- Implement security best practices for container images
- Use Cloud Native Buildpacks to automate image creation
- Understand the benefits of layered JARs for production deployments

## Introduction

Modern cloud native applications need efficient build and deployment pipelines. In this lab, you'll explore different approaches to containerizing a Spring Boot application, progressing from a basic Dockerfile to production-ready techniques using layered JARs and Cloud Native Buildpacks.

The catalog-service application you'll work with is the typical Spring Boot REST API we've worked on in previous labs. You'll learn how to package it into container images optimized for cloud deployment.

## Getting Started

First of all, we'll need to create a Docker network for the application. This will be a custom bridge network:

```bash
docker network create catalog-network
```

This network will allow containers to communicate with each other using container names as hostnames.

## Overview

You'll work through three containerization approaches:

1. Basic Dockerfile - A simple approach to get started
2. Multi-stage build with layered JARs - Optimized for production with better caching
3. Cloud Native Buildpacks - Automated, standardized image creation

Each approach builds on the previous one, introducing more sophisticated techniques for production environments.

## Containerising Spring Boot with Dockerfiles

Create a file named `Dockerfile` in the root of your catalog-service project:

```Dockerfile
FROM eclipse-temurin:21
WORKDIR /workspace
ARG JAR_FILE=build/libs/*.jar
COPY ${JAR_FILE} catalog-service.jar
ENTRYPOINT ["java", "-jar", "catalog-service.jar"]
```

This Dockerfile uses the Eclipse Temurin JDK 21 base image (`eclipse-temurin:21` is the full JDK; `eclipse-temurin:21-jre` would be the smaller JRE-only image) and copies the application JAR into the container.

Build the application JAR:

```bash
./gradlew bootJar
```

Build the Docker image:

```bash
docker build -t catalog-service .
```

Run the container:

```bash
docker run -d \
  --name catalog-service \
  --net catalog-network \
  -p 9001:9001 \
  catalog-service
```

The application should now be running. Test it with HTTPie:

```bash
brew install httpie
```

```bash
http :9001
```

When finished testing, remove the container:

```bash
docker rm -f catalog-service
```

The basic Dockerfile works but has limitations. Every code change requires rebuilding the entire image, including dependencies that rarely change. Spring Boot's layered JAR feature solves this by separating the application into layers that can be cached independently.

Replace your Dockerfile with this multi-stage build:

```Dockerfile
FROM eclipse-temurin:21 AS builder
WORKDIR /workspace
ARG JAR_FILE=build/libs/*.jar
COPY ${JAR_FILE} catalog-service.jar
RUN java -Djarmode=tools -jar catalog-service.jar extract --layers --launcher

FROM eclipse-temurin:21
WORKDIR /workspace
COPY --from=builder /workspace/catalog-service/dependencies ./
COPY --from=builder /workspace/catalog-service/spring-boot-loader ./
COPY --from=builder /workspace/catalog-service/snapshot-dependencies ./
COPY --from=builder /workspace/catalog-service/application ./
ENTRYPOINT ["java", "org.springframework.boot.loader.launch.JarLauncher"]
```

The first stage extracts the JAR into separate layers. The second stage copies each layer individually. Docker will cache unchanged layers, making subsequent builds much faster when only your application code changes.

Rebuild the image using the same command as before:

```bash
docker build -t catalog-service .
```

Test the application again to verify it works with the layered approach.

## Security

Container images should follow the principle of least privilege. Running applications as root is a security risk. Update your Dockerfile to add a non-privileged user:

```Dockerfile
FROM eclipse-temurin:21 AS builder
WORKDIR /workspace
ARG JAR_FILE=build/libs/*.jar
COPY ${JAR_FILE} catalog-service.jar
RUN java -Djarmode=tools -jar catalog-service.jar extract --layers --launcher

FROM eclipse-temurin:21
RUN useradd spring
USER spring
WORKDIR /workspace
COPY --from=builder /workspace/catalog-service/dependencies ./
COPY --from=builder /workspace/catalog-service/spring-boot-loader ./
COPY --from=builder /workspace/catalog-service/snapshot-dependencies ./
COPY --from=builder /workspace/catalog-service/application ./
ENTRYPOINT ["java", "org.springframework.boot.loader.launch.JarLauncher"]
```

The `RUN useradd spring` command creates a new user, and `USER spring` switches to that user for all subsequent commands. The application will now run as a non-root user.

## Cloud Native Buildpacks

Writing and maintaining Dockerfiles can be time-consuming. Cloud Native Buildpacks provide a standardized way to build container images without writing Dockerfiles. They automatically detect your application type and apply best practices.

Spring Boot includes Buildpack support via Gradle. Add this configuration to your `build.gradle` file:

```gradle
bootBuildImage {
    imageName = "${project.name}"
    environment = ["BP_JVM_VERSION" : "21.*"]
}
```

> **Docker Desktop 29+ users:** Spring Boot versions older than 3.5.8 fail here with `client version 1.24 is too old. Minimum supported API version is 1.44`. Make sure the plugin line at the top of `build.gradle` (in **both** `catalog-service` and `config-service`) uses 3.5.8 or later:
>
> ```gradle
> id 'org.springframework.boot' version '3.5.8'
> ```

Build the image using Buildpacks:

```bash
./gradlew bootBuildImage
```

Check that the image was created with the name `catalog-service` and tag `latest`:

```bash
docker images catalog-service
```

This command will download the necessary buildpacks and create an optimized image. The resulting image includes:

- Automatic layer optimization
- Security best practices
- Minimal base image
- Memory calculator for JVM tuning

Run the Buildpack-created image:

```bash
docker run -d \
  --name catalog-service \
  --net catalog-network \
  -p 9001:9001 \
  catalog-service
```

Compare the image sizes and layers created by each approach using `docker images` and `docker history catalog-service`.

> **Tip:** every approach above uses the same tag (`catalog-service`), so each build replaces the previous image. To compare them side by side, give each build its own tag, e.g. `docker build -t catalog-service:dockerfile .` and `docker tag catalog-service catalog-service:buildpacks`, then run `docker images catalog-service`.

Clean up when finished:

```bash
docker rm -f catalog-service
```

Keep the `catalog-network`: the next section uses it. (If you removed it, or `docker network ls` doesn't show it, recreate it with `docker network create catalog-network`.)

## Running Multiple Services Manually

Before using Docker Compose to orchestrate multiple services, let's first run both services manually and connect them to the same network. This will help you understand how services communicate in a containerized environment.

First, ensure you have both service images built. If you haven't built the config-service image yet, add the same `bootBuildImage` block to the end of `config-service/build.gradle`:

```gradle
bootBuildImage {
    imageName = "${project.name}"
    environment = ["BP_JVM_VERSION" : "21.*"]
}
```

> Without this block, Spring Boot names the image `config-service:0.0.1-SNAPSHOT` instead of `config-service:latest`, and `docker run ... config-service` fails with `pull access denied for config-service`.

Then navigate to the config-service directory and build it:

```bash
cd ../config-service
./gradlew bootBuildImage
cd ../catalog-service
```

Check that both images exist with the `latest` tag:

```bash
docker images
```

Make sure the network exists:

```bash
docker network ls
```

If `catalog-network` isn't listed, create it (if it already exists, this prints an "already exists" error, which you can ignore):

```bash
docker network create catalog-network
```

Now let's run both services on the catalog-network:

Start the config-service first (since catalog-service depends on it):

```bash
docker run -d \
  --name config-service \
  --net catalog-network \
  -p 8888:8888 \
  config-service
```

Wait a few seconds for config-service to fully start up, then start the catalog-service:

```bash
docker run -d \
  --name catalog-service \
  --net catalog-network \
  -p 9001:9001 \
  catalog-service
```

Check that both services are running:

```bash
docker ps
```

You should see both containers running. Test the services:

Test config-service:

```bash
http :8888/catalog-service/default
```

Test catalog-service:

```bash
http :9001
```

The catalog-service should now be able to communicate with config-service over the catalog-network using the container name as the hostname. The greeting shown from catalog-service should be the greeting configured in the config-service.

Check the logs to see the communication between services:

```bash
docker logs catalog-service
docker logs config-service
```

When you're ready to move on to Docker Compose, clean up the manually started containers:

```bash
docker rm -f catalog-service config-service
```

Note: We're keeping the catalog-network for use with Docker Compose in the next section.

## Orchestrating Multiple Services with Docker Compose

In real-world applications, you'll often need to run multiple services together. The catalog-service depends on a config-service to provide its configuration. Docker Compose simplifies managing multi-container applications.

Create a `docker-compose.yml` file in your project root:

```yaml
services:

  config-service:
    image: "config-service"
    container_name: "config-service"
    ports:
      - 8888:8888

  catalog-service:
    depends_on:
      - config-service
    image: "catalog-service"
    container_name: "catalog-service"
    ports:
      - 9001:9001
```

This configuration defines two services. The `depends_on` directive tells Docker Compose that catalog-service requires config-service, so Docker Compose will start config-service first.

Before running the compose file, ensure both images are built. Build the config-service image:

```bash
cd ../config-service
./gradlew bootBuildImage
cd ../catalog-service
```

Start both services using Docker Compose:

```bash
docker compose up -d
```

Check the logs for both services:

```bash
docker compose logs -f
```

Watch the catalog-service logs carefully. You'll notice something interesting happens. The catalog-service starts trying to connect to config-service, but config-service isn't ready yet to accept connections. Spring Boot's retry mechanism will attempt to connect several times, but eventually gives up and the application starts with default configuration instead of the centralized config.

This reveals an important problem in distributed systems: service startup dependencies. Just because a container is running doesn't mean the application inside is ready to accept connections.

Stop the services:

```bash
docker compose down
```

### Challenge: Fix the Startup Timing Issue

Your task is to modify the `docker-compose.yml` file so that catalog-service only starts after config-service is actually ready to accept connections.

Hints to help you solve this:

- Docker Compose supports health checks that can test if a service is ready
- The `depends_on` directive can wait for specific conditions, not just container startup
- You can use `curl -f http://localhost:8888/actuator/health` to check if the Spring Boot application is ready
  - **Watch out:** images built with `./gradlew bootBuildImage` use a "tiny" base image with **no shell and no `curl`**, so a healthcheck that runs `curl` *inside* the config-service container will always fail and the container stays `unhealthy`. Either build config-service with the Dockerfile approach (the `eclipse-temurin` image is a full Ubuntu image with a shell, so `curl` is available or can be added with `apt-get install`), or look up the Paketo **health-checker** buildpack, which adds a small health-check binary to Buildpacks images.
- The config-service exposes its API on port 8888
- Look up Docker Compose healthcheck syntax and the `condition` option for `depends_on`

Try to implement the solution yourself. Once config-service is confirmed healthy, catalog-service should start successfully and connect to it without retry failures.

Test your solution by running `docker compose up` again and checking the logs. You should see catalog-service start cleanly without connection retry messages.

When you're finished experimenting:

```bash
docker compose down
```

## Docker Exercises

- For additional short exercises exploring concepts covered in lectures see [Docker Exercises Bonus Lab](<./DockerExercises - BonusLab.md>).
  
## Additional Resources

[Container Builds at Scale with Buildpacks (Youtube)](https://www.youtube.com/watch?v=f0lObSvR980)

- Lightning talk from Buildpack development team members at KubeCon + CloudNativeCon 2024.
