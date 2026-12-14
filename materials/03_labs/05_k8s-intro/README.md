<img src="./atuLogo2.jpg" height="200" align="centre"/>

# ATU Cloud Native Computing

# Lab: **Introduction to Kubernetes**

## Lab Objectives

In this lab you'll:

- Create and configure a local single-node Kubernetes cluster using Docker Desktop's built-in Kubernetes.
- Deploy containerized applications to Kubernetes
- Explore how Kubernetes manages application lifecycle, scaling, and healing
- Understand core Kubernetes concepts: Pods, Deployments, Services, and ReplicaSets

## Introduction

While Docker excels at running individual containers, managing multiple containers across hosts becomes complex. Kubernetes (k8s) solves this by providing automated deployment, scaling, and management of containerized applications.

Key challenges Kubernetes addresses:

- Automatic restart of failed containers
- Multi-server deployments and scaling
- Zero-downtime updates
- Service discovery and communication
- Load balancing and healing

Kubernetes lets you declare your desired application state, then automatically handles the implementation details - a core cloud native principle.

## Getting Started

Docker Desktop includes Kubernetes, which makes setup straightforward. We'll enable the built-in Kubernetes cluster.

### Enabling Kubernetes in Docker Desktop

1. Open Docker Desktop on your Windows VM

2. Click on the Settings/Preferences icon (gear icon in the top right)

3. Navigate to the **Kubernetes** section in the left sidebar

4. Check the box **Enable Kubernetes**

5. Click **Apply & Restart**

   This will take a few minutes as Docker Desktop:
   - Downloads the Kubernetes components
   - Starts a single-node Kubernetes cluster
   - Configures kubectl to communicate with your cluster

6. Wait for the Kubernetes indicator in the Docker Desktop status bar to show green (running)

### Verifying Your Kubernetes Setup

1. Open a terminal (PowerShell or WSL)

2. Verify your cluster is running:

   ```bash
   kubectl cluster-info
   ```

   You should see information about the Kubernetes control plane running at localhost.

3. Check the nodes in your cluster:

   ```bash
   kubectl get nodes
   ```

   You should see one node (docker-desktop) with STATUS "Ready".

4. Check that kubectl can communicate with the cluster:

   ```bash
   kubectl version
   ```

   You should see both client and server versions displayed.

### The Manual Approach (Discovery Exercise)

Let's try to manually implement some of the features Kubernetes provides using the catalog-service application we already containerised in a previous lab.

1. Navigate to your catalog-service project directory (where the Dockerfile lives)

2. Build the docker image:

   ```bash
   docker build -t catalog-service:1.0 .
   ```

3. Run three instances of the container manually on different ports:

   ```bash
   docker run -d --name catalog1 -p 8081:9091 catalog-service:1.0
   docker run -d --name catalog2 -p 8082:9091 catalog-service:1.0
   docker run -d --name catalog3 -p 8083:9091 catalog-service:1.0
   ```

4. Verify all three instances are running:

   ```bash
   docker ps
   ```

5. Test the instances (give Spring Boot application inside the container time to start up):

   ```bash
   curl localhost:8081/actuator/health
   curl localhost:8082/actuator/health
   curl localhost:8083/actuator/health
   ```

6. Now, let's simulate a container failure. Kill one of the containers:

   ```bash
   docker stop catalog2
   docker rm catalog2
   ```

7. Try accessing it again:

   ```bash
   curl localhost:8082/actuator/health
   ```

   The application is no longer available. In a production environment, someone or something would need to detect this failure and restart the container.

8. Manually restart the failed instance:

   ```bash
   docker run -d --name catalog2 -p 8082:9091 catalog-service:1.0
   ```

9. Clean up these containers:

   ```bash
   docker stop catalog1 catalog2 catalog3
   docker rm catalog1 catalog2 catalog3
   ```

## Your First Kubernetes Deployment

Instead of manually running containers, we'll tell Kubernetes what we want and let it handle the details.

### Preparing Your Image

With Docker Desktop, any image you've built locally is automatically available to Kubernetes.

