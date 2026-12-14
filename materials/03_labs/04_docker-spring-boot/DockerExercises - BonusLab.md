# Bonus Lab: Docker Volumes and Networking

## Lab Objectives

In this lab you'll:

- Work with different types of Docker volumes (named, anonymous, host bind mount, tmpfs)
- Configure and test different Docker network modes (bridge, host, none)
- Create multi-stage builds to optimize image size

## Docker Volumes

### Named Volumes

Named volumes are managed by Docker and persist beyond the container lifecycle.

Create a named volume:

```bash
docker volume create mydata
```

Run a container and write data to the volume:

```bash
docker run --name writer -v mydata:/app/data alpine sh -c "echo 'Data from container 1' > /app/data/file.txt"
```

Verify the data persists by running a new container with the same volume:

```bash
docker run --rm -v mydata:/app/data alpine cat /app/data/file.txt
```

You should see "Data from container 1" printed.

Now demonstrate data sharing between containers. Start a long-running container:

```bash
docker run -d --name webapp1 -v mydata:/app/data alpine sleep 3600
```

Add more data from another container using the same volume:

```bash
docker run --rm -v mydata:/app/data alpine sh -c "echo 'Data from container 2' >> /app/data/file.txt"
```

Read the file from the first container to see both entries:

```bash
docker exec webapp1 cat /app/data/file.txt
```

Stop and remove the container, then verify the data still exists:

```bash
docker stop webapp1
docker rm webapp1
docker run --rm -v mydata:/app/data alpine cat /app/data/file.txt
```

The data persists even after the container is removed.

Inspect the volume to see its location on the host:

```bash
docker volume inspect mydata
```

Clean up:

```bash
docker volume rm mydata
```

### Anonymous Volumes

Anonymous volumes are created without a name and are useful for temporary data that should persist during the container's lifetime but can be discarded afterward.

```bash
docker run -d --name tempapp -v /app/cache alpine sleep 3600
```

Write some data to the anonymous volume:

```bash
docker exec tempapp sh -c "echo 'Cached data' > /app/cache/temp.txt"
```

List all volumes to see the anonymous volume (it will have a long random ID):

```bash
docker volume ls
```

Verify the data exists:

```bash
docker exec tempapp cat /app/cache/temp.txt
```

Stop and remove the container without the `-v` flag:

```bash
docker stop tempapp
docker rm tempapp
```

The anonymous volume still exists. Check with:

```bash
docker volume ls
```

Now remove the container with the `-v` flag to clean up the volume:

```bash
docker run -d --name tempapp2 -v /app/cache alpine sleep 3600
docker exec tempapp2 sh -c "echo 'More cache' > /app/cache/data.txt"
docker stop tempapp2
docker rm -v tempapp2
docker volume ls
```

This time the volume is removed along with the container.

### Host Bind Mounts

Bind mounts link a host directory directly to a container path, allowing direct file system access.

Create a local directory with some content:

```bash
mkdir -p ~/myapp
echo "<h1>Hello from host filesystem</h1>" > ~/myapp/index.html
echo "body { background-color: lightblue; }" > ~/myapp/style.css
```

Mount this directory into an nginx container:

```bash
docker run -d --name webserver -v ~/myapp:/usr/share/nginx/html:ro -p 8080:80 nginx
```

Visit `http://localhost:8080` to see your HTML file served. The `:ro` flag makes the mount read-only inside the container.

Modify the file on your host:

```bash
echo "<h1>Updated from host!</h1><p>Changes appear immediately.</p>" > ~/myapp/index.html
```

Refresh your browser to see the changes immediately reflected without restarting the container.

Try to modify the file from inside the container (this should fail due to read-only mount):

```bash
docker exec webserver sh -c "echo 'test' > /usr/share/nginx/html/test.txt"
```

Now mount with read-write access:

```bash
docker stop webserver
docker rm webserver
docker run -d --name webserver -v ~/myapp:/usr/share/nginx/html -p 8080:80 nginx
```

Create a file from inside the container:

```bash
docker exec webserver sh -c "echo 'Created from container' > /usr/share/nginx/html/container.txt"
```

Verify the file appears on your host:

```bash
cat ~/myapp/container.txt
```

Clean up:

```bash
docker stop webserver
docker rm webserver
rm -rf ~/myapp
```

### tmpfs Mounts

tmpfs mounts store data in the host's memory only. Data is never written to disk and disappears when the container stops.

Run a container with a tmpfs mount:

```bash
docker run -d --name secureapp --tmpfs /app/temp:rw,size=100m,mode=1770 alpine sleep 3600
```

Write sensitive data to the tmpfs mount:

```bash
docker exec secureapp sh -c "echo 'secret-api-key-12345' > /app/temp/secrets.txt"
```

Verify the data exists:

```bash
docker exec secureapp cat /app/temp/secrets.txt
```

Check that this is indeed a tmpfs mount:

```bash
docker exec secureapp mount | grep /app/temp
```

Stop and restart the container to see that data is lost:

```bash
docker stop secureapp
docker start secureapp
docker exec secureapp cat /app/temp/secrets.txt
```

The file no longer exists because tmpfs is memory-only and doesn't persist across container restarts.

Create a new file to demonstrate data in tmpfs doesn't appear on the host:

```bash
docker exec secureapp sh -c "echo 'temporary data' > /app/temp/data.txt"
docker exec secureapp ls /app/temp
```

The file exists in the container but there's no corresponding file on the host filesystem.

Clean up:

```bash
docker stop secureapp
docker rm secureapp
```

## Docker Networking

### Bridge Network (Default)

Bridge is the default network mode. Containers can communicate with each other using container names.

Create a custom bridge network:

```bash
docker network create mybridge
```

