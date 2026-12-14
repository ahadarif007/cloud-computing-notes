<img src="./atuLogo2.jpg" height="200" align="centre"/>

# ATU Cloud Native Computing

# Lab: Introduction to Docker

Instructions for the Cloud Native Computing lab **Introduction to Docker**.

## Lab Objectives

In this lab you'll:

- Install Docker Desktop on Windows with WSL2
- Pull and run your first container **image**
- Understand the relationship between containers and images
- Build a custom Docker image using a Dockerfile
- Understand Docker layers and image caching
  
## Introduction

Docker is a platform for developing, shipping, and running applications in containers. Containers package an application and its dependencies together into a standardised unit that can run consistently across different environments.

You've learned about Docker architecture, the difference between containers and images, and how Docker uses a layered filesystem. In this lab, you'll get hands-on experience with these concepts by installing Docker, running containers, and building your own images

## Installing Docker Desktop
Docker Desktop is an application that provides an integrated development environment for building and running containerised applications on Windows, macOS, and Linux.

Docker Desktop provides:

- Docker Engine: the core containerisation runtime that manages containers and images
  - includes `dockerd`, `containerd`, `runc`
  - Docker CLI - command-line tools for interacting with Docker
- Docker Compose - for defining and running multi-container applications
- Kubernetes (optional) - built-in single-node Kubernetes cluster for local development

**On Windows with WSL:**
Docker Desktop integrates with Windows Subsystem for Linux (WSL 2) to provide better performance and compatibility. It uses the WSL 2 backend to run the Docker daemon inside a lightweight Linux VM, giving you a native Linux container experience on Windows.