1. Verify your catalog-service image is available:

   ```bash
   docker images | grep catalog-service
   ```

   You should see your `catalog-service:1.0` image listed.

### Creating a Deployment

A Deployment in Kubernetes describes the desired state of your application. Let's create one.

1. Create a file called `deployment.yaml` in your catalog-service directory:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: catalog-service-deployment
spec:
  replicas: 3
  selector:
    matchLabels:
      app: catalog-service
  template:
    metadata:
      labels:
        app: catalog-service
    spec:
      containers:
      - name: catalog-service
        image: catalog-service:1.0
        imagePullPolicy: Never
        ports:
        - containerPort: 8080   
```

2. Apply this deployment to your cluster:

   ```bash
   kubectl apply -f deployment.yaml
   ```

3. Watch as Kubernetes creates the Pods:

   ```bash
   kubectl get pods -w
   ```

   Press `Ctrl+C` to stop watching once all pods show STATUS "Running".

4. Get more details about the deployment:

   ```bash
   kubectl get deployment catalog-service-deployment
   ```

   You should see 3/3 replicas ready.

5. Look at the ReplicaSet that was created:

   ```bash
   kubectl get replicaset
   ```

   A ReplicaSet is what Kubernetes uses to maintain the desired number of Pod replicas.

### Understanding Pods

A Pod is the smallest deployable unit in Kubernetes. It's a wrapper around one or more containers.

1. List the Pods:

   ```bash
   kubectl get pods
   ```

   Note the names - Kubernetes generates unique names for each Pod.

2. Get detailed information about one Pod (replace `<pod-name>` with an actual pod name):

   ```bash
   kubectl describe pod <pod-name>
   ```

   Look through the output. You'll see:
   - The Node it's running on
   - The container image
   - Events showing how Kubernetes scheduled and started the Pod

3. Get the logs from a Pod:

   ```bash
   kubectl logs <pod-name>
   ```

## Experiencing Self-Healing

One of Kubernetes' most powerful features is self-healing. Let's see it in action.

1. First, get the list of running Pods and pick one:

   ```bash
   kubectl get pods
   ```

2. Delete one of the Pods:

   ```bash
   kubectl delete pod <pod-name>
   ```

3. Immediately list the Pods again:

   ```bash
   kubectl get pods
   ```

   You should see that Kubernetes is already creating a new Pod to replace the one you deleted. The ReplicaSet detected that the actual state (2 pods) didn't match the desired state (3 pods) and automatically created a replacement.

4. Check the age of the Pods:

   ```bash
   kubectl get pods
   ```

   You'll see that one Pod is newer than the others - this is the replacement that was automatically created.

**Reflection:** This is fundamentally different from Docker alone. With pure Docker, if a container stops, it stays stopped unless something manually restarts it. Kubernetes continuously monitors the actual state and takes action to match the desired state.

## Scaling Applications

Kubernetes makes scaling trivial. Instead of manually starting and stopping containers, you simply change the desired number of replicas.

1. Scale up to 5 replicas:

   ```bash
   kubectl scale deployment catalog-service-deployment --replicas=5
   ```

2. Watch the new Pods being created:

   ```bash
   kubectl get pods -w
   ```

3. Scale back down to 2 replicas:

   ```bash
   kubectl scale deployment catalog-service-deployment --replicas=2
   ```

4. Watch Kubernetes terminate the extra Pods:

   ```bash
   kubectl get pods -w
   ```

You can also edit the `deployment.yaml` file, change `replicas: 3` to any number, and reapply:

```bash
kubectl apply -f deployment.yaml
```

## Accessing Your Application

So far, our Pods are running but we can't access them from outside the cluster. Kubernetes provides Services to expose applications.

### Understanding the Network Problem

1. Get the IP address of one of your Pods:

   ```bash
   kubectl get pods -o wide
   ```

   Note the IP address in the "IP" column. These are internal cluster IPs.

2. Try to access a Pod directly (from your host machine, this will fail):

   ```bash
   http <pod-ip>:9091
   ```

   This doesn't work because Pod IPs are only accessible from within the cluster.

### Creating a Service

A Service provides a stable endpoint to access Pods, even as they're created and destroyed.

1. Create a file called `service.yaml`:

```yaml
  apiVersion: v1
  kind: Service
  metadata:
    name: catalog-service
  spec:
    type: LoadBalancer
    selector:
      app: catalog-service
    ports:
    - protocol: TCP
      port: 9001
      targetPort: 9001