Run containers on this network:

```bash
docker run -d --name db --network mybridge postgres
docker run -d --name app --network mybridge nginx
```

From inside the app container, you can reach the database using the hostname `db`.

Test connectivity:

```bash
docker exec app ping db
```

### Host Network

Host mode removes network isolation. The container uses the host's network stack directly.

```bash
docker run -d --name hostapp --network host nginx
```

The container now binds directly to the host's ports. Visit `http://localhost:80` (no port mapping needed).

Note: This mode only works on Linux hosts.

### None Network

None mode disables all networking for the container.

```bash
docker run -d --name isolated --network none nginx
```

Verify no network interfaces exist:

```bash
docker exec isolated ip addr
```

You'll only see the loopback interface. This mode is useful for containers that don't need network access.

## Multi-Stage Builds

Multi-stage builds reduce final image size by separating build dependencies from runtime requirements.

### Node.js Application Example

Create a simple Node.js application to demonstrate multi-stage builds.

First, create the application files:

```bash
mkdir -p ~/nodejs-multistage
cd ~/nodejs-multistage
```

Create `package.json`:

```bash
cat > package.json << 'EOF'
{
  "name": "multistage-demo",
  "version": "1.0.0",
  "scripts": {
    "build": "mkdir -p dist && cp src/index.js dist/"
  },
  "dependencies": {
    "express": "^4.18.0"
  }
}
EOF
```

Create the source file:

```bash
mkdir src
cat > src/index.js << 'EOF'
const express = require('express');
const app = express();
const port = 3000;

app.get('/', (req, res) => {
  res.send('Hello from multi-stage build!');
});

app.listen(port, () => {
  console.log(`App listening on port ${port}`);
});
EOF
```

Create a single-stage Dockerfile for comparison:

```bash
cat > Dockerfile.single << 'EOF'
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["node", "dist/index.js"]
EOF
```

Create the multi-stage Dockerfile:

```bash
cat > Dockerfile.multi << 'EOF'
# Build stage
FROM node:18 AS builder
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build

# Production stage
FROM node:18-alpine
WORKDIR /app
COPY --from=builder /app/dist ./dist
COPY --from=builder /app/node_modules ./node_modules
COPY package*.json ./
EXPOSE 3000
CMD ["node", "dist/index.js"]
EOF
```

Build both versions:

```bash
docker build -f Dockerfile.single -t myapp:single .
docker build -f Dockerfile.multi -t myapp:multi .
```

Compare the image sizes:

```bash
docker images | grep myapp
```

The multi-stage build will be significantly smaller because it uses the alpine base image.

Test the multi-stage version:

```bash
docker run -d --name app-multi -p 3000:3000 myapp:multi
curl http://localhost:3000
docker stop app-multi
docker rm app-multi
```

Clean up:

```bash
cd ~
rm -rf ~/nodejs-multistage
```

### Go Application Example

Create a Go application that demonstrates dramatic size reduction:

```bash
mkdir -p ~/go-multistage
cd ~/go-multistage
```

Create the Go application:

```bash
cat > main.go << 'EOF'
package main

import (
    "fmt"
    "net/http"
)

func handler(w http.ResponseWriter, r *http.Request) {
    fmt.Fprintf(w, "Hello from Go multi-stage build!")
}

func main() {
    http.HandleFunc("/", handler)
    fmt.Println("Server starting on :8080")
    http.ListenAndServe(":8080", nil)
}
EOF
```

Create a single-stage Dockerfile:

```bash
cat > Dockerfile.single << 'EOF'
FROM golang:1.21
WORKDIR /src
COPY . .
RUN go build -o server .
EXPOSE 8080
CMD ["./server"]
EOF
```

Create a multi-stage Dockerfile using scratch:

```bash
cat > Dockerfile.multi << 'EOF'
# Build stage
FROM golang:1.21 AS builder
WORKDIR /src
COPY . .
RUN CGO_ENABLED=0 GOOS=linux go build -a -installsuffix cgo -o server .

# Production stage
FROM scratch
COPY --from=builder /src/server /server
EXPOSE 8080
ENTRYPOINT ["/server"]
EOF
```

Build both versions:

```bash
docker build -f Dockerfile.single -t goapp:single .
docker build -f Dockerfile.multi -t goapp:multi .
```

Compare the sizes:

```bash
docker images | grep goapp
```

The multi-stage build will be around 6-10 MB compared to 800+ MB for the single-stage version.

Test the multi-stage version:

```bash
docker run -d --name go-multi -p 8080:8080 goapp:multi
curl http://localhost:8080
docker stop go-multi
docker rm go-multi
```

Clean up:

```bash
cd ~
rm -rf ~/go-multistage
```

### Python Application Example

Create a Python application example:

```bash
mkdir -p ~/python-multistage
cd ~/python-multistage
```

Create requirements file:

```bash
cat > requirements.txt << 'EOF'
flask==3.0.0
gunicorn==21.2.0
EOF
```

Create the application:

```bash
cat > app.py << 'EOF'
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello from Python multi-stage build!'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
EOF
```

Create multi-stage Dockerfile:

```bash
cat > Dockerfile << 'EOF'
# Build stage
FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Production stage
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY app.py .
ENV PATH=/root/.local/bin:$PATH
EXPOSE 5000
CMD ["gunicorn", "-b", "0.0.0.0:5000", "app:app"]
EOF
```

Build and test:

```bash
docker build -t pyapp:multi .
docker images | grep pyapp
docker run -d --name py-multi -p 5000:5000 pyapp:multi
curl http://localhost:5000
docker stop py-multi
docker rm py-multi
```

Clean up:

```bash
cd ~
rm -rf ~/python-multistage
```
