# Cloud Native Computing (COMP09034): Study Notes

- **Exam:** Thursday 17 December, 15:00–17:00. Closed book. Answer 3 questions, 50 marks each, about 40 minutes per question.
- **Practice:** [sample paper with worked answers](SAMPLE_EXAM_QA.md)

| Priority | Sections |
|---|---|
| ★★★ Explain and draw from memory | [2 Cloud native](#2-cloud-native) · [4 Containers](#4-virtualisation-and-containers) · [6 Kubernetes](#6-kubernetes) · [7 Observability](#7-observability) · [8 CI/CD and GitOps](#8-cicd-and-gitops) |
| ★★ Explain and compare | [3 Configuration](#3-configuration) · [5 Docker in practice](#5-docker-networking-storage-and-compose) · [9 AWS](#9-aws-architectures) · [10 Labs](#10-labs) |
| ★ Know the definitions | [1 Cloud foundations](#1-cloud-foundations) |

**New to the subject?** Sections 1 to 9 each open with **Key definitions**. Read these first, then the diagrams and explanations.

Sections 1 to 9 each end with a **Remember** line. Revise those and [section 11](#11-exam-checklist) last.

![How the course fits together](figures/img/00-course-map.png)

**The course in one paragraph:** At cloud scale, failure and change are constant. Applications are therefore packaged as containers, configured from outside the image, run by Kubernetes, observed through telemetry, and released through automated pipelines.

---

## 1. Cloud Foundations

### Key definitions

| Term | Definition |
|---|---|
| **Server** | A computer that provides a service to other computers over a network |
| **Client** | A program or device that requests a service, such as a browser |
| **Data centre** | A building that houses many servers with power, cooling and networking |
| **Operating system (OS)** | Software that manages a computer's hardware and runs programs, such as Linux |
| **Kernel** | The core of the OS; it controls CPU, memory and devices |
| **Process** | A program that is currently running |
| **Runtime** | Software an application needs in order to run, such as the Java runtime |
| **Infrastructure** | The servers, storage and networks that applications run on |
| **Provision** | To create and prepare a resource, such as a server, for use |
| **Deploy** | To install and start a version of an application in an environment |
| **Environment** | A place where the application runs: development, test or production (real users) |
| **Virtualisation** | Using software to divide one physical machine into several isolated ones |
| **Multi-tenancy** | Several customers sharing the same system while kept separate |
| **Business logic** | The code that does the organisation's actual work, such as processing an order |
| **Region** | A geographic area where a cloud provider has data centres |
| **Availability Zone (AZ)** | An isolated location inside a Region, made of one or more data centres |
| **NIST** | US National Institute of Standards and Technology; source of the standard cloud definition |

### Core ideas

**Cloud computing (NIST):** on-demand network access to a shared pool of configurable computing resources that can be provisioned and released quickly with minimal management effort.

![Timeline from mainframes to cloud native](figures/img/1a-cloud-timeline.png)

| Essential characteristic | Meaning |
|---|---|
| On-demand self-service | Users provision resources without contacting the provider |
| Broad network access | Services are reachable over the network from any device |
| Resource pooling | Many customers share the same hardware |
| Rapid elasticity | Capacity grows and shrinks quickly with demand |
| Measured service | Usage is metered and billed |

**Business case:** no up-front hardware (capital cost becomes operating cost), no overprovisioning for peak load, global reach, and more time for business logic.

### Service models

The models differ in who manages each layer. Moving from IaaS to SaaS, you manage less and control less.

![Who manages what in each service model](figures/img/1b-service-models.png)

| Model | You manage | Example |
|---|---|---|
| **IaaS** (Infrastructure as a Service) | OS, runtime, application, data | Amazon EC2 (virtual machines) |
| **CaaS** (Containers as a Service) | Containers and application | Amazon EKS, Amazon ECS |
| **PaaS** (Platform as a Service) | Application and data | Heroku, Elastic Beanstalk |
| **FaaS** (Function as a Service) | Function code | AWS Lambda |
| **SaaS** (Software as a Service) | Your data and settings | Gmail |

### Deployment models

- **Public:** provider-owned and shared by many customers.
- **Private:** used by one organisation; more control, higher cost.
- **Hybrid:** public and private clouds connected.
- **Multi-cloud:** several public providers; less lock-in, more complexity.

**Remember:** IaaS → CaaS → PaaS → FaaS → SaaS: at each step the provider manages more and you control less.

---

## 2. Cloud Native

### Key definitions

| Term | Definition |
|---|---|
| **Distributed system** | Several computers that work together over a network as one system |
| **Instance / replica** | One running copy of an application |
| **API** | A defined way for one program to request something from another |
| **Monolith** | An application built and deployed as one unit |
| **Microservice** | A small, independently deployed service that provides one business capability |
| **Service mesh** | An infrastructure layer that manages, secures and observes traffic between services |
| **Declarative** | Stating the result you want, not the steps to reach it |
| **Load balancer** | A component that spreads requests across several instances |
| **Latency** | The time taken to respond to a request |
| **Redundancy** | Running extra copies so that one failure does not stop the service |
| **Fault tolerance** | The ability to keep working when a part fails |
| **Elasticity** | Automatic adjustment of resources to demand |
| **Cascading failure** | A failure in one component that causes failures in others |
| **Timeout / retry** | Stopping a wait after a set time / trying a failed request again |
| **DevOps** | Development and operations working together, supported by automation |
| **Auto-scaling** | Adding or removing instances automatically as load changes |
| **Session** | Data kept about one user's current visit, such as a shopping basket |
| **CNCF** | Cloud Native Computing Foundation; the organisation that hosts Kubernetes |

### Core ideas

**Definition (CNCF):** cloud native technologies let organisations build and run scalable applications in dynamic environments such as public, private and hybrid clouds. Containers, microservices, service meshes, immutable infrastructure and declarative APIs are typical examples. The resulting systems are loosely coupled, resilient, manageable and observable. With automation, engineers can make high-impact changes frequently and predictably.

![Platforms and practices produce properties](figures/img/2b-three-ps.png)

**Three Ps:** **platforms** (cloud, containers, Kubernetes) and **practices** (DevOps, CI/CD, microservices) produce the **properties** below.

### Why it is needed

- **Failure is normal.** With 10,000 servers that each average 30 years between failures, about one fails every day. Fault tolerance must be in the software.
- **Users expect more.** They expect zero downtime, frequent new features and support for many devices. Connected devices also produce very large volumes of data.

### The five properties

![Five properties mapped to patterns](figures/img/2c-five-properties.png)

| Property | Meaning | How it is achieved | Example |
|---|---|---|---|
| **Scalable** | Handles changing load by adding or removing resources | Stateless instances, load balancer, auto-scaling | Kubernetes adds Pods when CPU rises |
| **Loosely coupled** | Components change, scale and fail independently | Stable APIs, messaging, separate data stores | Orders go to a queue, not directly to billing |
| **Resilient** | Keeps working when parts fail, then recovers | Redundancy, timeouts, retries, circuit breakers | A crashed container is restarted |
| **Manageable** | Behaviour changes without code changes | External configuration, declarative state, automation | A feature flag is changed in Git |
| **Observable** | Internal state can be inferred from outputs | Correlated metrics, logs and traces | A trace identifies the slow service |

**Why they matter more at global scale:** more components mean constant failure (resilience). Load varies by region and time (scalability). Many teams release independently (loose coupling). No one person understands the whole system (observability, manageability).

### Supporting concepts

- **Horizontal scaling** adds instances and improves redundancy. **Vertical scaling** uses a bigger machine, which has a size limit.
- **Stateless:** sessions and data are kept in a database or cache, so any replica can serve any request.
- **Immutable infrastructure:** running servers are never patched; they are replaced with a new version.
- **Circuit breaker:** stops calls to a failing dependency for a period, which prevents cascading failure.
- **Graceful degradation:** core functions continue when a non-critical service is down.

### Deploying for failure

![Failure scopes: single AZ, multi-AZ, multi-region](figures/img/2a-failure-scopes.png)

| Deployment | Survives the loss of |
|---|---|
| Several servers, one AZ | A server |
| Several AZs, one region | An AZ |
| Several regions | A region |

**Case study:** in September 2015, a fault in DynamoDB (an AWS database service) in the US-East-1 Region cascaded to other services and took down major sites. Netflix was affected but recovered quickly, because it was designed to run across regions.

**Remember:** for each property, write *meaning → mechanism → example*.

---

## 3. Configuration

### Key definitions

| Term | Definition |
|---|---|
| **Artifact** | The packaged output of a build, such as a JAR file or container image |
| **Immutable** | Never changed after creation; replaced by a new version instead |
| **Environment variable** | A named value given to a process from outside its code |
| **Credential / secret** | Sensitive data that grants access, such as a password or API key |
| **Feature flag** | A setting that turns a feature on or off without new code |
| **Git** | A version control system that records every change to files |
| **Repository** | A Git-managed store of files and their history |
| **Pull request** | A proposed change that others review before it is merged |
| **Backing service** | An external service the application uses, such as a database |
| **Spring Boot** | A Java framework for building applications that run on their own |
| **Actuator** | The Spring Boot module that provides health, metrics and management endpoints |
| **Exponential backoff** | Waiting longer after each failed retry |
| **Fail fast** | Stopping immediately with an error when something essential is missing |

### Core ideas

**Configuration** is everything that varies between deployments: URLs, credentials, feature flags, timeouts. It must be kept outside the code.

**Test:** could the code be made public now without exposing a credential?

### Build once, configure per environment

![Build, release, run](figures/img/3a-build-release-run.png)

1. **Build:** create one immutable image.
2. **Release:** combine the image with one environment's configuration.
3. **Run:** start that release.

Development, test and production run the same image, so a configuration change needs no rebuild.

### The 15-factor app

The **15-factor app** is a checklist of 15 rules for building applications that run well in the cloud. The first 12 came from **Heroku**, a cloud platform company. Three were added later:

- **API first:** design the API before writing the code behind it.
- **Telemetry:** build in metrics, logs and traces from the start.
- **Authentication and authorisation:** check who the user is, and what they may do.

The most important of the original 12 are below. The numeral is the rule's number in that list.

| Factor | Rule | Why |
|---|---|---|
| Codebase (I) | Keep one codebase and deploy it to every environment | Every environment comes from the same source |
| Config (III) | Keep configuration outside the code | No rebuild for each environment; no secrets in code |
| Build, release, run (V) | Keep the three stages separate | Each release can be traced and rolled back |
| Processes (VI) | Keep no user data inside the running process | Any instance can be replaced or added |
| Disposability (IX) | Start fast and shut down cleanly | Scaling and recovery are quick |
| Dev/prod parity (X) | Keep development and production similar | Fewer faults that appear only in production |
| Logs (XI) | Write logs to standard output (stdout), not to local files | The platform can collect them centrally |

### Spring Boot

![Spring property precedence](figures/img/3b-spring-config-precedence.png)

- **Precedence:** command-line arguments > environment variables > profile-specific files > default `application.yml`.
- **Profiles** add environment-specific values: `--spring.profiles.active=prod` loads `application-prod.yml`.
- **Relaxed binding** accepts different name styles: the environment variable `ATU_GREETING` sets the property `atu.greeting`.
- **`@ConfigurationProperties`** binds related properties to a typed object.

### Centralised configuration

With many services and environments, local files drift apart, changes are repeated in many places, and there is no audit trail. A **Config Server** solves this by serving configuration from one Git repository at `/{application}/{profile}`.

![Spring Cloud Config Server](figures/img/3c-config-server.png)

- **Consistency:** one source of truth.
- **Audit and rollback:** Git history and pull-request review.
- **Runtime updates:** calling `POST /actuator/refresh` reloads values in components marked `@RefreshScope`, without a restart.
- **Security:** encrypted values or a dedicated secret store.

**Risk:** the server becomes a critical dependency. Run several instances and retry with exponential backoff. Then either fail fast or use a local fallback.

**Remember:** same image everywhere, different configuration.

---

## 4. Virtualisation and Containers

### Key definitions

| Term | Definition |
|---|---|
| **Virtual machine (VM)** | A software-based computer with its own operating system |
| **Hypervisor** | Software that creates and runs virtual machines |
| **Host / guest** | The machine that provides the resources / the VM that runs on it |
| **Container** | An isolated process packaged with everything it needs except the kernel |
| **Docker** | A platform for building, distributing and running containers |
| **Dockerfile** | A text file of instructions for building an image |
| **Layer** | A set of file changes in an image; layers are stacked, cached and shared |
| **Tag** | A label that identifies a version of an image |
| **Daemon** | A program that runs continuously in the background, such as `dockerd` |
| **OCI** | Open Container Initiative; defines standard formats for images and runtimes |
| **Multi-stage build** | Building in one image, then copying only the result into a smaller one |
| **Root filesystem** | The complete set of files and folders that a process sees |
| **Legacy application** | An older system that is still in use |

### Core ideas

**Why isolate processes:** stability, fair use of resources, multi-tenancy and security.

### Virtual machines and containers

A **VM** virtualises hardware and boots its own OS and kernel. A **container** virtualises the operating system and shares the host kernel. The other differences follow from this.

![Virtual machines vs containers](figures/img/4a-vm-vs-container.png)

| | Virtual machine | Container |
|---|---|---|
| Contains | Guest OS, kernel, application | Application and libraries |
| Typical size | Gigabytes | Megabytes |
| Start-up | Tens of seconds to minutes | Milliseconds to seconds |
| Overhead | High; tens per host | Low; hundreds per host |
| Isolation | Strong (hypervisor) | Weaker (shared kernel) |
| Best for | Different OSs, strong isolation, legacy applications | Microservices, fast scaling, CI/CD |

**Hypervisors:** Type 1 runs on hardware (ESXi, Xen, KVM). Type 2 runs on a host OS (VirtualBox).

**In practice** they are often combined: cloud providers usually run containers inside VMs.

### How container isolation works

A container is a Linux process with three additions:

- **Namespaces** limit what it can **see**: processes, network, mounts, hostname, inter-process communication (IPC), users.
- **cgroups** limit what it can **use**: CPU, memory, I/O, number of processes.
- **An image** provides its root filesystem.

![Namespaces and cgroups](figures/img/4b-namespaces-cgroups.png)

**Lab evidence:** on a Linux host, `uname -r` shows the same kernel inside and outside a container, while `/etc/os-release` can differ.

### Docker

- **Image:** a read-only template built from layers.
- **Container:** a running instance of an image with a thin writable layer.
- **Registry:** stores and distributes images (Docker Hub, GitHub Container Registry, Amazon ECR).

![What happens on docker run](figures/img/4c-docker-architecture.png)

**`docker run` sequence:** CLI → `dockerd` (Docker API) → `containerd` (container lifecycle) → `runc` (creates namespaces and cgroups, starts the process).

The **OCI** image and runtime standards let Kubernetes run Docker-built images on containerd.

### Dockerfile

| Instruction | Purpose |
|---|---|
| `FROM` | Set the base image |
| `WORKDIR`, `COPY` | Set the directory; add files |
| `RUN` | Execute a command during the build |
| `ARG` / `ENV` | Build-time variable / variable that persists at runtime |
| `EXPOSE` | Document a port without publishing it |
| `USER` | Set the user that runs the process |
| `ENTRYPOINT`, `CMD` | Set the start command and its defaults |

![Image layers and build cache](figures/img/4d-image-layers.png)

**Layer caching:** when a layer changes, every later layer is rebuilt. Install dependencies before copying source code.

**Good practice:** use a small base image, a multi-stage build, a non-root user, and a version or commit SHA as the tag. Spring Boot also supports layered JARs, and Buildpacks create images without a Dockerfile.

**Remember:** namespaces control what a process *sees*; cgroups control what it *uses*.

---

## 5. Docker Networking, Storage and Compose

### Key definitions

| Term | Definition |
|---|---|
| **IP address** | The number that identifies a device on a network |
| **Port** | A number that identifies a specific service on a device, such as 443 for HTTPS |
| **DNS** | The system that translates names into IP addresses |
| **NAT** | Network Address Translation; replaces one IP address with another as traffic passes |
| **Bridge network** | A virtual network that connects containers on one host |
| **Least privilege** | Giving each component only the access it needs |
| **Defence in depth** | Using several layers of security, so one failure does not expose everything |
| **Three-tier application** | An application split into web (interface), API (logic) and database (data) |
| **Volume** | Storage that exists independently of a container |
| **Health check** | A repeated test of whether a service is working |
| **YAML** | A readable text format used for configuration files |
| **Mount** | Storage from outside the container made available at a path inside it |
| **Loopback** | A network address (`localhost`) that reaches only the machine or container itself |

### Networking

| Network | Behaviour |
|---|---|
| Default bridge | Single host; no DNS by container name |
| **User-defined bridge** | DNS by container name; better isolation |
| Host | Shares the host network; no network isolation |
| None | Loopback only |
| Overlay | Connects containers across hosts |
| `container:<name>` | Shares another container's network, as in a Pod |

- `-p host_port:container_port` publishes a port on the host.
- Outbound traffic uses NAT (masquerading) to replace the container's private IP.

### Least-privilege design

![Three-tier Docker networks](figures/img/5a-docker-three-tier-networks.png)

| Container | Network | Access |
|---|---|---|
| Web | `frontend-net` | Only published port |
| API | `frontend-net` and `backend-net` | Only link between the tiers |
| Database | `backend-net` (internal) | No published port, no internet |

**Reasoning:** a compromised web container has no direct route to the database. This is defence in depth.

### Storage

The writable layer is deleted with the container, so persistent data needs a mount.

![Volumes, bind mounts, tmpfs](figures/img/5b-docker-storage.png)

- **Named volume:** managed by Docker; suited to databases.
- **Bind mount:** a host path; suited to development.
- **tmpfs:** memory only; suited to temporary or sensitive data.

### Docker Compose

Compose defines a multi-container application in one YAML file and starts it with `docker compose up -d`.

![depends_on vs healthcheck](figures/img/5c-compose-healthcheck.png)

By default, `depends_on` controls start order only. To wait until a service is ready, add a `healthcheck` and `condition: service_healthy`.

**Remember:** running does not mean ready.

---

## 6. Kubernetes

### Key definitions

| Term | Definition |
|---|---|
| **Orchestration** | Automatic placement, scaling and recovery of containers across machines |
| **Cluster** | A group of machines managed as one system |
| **Node** | One machine in a cluster |
| **Desired state** | The declared target state of a system, such as "3 replicas" |
| **Controller** | A program that keeps actual state matched to desired state |
| **Reconciliation** | The continuous correction of actual state towards desired state |
| **Manifest** | A YAML file that describes Kubernetes objects |
| **kubectl** | The command-line tool for Kubernetes |
| **Scheduling** | Choosing the node on which a Pod runs |
| **Service discovery** | Finding a service by name although its address changes |
| **Self-healing** | Automatic detection and replacement of failed parts |
| **Probe** | A health test that the kubelet runs on a container |
| **HorizontalPodAutoscaler** | The object that changes the number of Pods based on load |

### Core ideas

Docker on one host is a single point of failure and needs manual scaling. **Kubernetes** runs containers across a cluster and automates scheduling, service discovery, load balancing, scaling, self-healing and rolling updates.

### Architecture

The **control plane** makes decisions; **worker nodes** run the workloads.

![Kubernetes cluster architecture](figures/img/6a-k8s-architecture.png)

| Control plane | Responsibility |
|---|---|
| **kube-apiserver** | Entry point for all requests; authenticates, authorises and validates; the only component that accesses etcd |
| **etcd** | Consistent key-value store for all cluster state |
| **kube-scheduler** | Assigns new Pods to suitable nodes |
| **kube-controller-manager** | Runs the controllers that maintain desired state |
| **cloud-controller-manager** | Manages cloud load balancers, routes and nodes |

| Worker node | Responsibility |
|---|---|
| **kubelet** | Starts Pods, runs probes, reports status |
| **kube-proxy** | Directs Service traffic to Pods |
| **Container runtime** | Runs containers (containerd, CRI-O) |

### Objects

![Kubernetes objects](figures/img/6b-k8s-objects.png)

| Object | Purpose |
|---|---|
| **Pod** | Smallest deployable unit; its containers share an IP and volumes; replaceable |
| **ReplicaSet** | Keeps a set number of identical Pods running |
| **Deployment** | Manages ReplicaSets, rolling updates and rollbacks |
| **Service** | Stable address that load-balances across ready Pods |
| **ConfigMap / Secret** | Supplies configuration; Secrets are base64-encoded, not encrypted by default |
| **Namespace** | Divides a cluster into logical areas (not the same as a Linux namespace) |

**Labels and selectors** connect objects: a Service finds its Pods by label, not by name.

**Service types:** ClusterIP (internal, default), NodePort (port on every node), LoadBalancer (cloud load balancer), ExternalName (DNS alias).

### Declarative model

- **Imperative:** specify each action, such as `kubectl scale`.
- **Declarative:** describe the desired state in YAML and run `kubectl apply -f`.

![Reconcile loop](figures/img/6c-reconcile-loop.png)

Controllers continuously **observe** the actual state, **compare** it with the desired state, and **act** to remove the difference. This **reconcile loop** underlies self-healing, scaling and GitOps.

### Self-healing

![Self-healing sequence](figures/img/6d-self-healing-sequence.png)

**Container failure:** the kubelet restarts the container in the same Pod. Repeated failures lead to increasing delays (`CrashLoopBackOff`).

**Pod or node failure:**

1. If a node stops responding, the node controller marks it `NotReady` and its Pods are evicted.
2. The ReplicaSet controller detects too few Pods and creates a replacement.
3. The scheduler assigns the new Pod to a healthy node.
4. That node's kubelet starts it through the container runtime.
5. The Service sends traffic once the Pod is ready.

### Probes

![Readiness vs liveness probes](figures/img/6e-probes.png)

| Probe | Question | On failure |
|---|---|---|
| **Readiness** | Can it accept traffic? | Pod receives no Service traffic; no restart |
| **Liveness** | Is it still working? | Container is restarted |
| **Startup** | Has it finished starting? | Container is restarted; other probes wait until this one passes |

### Rolling updates

![Rolling update](figures/img/6f-rolling-update.png)

A new ReplicaSet grows while the old one shrinks. `maxSurge` limits extra Pods and `maxUnavailable` limits missing Pods. With correct readiness probes, users see no downtime. `kubectl rollout undo` restores the previous version.

**Essential commands:** `kubectl apply -f`, `get pods`, `describe pod`, `logs`, `scale`, `rollout status`, `rollout undo`.

**Remember:** Deployment → ReplicaSet → Pod. Observe → compare → act.

---

## 7. Observability

### Key definitions

| Term | Definition |
|---|---|
| **Telemetry** | Data a system emits about its behaviour: metrics, logs and traces |
| **Instrumentation** | Adding code or tools that produce telemetry |
| **Span** | One timed operation within a trace |
| **Trace ID** | A unique identifier shared by all spans of one request |
| **Structured log** | A log entry with named fields, usually JSON, that can be searched |
| **Threshold / alert** | A set limit / the notification sent when it is crossed |
| **Percentile** | The value below which a given share of results fall; p95 = 200 ms means 95% of requests took 200 ms or less |
| **Cardinality** | The number of distinct label combinations in a metric; high values are costly |
| **Scrape** | Collecting metrics by requesting them at regular intervals |
| **Prometheus** | A system that collects and stores metrics |
| **Loki / Tempo** | Storage systems for logs / traces |
| **Grafana** | A tool for dashboards, queries and alerts |
| **OpenTelemetry (OTel)** | An open standard and toolset for producing and sending telemetry |

### Core ideas

**Observability** is the ability to infer a system's internal state from its external outputs. The term comes from control theory.

![Monitoring vs observability](figures/img/7a-monitoring-vs-observability.png)

| | Monitoring | Observability |
|---|---|---|
| Addresses | **Known unknowns**: questions chosen in advance | **Unknown unknowns**: questions that arise later |
| Example | Is CPU above 80%? | Why are only German iOS users slow? |
| Shows | **That** something is wrong | **Why** it is wrong |
| Uses | Fixed dashboards and thresholds | Rich, correlated telemetry |

The two work together: monitoring raises the alert, and observability lets you find the cause.

**Why microservices need it:** one request crosses many services, Pods are short-lived, and local logs may disappear with them.

### Three pillars

![Three pillars](figures/img/7b-three-pillars.png)

| Pillar | Content | Best for |
|---|---|---|
| **Metrics** | Numeric measurements over time | Alerts and trends |
| **Logs** | Timestamped events, ideally structured JSON with a trace ID | Detail and context |
| **Traces** | The path of one request, made of timed **spans** | Locating delay or failure |

- **Metric types:** a *counter* only increases (use `rate()`), a *gauge* rises and falls, and a *histogram* groups values into buckets for percentiles.
- **RED method:** three measures for every service: **R**ate (requests per second), **E**rrors (failed requests) and **D**uration (time taken).
- **Percentiles:** p95 and p99 reveal slow requests that an average hides.
- **Context propagation:** the standard `traceparent` HTTP header carries the trace ID between services.

### Investigation workflow

![Correlation workflow](figures/img/7c-correlation-workflow.png)

**Metric** raises an alert → **logs** for that period provide a trace ID → **trace** shows the responsible service.

### Lab stack (LGTM)

LGTM stands for Loki, Grafana, Tempo and Mimir. The lab uses Prometheus for metrics.

![LGTM telemetry pipeline](figures/img/7d-lgtm-pipeline.png)

| Signal | Path | Query language |
|---|---|---|
| Metrics | Micrometer (Java metrics library) → Prometheus (pulls from `/actuator/prometheus`) | PromQL |
| Logs | JSON logs → Loki | LogQL |
| Traces | OpenTelemetry → Tempo (pushed using OTLP, its transfer protocol) | TraceQL |

**Grafana** queries all three and provides dashboards and alerts.

**Remember:** metrics show *that*, traces show *where*, logs help explain *why*.

---

## 8. CI/CD and GitOps

### Key definitions

| Term | Definition |
|---|---|
| **CI/CD** | Continuous Integration and Continuous Delivery or Deployment |
| **Pipeline** | An automated sequence of steps from code change to release |
| **Commit** | A saved change in Git, identified by a unique code (SHA) |
| **Main branch** | The shared, current version of the code |
| **Build** | Turning source code into a runnable artifact |
| **Unit test** | An automated test of one small part of the code |
| **Vulnerability scan** | An automated search for known security weaknesses |
| **Release** | Making a version available to users |
| **Rollback** | Returning to a previous working version |
| **Drift** | A difference between the actual and the declared state |
| **GitOps agent** | Software in the cluster that applies the state stored in Git, such as Argo CD or Flux |

### Continuous Integration

Developers merge small changes into the main branch at least daily. Each push triggers an automated build and test.

| Problem | How CI helps |
|---|---|
| Large, difficult merges | Small, frequent integration |
| Bugs found weeks later | Feedback within minutes |
| "Works on my machine" | Clean, standard build environment |
| Unreliable manual builds | Repeatable automated steps |

### Delivery and deployment

![Delivery vs deployment](figures/img/8b-delivery-vs-deployment.png)

- **Continuous Delivery:** every change is ready for production; a person approves the release.
- **Continuous Deployment:** every change that passes the tests is released automatically.

### Pipeline

![CI/CD with GitOps](figures/img/8a-cicd-gitops-pipeline.png)

1. **Commit stage:** compile, test and scan for vulnerabilities; stop on failure.
2. **Package stage:** build the image and tag it with the commit SHA.
3. **Registry:** store the versioned image. This is the hand-off point between CI and runtime.
4. **Deploy:** promote the same image through each environment.

Avoid `latest` in production because it can change and cannot be traced to a commit. To roll back, redeploy the previous tag.

**Release strategies:** *rolling* replaces instances gradually, *blue-green* switches traffic between two environments, and *canary* sends a small share of traffic to the new version first.

**GitHub Actions:** an **event** triggers a **workflow**, which contains **jobs**. Each job runs on a **runner** and consists of **steps**. Jobs run in parallel unless linked by `needs`.

### GitOps

Git is the single source of truth for the desired state of the system. Four principles apply:

1. **Declarative:** the desired state is described, not scripted.
2. **Versioned and immutable:** every change is a Git commit.
3. **Pulled automatically:** an agent retrieves the state from Git.
4. **Continuously reconciled:** the agent corrects **drift** between Git and the cluster.

![Push vs pull](figures/img/8c-push-vs-pull.png)

| | Push-based CD | Pull-based GitOps |
|---|---|---|
| Deployed by | External CI server | Agent inside the cluster (Argo CD, Flux) |
| Cluster credentials | Held by the CI server | Not needed by CI |
| Manual changes | May go unnoticed | Detected; reverted if self-heal is on |
| Rollback | Redeploy through the pipeline | `git revert` |

**Argo CD options:** *auto-sync* applies changes from Git, *prune* deletes resources removed from Git, and *self-heal* reverts manual changes.

**Remember:** CI builds the image; Git declares the state; the agent deploys it.

---

## 9. AWS Architectures

### Key definitions

| Term | Definition |
|---|---|
| **AWS** | Amazon Web Services, a public cloud provider |
| **Coupling** | The degree to which components depend on each other |
| **Synchronous** | The caller waits for the reply |
| **Asynchronous** | The caller sends a message and continues without waiting |
| **Message queue** | A store that holds messages until a consumer processes them |
| **Producer / consumer** | The component that sends messages / the one that processes them |
| **Publish/subscribe** | One message is sent to a topic and delivered to every subscriber |
| **Idempotent** | Repeating an operation has the same effect as doing it once |
| **Event-driven** | Code runs in response to an event, such as a file upload |
| **Serverless** | The provider runs and scales the servers; you supply code or containers |
| **API Gateway** | A managed entry point that receives API requests and routes them to services |
| **IAM** | Identity and Access Management; controls who or what may access AWS resources |
| **S3** | AWS object storage for files |
| **DynamoDB** | AWS managed NoSQL database; its *streams* report data changes |
| **EC2** | AWS virtual machines |

### Loose coupling

Tightly coupled components call each other directly, so delays and failures spread. An intermediary separates them: a load balancer or API Gateway for synchronous calls, and a queue or topic for asynchronous messages.

![Tight vs loose coupling](figures/img/9a-tight-vs-loose-coupling.png)

| Service | Model | Use |
|---|---|---|
| **SQS** (Simple Queue Service) | Queue; consumers pull | Buffer work and absorb traffic spikes |
| **SNS** (Simple Notification Service) | Topic; pushes to all subscribers | Notify several consumers |
| **Amazon MQ** | Managed ActiveMQ or RabbitMQ | Migrate applications that use standard brokers |

**Fan-out:** one SNS message is delivered to several SQS queues, each with its own consumer.

### SQS

![SQS visibility timeout](figures/img/9b-sqs-visibility-timeout.png)

- **Standard queue:** at-least-once delivery and best-effort ordering, so consumers must be idempotent.
- **FIFO (first in, first out) queue:** ordered, exactly-once processing.
- **Visibility timeout:** hides a message while it is processed. If it is not deleted in time, it reappears.
- **Dead-letter queue:** holds messages that fail repeatedly.
- **Long polling:** waits up to 20 seconds, which reduces empty responses.

### Serverless

There are no servers to manage, scaling is automatic, and cost follows use.

![Serverless event flow](figures/img/9c-serverless-event-flow.png)

**AWS Lambda** functions are event-driven and stateless, and receive permissions from an IAM execution role. They run for up to 15 minutes with up to 10 GB of memory. A **cold start** adds delay when a new instance is created.

![Lambda or containers decision](figures/img/9d-lambda-or-containers.png)

**Choose Lambda** for short, irregular, event-driven work. **Choose containers** for long-running or steady workloads, or when full runtime control is needed.

### Microservices

Each microservice provides one business capability, owns its data, and is deployed independently.

| | Monolith | Microservices |
|---|---|---|
| Deployment | One unit | Independent services |
| Scaling | Whole application | Individual services |
| Failure | Can affect everything | Can be isolated |
| Technology | Usually one stack | Can vary by service |
| Main cost | Slow, coordinated change | Network failure, distributed data, harder operations |

| AWS service | Purpose |
|---|---|
| **ECS** (Elastic Container Service) | AWS's own container orchestrator |
| **EKS** (Elastic Kubernetes Service) | Managed Kubernetes |
| **Fargate** | Runs ECS or EKS containers without managing servers |
| **ECR** (Elastic Container Registry) | Stores container images |
| **ALB** (Application Load Balancer) | Routes requests by path, such as `/users` or `/orders` |
| **Step Functions** | Coordinates workflows with several steps |

![Monolith to microservices](figures/img/9e-monolith-to-microservices.png)

**Strangler pattern:** place a router in front of the monolith and move one capability at a time into a new service.

**Remember:** SQS is one queue for work; SNS is one message to many subscribers.

---

## 10. Labs

![Lab sequence](figures/img/10-labs-path.png)

| Lab | What it demonstrates |
|---|---|
| Spring Boot | Executable JAR (packaged Java application) with a built-in web server; automatic configuration; health endpoint |
| Configuration | Profiles and precedence; Config Server; retry, fail-fast and refresh |
| Docker | Shared kernel; temporary filesystem; layer caching; name-based DNS |
| Docker with Spring Boot | Multi-stage layered image; non-root user; Compose health checks; volumes |
| Kubernetes | Pod replacement; scaling; readiness and liveness; rollout and rollback |
| Observability | Metrics, logs and traces linked in Grafana; RED dashboard |
| CI/CD and GitOps | Grype vulnerability scan that blocks unsafe builds; SHA-tagged image in GitHub Container Registry; Argo CD sync, prune and self-heal |
| AWS | SQS decoupling; S3 → Lambda → DynamoDB Stream → Lambda → SNS; monolith split into ECS services behind an ALB |

---

## 11. Exam Checklist

### Answer structure

1. **Define** the term in one sentence.
2. **Explain** how it works, with a labelled diagram where useful.
3. **Give** a specific example.
4. **Conclude** with the benefit or trade-off.

Use a table for "compare" questions and *problem → solution → benefit* for "why" questions. For a 20/15/15 mark split, allow about 16, 12 and 12 minutes.

### Diagrams to practise

- [ ] VM and container stacks
- [ ] Three-tier Docker network
- [ ] Build, release, run
- [ ] Config Server
- [ ] Kubernetes architecture
- [ ] Reconcile loop and self-healing
- [ ] Three pillars and investigation workflow
- [ ] CI/CD pipeline; push and pull deployment
- [ ] Tight and loose coupling

### Common mistakes

| Do not confuse | Correct distinction |
|---|---|
| `EXPOSE` and `-p` | `EXPOSE` documents a port; `-p` publishes it |
| Running and ready | A started container may not yet accept requests |
| Readiness and liveness | Readiness controls traffic; liveness triggers a restart |
| Encoding and encryption | Base64 does not protect a Secret |
| Delivery and deployment | Delivery has a manual approval; deployment does not |
| Monitoring and observability | Known unknowns; unknown unknowns |