```

2. Create the Service:

   ```bash
   kubectl apply -f service.yaml
   ```

3. Get information about the Service:

   ```bash
   kubectl get service catalog-service
   ```

   You should see `localhost` in the EXTERNAL-IP column (Docker Desktop provides this automatically).

4. Access your application's health check endpoint:

   ```bash
   http :9001/actuator/health
   ```

   Now try the root endpoint of the catalog-service:

   ```bash
   http :9001
   ```

5. Hit the endpoint multiple times to see load balancing in action:

   First, let's set up log monitoring to see which pods are handling requests. Split your terminal into multiple panes (or open additional terminal windows) and follow the logs of each pod:

   ```bash
   # Get the list of pods first
   kubectl get pods
   
   # In separate terminal panes, follow logs for each pod
   kubectl logs -f <pod-name-1>
   kubectl logs -f <pod-name-2>  
   kubectl logs -f <pod-name-3>
   ```

   Now, in your original terminal, run multiple requests:

   ```bash
   for i in {1..10}; do http :9001/actuator/health; done
   ```

   Watch the log outputs in your other terminal panes. You'll notice how Kubernetes automatically distributes (load-balances) your requests across the different Pods. Each pod should receive some of the requests, demonstrating Kubernetes' built-in load balancing.

## Zero-Downtime Deployments

Kubernetes can do rolling updates applications without downtime by gradually replacing old Pods with new ones. Let's see how. 

### Building a New Version

1. Make a small change to your catalog-service code. For example:
   - Change the  `atu.greeting` config parameter in `application.yml` to say "Welcome to the local book catalog on k8s!"

2. Rebuild your Docker image with a new tag:

```bash
docker build -t catalog-service:2.0 .
```

### Attempting a Zero-Downtime Update

1. Update `deployment.yaml` to use the new image:

```yaml
# Change this line:
  image: catalog-service:1.0
# To:
  image: catalog-service:2.0