1. Download Docker Desktop for your platform from [https://www.docker.com/products/docker-desktop](https://www.docker.com/products/docker-desktop)

1. Run the installer. If on Windows ensure "Use WSL 2 instead of Hyper-V" is selected during installation

1. After installation completes, restart your computer

1. Launch Docker Desktop. You should see the Docker Desktop window with a whale icon in the system tray

1. Authenticate in Docker Desktop with whatever mechanism (e.g. Login with Github)

1. Open a (Windows) PowerShell or Command Prompt window and verify the installation:

```bash
  docker --version
```

  You should see output similar to:

```bash
  Docker version 28.5.1, build e180ab8
```

6. Verify Docker is running correctly from Windows:

```bash
docker run hello-world
```

If Docker is working correctly, you'll see a message that begins with "Hello from Docker!"

7. Now open a **WSL terminal** and try the same command:

```bash
docker --version
```

**You should see an error!** Something like:

```bash
permission denied while trying to connect to the Docker daemon socket.
```

**Question to consider:** Why does Docker work in Windows Terminal but not in WSL, even though Docker Desktop is installed and running?

### Enabling WSL Integration

The Docker Desktop Windows service is running, but WSL doesn't have permission to connect to it yet. You need to explicitly enable WSL integration:

1. In Docker Desktop, click the **Settings** icon (gear icon in the top right)

2. Navigate to **Resources → WSL Integration**

3. Toggle on **"Enable integration with my default WSL distro"**

4. If you have multiple WSL distributions, toggle on the specific one you want to use (e.g., Ubuntu)

5. Click **"Apply & Restart"**

6. Wait for Docker Desktop to restart completely (the whale icon in the system tray will animate during restart)

7. Once Docker Desktop has restarted, return to your WSL terminal and try again:

```bash
docker --version
```

Now it should work! You should see the same version output as you saw in Windows Terminal.

8. Verify Docker is working correctly in WSL:

```bash
docker run hello-world
```

**Key Concept:** Docker Desktop runs as a Windows service, but WSL distributions need explicit integration enabled to communicate with it. This security feature prevents unauthorized access to Docker from WSL environments.

## Working with Containers and Images

### Understanding the hello-world Container

Let's examine what just happened when you ran `docker run hello-world`:

1. Check your local images:

```bash
docker images
```

You should see the `hello-world` image listed. Note the IMAGE ID, SIZE, and when it was created.

2. List all containers (including stopped ones):

```bash
docker ps -a
```

You'll see the `hello-world` container with an `Exited` status. This container ran, printed its message, and then stopped.

**Question to consider:** Why does the container have an "Exited" status rather than running continuously?

### Running an Interactive Container

Let's run a container that stays running so we can interact with it:

1. Pull and run an Ubuntu container. This will use Ubuntu 22.04 (codename Jammy):

```bash
docker run -it ubuntu:jammy bash
```

The `-it` flags make this an interactive session with a bash terminal. You're now inside the container!

2. While inside the container, explore the environment:

```bash
# Check the operating system in the container
cat /etc/os-release

# List files
ls /

# Create a file
echo "Hello from inside the container" > /tmp/test.txt
cat /tmp/test.txt
```

3. In a separate WSL terminal (not in the container), run the same `cat` command as above. Compare the outputs.
**Question:**  Compare  the versions of Ubuntu on WSL the version in the container. What does this tell you?

```bash
# Check the operating system in WSL
cat /etc/os-release

```

4. In both the container and on WSL, check what version of the Linux kernel is being used:
**Question:**  Compare  the versions of the Linux Kernel on WSL the version in the container. What does this tell you?

```bash
uname -r
```

5. Exit the container:

```bash
exit
```

6. Try to run the same Ubuntu image again:

```bash
docker run -it ubuntu:jammy bash
```

7. Inside this new container, check if your file exists:

```bash
cat /tmp/test.txt
```

**Question:** Why doesn't the file exist? What does this tell you about containers?

8. Pull and run another Ubuntu container. This time we won't specify a version:

```bash
docker run -it ubuntu bash
```

- Check what version of Ubuntu this container is running.
- Exit the container and check the output of docker images. Note the different tags for the Ubuntu images.

### Understanding Images vs Containers

Let's clarify the relationship between images and containers:

1. View your images:

```bash
docker images
```

2. View all containers:

```bash
docker ps -a
```

Notice you have multiple stopped Ubuntu containers but only one Ubuntu image. **Images are the blueprint; containers are the running instances.**

3. Clean up stopped containers:

```bash
docker container prune
```

Confirm when prompted.

## Building Your First Docker Image

Now you'll create a custom Docker image using a Dockerfile. We'll use the `nginx:alpine` base image. `nginx` is a web server (like Apache or IIS) that serves HTML pages to browsers, and `nginx:alpine` is a pre-built Docker image containing `nginx` already installed on a lightweight Linux distribution, pre-configured to serve any HTML files you place in `/usr/share/nginx/html/`.

### Creating a Simple Web Application

1. Create a new directory for your project:

```bash
mkdir first-docker-app
cd first-docker-app
```

2. Create a simple HTML file called `index.html`:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Docker App</title>
</head>
<body>
    <h1>Hello from Docker!</h1>
    <p>This page is served from a Docker container.</p>
</body>
</html>
```

3. Create a file called `Dockerfile` (with no extension) with the following content:

```dockerfile
# Use nginx as the base image
FROM nginx:alpine

# Copy our HTML file to the nginx web root
COPY index.html /usr/share/nginx/html/

# Expose port 80
EXPOSE 80
```

### Understanding the Dockerfile

Each line in the Dockerfile creates a new layer:

- `FROM nginx:alpine` - Starts from the nginx image (Alpine Linux variant for smaller size)
- `COPY index.html /usr/share/nginx/html/` - Copies your HTML file into the image
- `EXPOSE 80` - Documents that the container listens on port 80

### Building the Image

1. Build your image:

```bash
docker build -t first-docker-app:v1 .
```

The `-t` flag tags your image with a name and version. The `.` tells Docker to use the current directory.

2. Watch the build process. Notice how Docker processes each instruction in the Dockerfile.

3. View your new image:

```bash
docker images
```

You should see your `first-docker-app` image listed.

### Running Your Container

1. Run a container from your image:

```bash
docker run -d -p 8080:80 --name first-docker-app first-docker-app:v1
```

Let's break down these flags:
- `-d` - Run in detached mode (in the background)
- `-p 8080:80` - Map port 8080 on your host to port 80 in the container
- `--name my-app` - Give your container a friendly name

2. Check that your container is running:

```bash
docker ps
```

3. Open a web browser and navigate to `http://localhost:8080`

You should see your HTML page served from the container!

4. View the container logs:

```bash
docker logs first-docker-app
```

You'll see nginx access logs showing your page requests.

## Understanding Docker Layers

Let's explore how Docker layers work and why they matter.

### Viewing Image Layers

1. Inspect your image to see its layers:

```bash
docker history first-docker-app:v1
```

Notice how each Dockerfile instruction created a layer. The layers from the base `nginx:alpine` image are also visible.

### Experimenting with Layer Caching

1. Rebuild your image:

```bash
docker build -t first-docker-app:v2 .
```

Notice how fast this is! Docker used cached layers because nothing changed. You can see that a cached layer was used for the layer generated from the `COPY` command here:

```bash
 => CACHED [2/2] COPY index.html /usr/share/nginx/html/  0.0s
 ```

2. Now modify your `index.html` file (change any text).

3. Rebuild the image:

```bash
docker build -t first-docker-app:v3 .
```

Notice that Docker used cached layers for the `FROM` instruction but had to rebuild from the `COPY` instruction onwards. 

```bash
=> [2/2] COPY index.html /usr/share/nginx/html/                       0.1s
```

**No `CACHED` keyword** - Docker detected that:
- The Dockerfile instruction is the same
- BUT the `index.html` file content changed (different checksum)
- So it must rebuild this layer by copying the modified file
- Takes 0.1s because it's actually performing the COPY operation

**Question to consider:** Why is layer caching important for development workflows?

### Best Practices for Layers

Modify your Dockerfile to demonstrate an important concept:

```dockerfile
FROM nginx:alpine

# Copy a requirements file first (if we had one)
# This layer would only rebuild if requirements change

# Copy application code last
# This layer rebuilds whenever code changes
COPY index.html /usr/share/nginx/html/

EXPOSE 80
```

The order of instructions matters! Put things that change less frequently earlier in the Dockerfile.

## Cleaning Up

1. Stop your running container:

```bash
docker stop my-app
```

2. Remove the container:

```bash
docker rm my-app
```

3. View your images:

```bash
docker images
```

4. (Optional) Remove images you no longer need:

```bash
docker rmi first-docker-app:v1 first-docker-app:v2
```

## Exercises

### Exercise 1: Create a Python Container

Modify your setup to use a Python application instead:

1. Create a file called `app.py`:

```python
print("Hello from Python in Docker!")
```

2. Create a new Dockerfile that:
   - Uses `python:3.9-alpine` as the base image
   - Copies `app.py` into the container
   - Runs the Python script when the container starts

3. Build and run your container.

**Hint:** Use the `CMD` instruction to specify what command runs when the container starts.

### Exercise 2: Environment Variables

1. Create a Python web application that reads an environment variable:

```python
import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        name = os.environ.get('USER_NAME', 'World')
        message = f"Hello, {name}!"
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(message.encode())

httpd = HTTPServer(('0.0.0.0', 8000), SimpleHandler)
httpd.serve_forever()
```

2. Create a Dockerfile for this application

3. Run the container and pass in an environment variable:

```bash
docker run -p 8000:8000 -e USER_NAME="Your Name" your-image-name
```

### Exercise 3: Investigate Image Sizes

1. Pull different versions of the same base image:
   - `python:3.9` (full Debian-based image)
   - `python:3.9-slim` (smaller Debian image)
   - `python:3.9-alpine` (minimal Alpine image)

```bash
docker pull python:3.9
docker pull python:3.9-slim
docker pull python:3.9-alpine
```

2. Compare their sizes using `docker images`

3. Run each one and explore what's installed:

```bash
docker run -it python:3.9 bash
# Try: pip --version, gcc --version, ls /usr/bin | wc -l
```

4. Document the trade-offs: Which would you use for development vs. production?

### Exercise 4: Multi-Container Communication

Create two containers and explore how they communicate:

1. Run an nginx container:

```bash
docker run -d --name api-server -p 8080:80 nginx:alpine
```

2. Modify the default page inside the running container using `docker exec`:

```bash
docker exec api-server sh -c 'echo "API Response: Success" > /usr/share/nginx/html/index.html'
```

3. Test it works:

```bash
curl http://localhost:8080
```

4. Try to access it from another container:

```bash
docker run --rm alpine:latest wget -qO- http://api-server:80
```

**Question:** Why doesn't this work? Research Docker networking and try using `--link` (deprecated) or creating a custom network.

### Exercise 5: Layer Optimization Challenge

Create a Dockerfile that installs multiple packages. Then optimize it.

**Version 1 - Inefficient (create this first):**

```dockerfile
FROM ubuntu:22.04
RUN apt-get update
RUN apt-get install -y curl
RUN apt-get install -y wget
RUN apt-get install -y vim
```

**Version 2 - Optimized:**

```dockerfile
FROM ubuntu:22.04
RUN apt-get update && apt-get install -y \
    curl \
    wget \
    vim \
    && rm -rf /var/lib/apt/lists/*
```

Build both versions:

```bash
docker build -t inefficient:v1 -f Dockerfile.v1 .
docker build -t optimized:v2 -f Dockerfile.v2 .
```

Compare the results:

1. Use `docker history` on both images - how many layers does each create?
2. Compare image sizes with `docker images`
3. Why is combining commands better?
4. What does `rm -rf /var/lib/apt/lists/*` do and why include it?

### Exercise 6: Understanding Container Lifecycle

Explore how containers start, run, and stop:

1. Run a container that sleeps for 60 seconds:

```bash
docker run -d --name sleeper ubuntu:22.04 sleep 60
```

2. While it's running, inspect it:

```bash
docker ps
docker inspect sleeper
docker logs sleeper
docker top sleeper
```

3. Wait for it to finish, then check again:

```bash
docker ps
docker ps -a
```

4. Try restarting the same container:

```bash
docker start sleeper
docker logs sleeper
```

**Questions:**
- What's the difference between `docker ps` and `docker ps -a`?
- What's the difference between `docker run` and `docker start`?
- Can you attach to a running container? Try `docker attach sleeper`

### Exercise 7: Build Arguments and Environment Variables

Create a Dockerfile that accepts build-time customization:

```dockerfile
FROM nginx:alpine

ARG APP_VERSION=1.0
ENV VERSION=${APP_VERSION}

COPY index.html /usr/share/nginx/html/

RUN echo "<p>App Version: ${VERSION}</p>" >> /usr/share/nginx/html/index.html

EXPOSE 80
```

Build with different versions:

```bash
docker build -t my-app:dev --build-arg APP_VERSION=dev .
docker build -t my-app:prod --build-arg APP_VERSION=1.0 .
```

Run each and check the output:

```bash
docker run -d -p 8080:80 my-app:dev
curl http://localhost:8080
docker stop $(docker ps -q)

docker run -d -p 8080:80 my-app:prod
curl http://localhost:8080
```

**Questions:**
- What's the difference between `ARG` and `ENV`?
- Which one is available at runtime?
- When would you use each?

### Exercise 8: Debugging a Failed Build

Create a Dockerfile that will fail, then fix it:

**Broken Dockerfile:**

```dockerfile
FROM ubuntu:22.04
RUN apt-get install -y curl
CMD ["curl", "https://example.com"]
```

1. Try to build it:

```bash
docker build -t broken-app .
```

2. The build fails. Why? Read the error message carefully.

3. Fix the Dockerfile and rebuild:

```dockerfile
FROM ubuntu:22.04
RUN apt-get update && apt-get install -y curl
CMD ["curl", "https://example.com"]
```

4. Now build and run it:

```bash
docker build -t fixed-app .
docker run fixed-app
```

5. Check the container logs:

```bash
docker ps -a
docker logs <container-id>
```

**Learning points:**
- Understanding build vs. runtime errors
- Reading Docker error messages
- Using `docker logs` for debugging

### Exercise 9: Working with Container Filesystems

Explore how container filesystems work:

1. Run a container and create a file:

```bash
docker run -it --name test1 ubuntu:22.04 bash
# Inside container:
echo "Data in container" > /tmp/data.txt
cat /tmp/data.txt
exit
```

2. Start the same container again:

```bash
docker start -i test1
cat /tmp/data.txt
```

The file still exists! Changes persist in a stopped container.

3. Run a NEW container from the same image:

```bash
docker run -it --name test2 ubuntu:22.04 bash
cat /tmp/data.txt
```

The file doesn't exist. Each container has its own filesystem.

4. Commit the first container to a new image:

```bash
docker commit test1 ubuntu-with-data:v1
docker run -it ubuntu-with-data:v1 bash
cat /tmp/data.txt
```

Now the file exists in the new image!

**Questions:**
- What's the difference between a stopped container and a new container?
- When would you use `docker commit`?
- Is this the best way to persist data?

### Exercise 10: Create a Development Environment Container

Build a reusable development container:

```dockerfile
FROM python:3.9-slim

# Install development tools
RUN apt-get update && apt-get install -y \
    git \
    vim \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /workspace

# Install Python packages
RUN pip install --no-cache-dir \
    flask \
    requests \
    pytest \
    black \
    pylint

# Default command
CMD ["bash"]
```

Build and use it:

```bash
docker build -t my-python-dev .

# Run with your code mounted
docker run -it -v $(pwd):/workspace my-python-dev

# Inside the container, create a Python file and run it
echo 'print("Hello from my dev container!")' > test.py
python test.py
```

## Summary

In this lab you've:

- Installed Docker Desktop on Windows and configured WSL integration
- Learned the difference between images (blueprints) and containers (running instances)
- Pulled images from Docker Hub and ran containers
- Built custom Docker images using Dockerfiles
- Understood how Docker's layered filesystem works
- Explored layer caching and why it matters for build performance
- Used port mapping to expose containerised applications


These fundamental concepts will be essential as we move on to container orchestration and cloud native architectures in future labs.

## Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Docker Hub](https://hub.docker.com/) - Browse public images
- [Dockerfile Best Practices](https://docs.docker.com/develop/develop-images/dockerfile_best-practices/)
- [Docker Compose](https://docs.docker.com/compose/) - For running multi-container applications (next lab!)