```

2. Before applying the update, open a second terminal and start monitoring the application's availability:
   ```bash
   while true; do http --print=s :9001/actuator/health; sleep 0.5; done
   ```

   You should see continuous "200" responses (meaning the application is healthy).

3. In your first terminal, apply the update:

   ```bash
   kubectl apply -f deployment.yaml
   ```
4. Watch what happens in your monitoring terminal. You'll likely see some errors:
   - "000" (connection refused - the new container isn't ready yet)
   - "502" (bad gateway - the service tried to route to a container that's not ready)
   - "503" (service unavailable)
   
   Press `Ctrl+C` to stop monitoring once the errors stop.

5. Watch the Pod transitions:
   ```bash
   kubectl get pods -w
   ```
   
   You'll see new Pods appear and old ones terminate, but there's a problem...

### Understanding the Problem

Let's understand what just happened:

1. Kubernetes created a new Pod with version 2.0
2. The Pod's status immediately became "Running"
3. Kubernetes added the Pod to the Service's endpoint list
4. Kubernetes started terminating an old Pod
5. **But Spring Boot takes 20-30 seconds to actually start up!**
6. During that time, requests were sent to containers that weren't ready
7. Users got errors

Check how long your Pods have been running:
```bash
kubectl get pods
```

Look at the "AGE" column. The new Pods appear immediately available, but they're not actually serving requests yet.

**The core issue:** Kubernetes doesn't know anything about Spring Boot's startup time. It sees the container running and assumes the application is ready. This is a common problem with applications that have longer startup times.

### Observing the Startup Time

Let's see how long Spring Boot actually takes to start:

1. Delete one of your Pods to trigger a replacement:
   ```bash
   kubectl delete pod <pod-name>
   ```

2. Immediately start watching the logs of the new Pod:
   ```bash
   kubectl get pods  # Get the name of the new pod
   kubectl logs -f <new-pod-name>
   ```

3. Watch the Spring Boot startup logs. Look for messages like:
   - "Starting application..."
   - Various auto-configuration messages
   - "Started [Application] in X seconds"

4. Note how long it takes from the first log message to "Started". This is likely 20-30 seconds.

### Introducing Readiness Probes

A **readiness probe** tells Kubernetes whether a container is ready to accept traffic. Spring Boot Actuator provides a `/actuator/health` endpoint that's perfect for this.

Let's add a readiness probe to our deployment:

1. Update your `deployment.yaml`:
   ```yaml
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: catalog-service-deployment
   spec:
     replicas: 3
     selector:
       matchLabels:
         app: catalog-service
     template:
       metadata:
         labels:
           app: catalog-service
       spec:
         containers:
         - name: catalog-service
           image: catalog-service:2.0
           imagePullPolicy: Never
           ports:
           - containerPort: 9001
           readinessProbe:
             httpGet:
               path: /actuator/health
               port: 9001
             initialDelaySeconds: 20
             periodSeconds: 5
             timeoutSeconds: 2
             failureThreshold: 3
   ```

2. Apply the updated configuration:
   
   ```bash
   kubectl apply -f deployment.yaml
   ```

3. Watch the Pods carefully now:
   ```bash
   kubectl get pods -w
   ```
   
   **Notice something different?** The READY column shows "0/1" for new Pods initially, then changes to "1/1" only when Spring Boot finishes starting up!

### Understanding the Readiness Probe Configuration

Let's examine each field:

```yaml
readinessProbe:
  httpGet:
    path: /actuator/health      # The endpoint to check
    port: 9001                   # The port to check on
  initialDelaySeconds: 20        # Wait this long before first check
  periodSeconds: 5               # Check every 5 seconds
  timeoutSeconds: 2              # Each check must respond within 2 seconds
  failureThreshold: 3            # Must fail 3 times to be marked not ready
```

**Why these values?**
- `initialDelaySeconds: 20`: Spring Boot typically takes 15-30 seconds to start. We give it 20 seconds before even starting to check, avoiding unnecessary failed checks.
- `periodSeconds: 5`: Check every 5 seconds - frequent enough to detect readiness quickly, but not so frequent as to overwhelm the application.
- `timeoutSeconds: 2`: If the endpoint doesn't respond within 2 seconds, consider it failed.
- `failureThreshold: 3`: Must fail 3 consecutive checks before being marked not ready. This prevents brief network hiccups from removing healthy Pods.

### Testing Zero-Downtime Deployments (For Real This Time)

Now let's try the rolling update again with readiness probes configured:

1. Make another small change to your code (e.g. change the `atu.greeting` config item again) and build version 3.0:
   
   ```bash
   docker build -t catalog-service:3.0 .
   ```

2. Update `deployment.yaml` to use version 3.0:
   ```yaml
           image: catalog-service:3.0
   ```

3. Start monitoring application availability in a second terminal:
   ```bash
   ```bash
   while true; do http --print=s :9001/actuator/health; sleep 0.5; done
   ```
   ```

4. Apply the update:
   ```bash
   kubectl apply -f deployment.yaml
   ```

5. Watch the monitoring terminal. **You should see continuous "200" responses with no errors!**

6. In another terminal, watch the Pod transitions:
   ```bash
   kubectl get pods -w
   ```
   
   Observe the careful orchestration:
   - New Pod created: `Running` but `0/1` ready
   - After ~20-30 seconds: Pod becomes `1/1` ready
   - Only then: Old Pod begins terminating
   - This repeats for each replica

**What changed?**
- Kubernetes waits for the readiness probe to succeed before adding the Pod to the Service
- The Service never sends traffic to Pods that aren't ready
- Old Pods are only removed after new ones are confirmed ready
- Result: True zero-downtime deployment!

### Understanding Ready vs Running

There's an important distinction:

- **Running**: The container process is running (Docker's perspective)
- **Ready**: The application is ready to serve traffic (your application's perspective)

Check this distinction:
```bash
kubectl get pods
```

The READY column shows "1/1" only when your readiness probe succeeds. Before that, a Pod can be Running but not Ready.

### Liveness Probes: Handling Application Crashes

Readiness probes tell Kubernetes when an app is ready to serve traffic. **Liveness probes** tell Kubernetes if an app needs to be restarted.

Add a liveness probe to your deployment:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: catalog-service-deployment
spec:
  replicas: 3
  selector:
    matchLabels:
      app: catalog-service
  template:
    metadata:
      labels:
        app: catalog-service
    spec:
      containers:
      - name: catalog-service
        image: catalog-service:3.0
        imagePullPolicy: Never
        ports:
        - containerPort: 9001
        readinessProbe:
          httpGet:
            path: /actuator/health
            port: 9001
          initialDelaySeconds: 20
          periodSeconds: 5
          timeoutSeconds: 2
          failureThreshold: 3
        livenessProbe:
          httpGet:
            path: /actuator/health
            port: 9001
          initialDelaySeconds: 60
          periodSeconds: 10
          timeoutSeconds: 2
          failureThreshold: 3
```

Apply it:
```bash
kubectl apply -f deployment.yaml
```

**Key differences between readiness and liveness probes:**

| Aspect | Readiness Probe | Liveness Probe |
|--------|----------------|----------------|
| Purpose | Is the app ready for traffic? | Is the app still alive? |
| When it fails | Remove from load balancer | Restart the container |
| Initial delay | Shorter (20s) | Longer (60s) |
| Use when | App is starting up or temporarily overloaded | App is deadlocked or crashed |

**Why different initial delays?**
- Readiness: We want to know as soon as the app is ready (20 seconds)
- Liveness: We give much more time (60 seconds) because restarting a container is expensive and disruptive. We only want to restart if something is truly broken, not just slow to start.

### Testing Liveness Probes (Optional)

If you want to see liveness probes in action:

1. Get a shell into one of your Pods:
   ```bash
   kubectl exec -it <pod-name> -- /bin/bash
   ```

2. Find the process ID of the Java process and kill it with `kill -9 <pid>` (this simulates an application crash):

3. Exit the shell and watch what happens:
   ```bash
   kubectl get pods -w
   ```
 
   You'll see the Pod's RESTARTS count increment as Kubernetes automatically restarts the failed container.

## Understanding the Rolling Update Process

Now that we have readiness probes configured, let's take a closer look at how Kubernetes orchestrates rolling updates.

### Viewing Rollout History

Kubernetes keeps track of your deployment history:

```bash
kubectl rollout history deployment catalog-service-deployment
```

You'll see a list of revisions. Each time you update the deployment, Kubernetes creates a new revision.

Get details about a specific revision:
```bash
kubectl rollout history deployment catalog-service-deployment --revision=2
```

### Rolling Back

If a deployment goes wrong, Kubernetes can roll back to a previous version.

1. Roll back to the previous version:
   ```bash
   kubectl rollout undo deployment catalog-service-deployment
   ```

2. Watch the rollback:
   ```bash
   kubectl rollout status deployment catalog-service-deployment
   ```

3. Verify which image version is now running:
   ```bash
   kubectl describe deployment catalog-service-deployment | grep Image
   ```

4. You can also roll back to a specific revision:
   ```bash
   kubectl rollout undo deployment catalog-service-deployment --to-revision=1
   ```

<!-- ### Pausing and Resuming Rollouts

Sometimes you want to update the deployment configuration but not trigger an immediate rollout:

```bash
# Pause rollouts
kubectl rollout pause deployment catalog-service-deployment

# Make multiple changes
kubectl set image deployment catalog-service-deployment catalog-service=catalog-service:4.0

# Resume when ready
kubectl rollout resume deployment catalog-service-deployment
```

This is useful when you need to make several changes and want them all applied in a single rollout. -->

## Exploring Kubernetes Objects

Let's explore what Kubernetes has created for us.

1. Get all resources in the default namespace:
   ```bash
   kubectl get all
   ```
   
   This shows all the major resources: Pods, Services, Deployments, and ReplicaSets.

2. Get more detailed information in YAML format:
   ```bash
   kubectl get deployment catalog-service-deployment -o yaml
   ```
   
   Look through this output. You'll see both the configuration you specified and the status information Kubernetes has added.

3. Get information about resource usage:
   ```bash
   kubectl top pods
   ```
   
   This shows CPU and memory usage for your Pods. Note: It may take a minute or two for metrics to become available after first enabling Kubernetes.

4. Describe your Service to see how it routes traffic:
   ```bash
   kubectl describe service catalog-service
   ```
   
   Look at the "Endpoints" field - these are the Pod IPs that the Service is routing to.

## Understanding the Kubernetes Architecture

Now that you've seen Kubernetes in action, let's explore how it works.

1. View the components running in Kubernetes itself:
   ```bash
   kubectl get pods -n kube-system
   ```
   
   These are the components that make Kubernetes work:
   - `kube-apiserver`: The API that kubectl talks to
   - `etcd`: Stores all cluster data
   - `kube-scheduler`: Decides which node to run Pods on
   - `kube-controller-manager`: Runs controllers that handle replication, node management, etc.
   - `kube-proxy`: Handles networking for Services
   - `coredns`: Provides DNS services within the cluster

2. View the actual containers running on your system:
   ```bash
   docker ps
   ```
   
   You'll see Docker containers for both:
   - The Kubernetes system components (kube-apiserver, etcd, etc.)
   - Your catalog-service Pods
   
   This shows that Pods are actually just Docker containers with additional Kubernetes management around them.

## Declarative vs. Imperative

Kubernetes supports two approaches for managing resources.

**Imperative** (commands):
```bash
kubectl create deployment catalog-service --image=catalog-service:1.0
kubectl scale deployment catalog-service --replicas=3
kubectl expose deployment catalog-service --type=LoadBalancer --port=80 --target-port=8080
```

**Declarative** (YAML files):
```bash
kubectl apply -f deployment.yaml
kubectl apply -f service.yaml
```

The declarative approach is preferred for production because:
- Configuration is version-controlled
- Changes are reviewable
- The desired state is explicit
- It's easier to reproduce environments
- You can apply multiple configurations at once

## Cleaning Up

1. Delete the Service:
   ```bash
   kubectl delete service catalog-service
   ```

2. Delete the Deployment (this also deletes the ReplicaSet and Pods):
   ```bash
   kubectl delete deployment catalog-service-deployment
   ```

3. Verify everything is cleaned up:
   ```bash
   kubectl get all
   ```

4. If you want to completely disable Kubernetes in Docker Desktop:
   - Open Docker Desktop Settings
   - Go to the Kubernetes section
   - Uncheck "Enable Kubernetes"
   - Click "Apply & Restart"

To re-enable Kubernetes later, simply check the box again.

## Conclusion

In this lab, you've experienced the fundamental shift that Kubernetes represents in application deployment. Instead of manually managing containers, you've declared the desired state of your application and let Kubernetes handle the implementation details.

Key concepts you've explored:

- **Pods**: The basic unit of deployment, wrapping one or more containers
- **Deployments**: Declare the desired state of your application (image, replicas, etc.)
- **ReplicaSets**: Maintain the desired number of Pod replicas
- **Services**: Provide stable endpoints and load balancing for Pods
- **Self-healing**: Kubernetes automatically replaces failed Pods
- **Scaling**: Change the number of replicas with a single command
- **Rolling updates**: Update applications without downtime
- **Rollbacks**: Easily revert to previous versions

These capabilities make Kubernetes essential for modern cloud native applications. By abstracting away the complexity of container orchestration, Kubernetes allows developers to focus on their applications rather than infrastructure management.
