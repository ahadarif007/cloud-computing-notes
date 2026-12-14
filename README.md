# Cloud Native Computing (COMP09034): 80/20 Study Notes

**Exam:** Thu 17 Dec, 15:00–17:00 · closed book · answer **3 of 4** questions
**Also:** [SAMPLE_EXAM_QA.md](SAMPLE_EXAM_QA.md) (worked answers) · [materials/](materials/INDEX.md) (slides, labs) · [LOG.md](LOG.md)

**How to use these notes:** look at the diagram first, then read the short text under it. If you can redraw a ★★★ diagram from memory and explain each box, you know that topic.

| Stars | Meaning |
|---|---|
| ★★★ | Core concept. Know it well enough to draw it and explain it from memory |
| ★★ | Important. Supports explanation and comparison answers |
| ★ | Context. Know the definitions |

Stars reflect the module learning outcomes and how much lecture and lab time each topic gets.

| § | Topic | Importance |
|---|---|---|
| 1 | Cloud foundations | ★ |
| 2 | Cloud native principles | ★★★ |
| 3 | Configuration | ★★ |
| 4 | Virtualisation and containers | ★★★ |
| 5 | Docker networking, storage, Compose | ★★ |
| 6 | Kubernetes | ★★★ |
| 7 | Observability | ★★★ |
| 8 | CI/CD and GitOps | ★★★ |
| 9 | AWS: decoupled, serverless, microservices | ★★ |
| 10 | Labs (concepts) | ★★ |

![How the course fits together](figures/img/00-course-map.png)

---

## 1. Cloud Computing Foundations ★

Computing moved from owning machines (mainframes, PCs, client–server) to renting capacity on demand (AWS, 2006), and then to declaring desired state and letting platforms run it (Docker, Kubernetes).

![Timeline from mainframes to cloud native](figures/img/1a-cloud-timeline.png)

**NIST definition:** on-demand network access to a shared pool of configurable resources. Resources can be provisioned and released quickly with minimal management effort.

| 5 essential characteristics | Meaning |
|---|---|
| On-demand self-service | provision without talking to a human |
| Broad network access | reachable over the network from any device |
| Resource pooling | many tenants share the hardware |
| Rapid elasticity | scale out and in automatically with demand |
| Measured service | metered, pay per use (CapEx → OpEx) |

**Service models** are about who manages which layer. Moving right in the diagram, you operate less and control less.

![Who manages what in each service model](figures/img/1b-service-models.png)

| Deployment model | Key point |
|---|---|
| Public | provider-owned, shared (AWS, Azure, GCP) |
| Private | one organisation; more control, higher cost |
| Hybrid | public + private, workloads move between them |
| Multi-cloud | several providers; avoids lock-in |

---

## 2. Cloud Native ★★★

**Why it exists.** At scale, failure is normal: with 10,000 servers, about one fails every day. Users also expect things traditional architectures cannot deliver:
- zero downtime
- many releases a day
- mobile and IoT scale
- data-driven apps

In the 2015 AWS US-East-1 outage, single-region designs went down, while Netflix (multi-region, built to expect failure) stayed up.

![Failure scopes: single AZ, multi-AZ, multi-region](figures/img/2a-failure-scopes.png)

**Definition (CNCF).** Cloud native means building and running scalable applications in dynamic environments (public, private, hybrid clouds), using:
- containers
- service meshes
- microservices
- immutable infrastructure
- declarative APIs

The result is loosely coupled systems that are resilient, manageable and observable. Automation lets engineers change them often and predictably.

![Platforms and practices produce properties](figures/img/2b-three-ps.png)

### ★★★ The five properties

To explain a property:
1. Give its meaning in one line.
2. Give the mechanism that delivers it.
3. Give a concrete example.

![Five properties mapped to patterns](figures/img/2c-five-properties.png)

---

## 3. Cloud Native Configuration ★★

**Config** is everything that varies between deployments: URLs, credentials, feature flags, timeouts. *Code is the what; config is the where and how.* Config must live outside the artifact (**15-factor III**). A good test: could you open-source the code right now without leaking a secret?

### ★★★ Build once, configure per environment

One image is built once and combined with each environment's config at release time. Changing config never needs a rebuild, and dev and prod run the same image (**dev/prod parity**).

![Build, release, run](figures/img/3a-build-release-run.png)

| Traditional config | Cloud native config |
|---|---|
| bundled inside the JAR/WAR | **external** to the artifact |
| rebuild per environment | **environment-aware** (profiles) |
| restart to change | **dynamic** (refresh at runtime) |
| secrets in Git | **secure** (secret store, encryption) |
| scattered, no history | **centralised + versioned** (Git) |

**15-factor app** = 12-factor (Heroku, 2011) + API first, telemetry, and authentication/authorisation. The factors that come up most:
- **III** config in the environment
- **V** build, release, run
- **VI** stateless processes
- **IX** disposability (fast start and stop)
- **X** dev/prod parity
- **XI** logs as event streams

**Spring Boot:**
- Several sources can set the same property, and the higher one in the stack wins.
- **Profiles** (`application-prod.yml`, activated with `--spring.profiles.active=prod`) layer environment settings on top of the defaults.
- **Relaxed binding** maps `ATU_GREETING` to `atu.greeting`.
- `@ConfigurationProperties` binds them into typed objects.

![Spring property precedence](figures/img/3b-spring-config-precedence.png)

### ★★ Centralised config

With many services and environments, local files drift apart and one change means editing many places. A **Config Server** serves `{app}-{profile}.yml` from Git, which gives:
- one source of truth
- audit and rollback through Git history
- PR review
- refresh without redeploying (`@RefreshScope` + `/actuator/refresh`)

The risk is that the Config Server becomes critical. Mitigate it by running several instances, retrying with backoff, and using `fail-fast` or an optional fallback.

![Spring Cloud Config Server](figures/img/3c-config-server.png)

---

## 4. Virtualisation and Containers ★★★

**Why isolate processes:**
- stability: one crash doesn't spread
- resource guarantees: no process starves the others
- multi-tenancy
- security

**History:** chroot (1979) → FreeBSD jails (2000) → Linux namespaces (2002+) and cgroups (2007) → LXC (2008) → Docker (2013) → OCI standards (2015).

### ★★★ VM vs container

A **VM** virtualises **hardware**: a hypervisor gives each VM virtual devices, and each VM boots its own OS and kernel. A **container** virtualises the **operating system**: every container shares the host kernel and gets only its own isolated user-space view. That one difference explains the rest of the table.

![Virtual machines vs containers](figures/img/4a-vm-vs-container.png)

| | Virtual machine | Container |
|---|---|---|
| Virtualises | hardware | operating system |
| Each instance carries | full guest OS + kernel | app + libraries only |
| Size · start time | GBs · minutes | MBs · milliseconds |
| Isolation | strong (hypervisor boundary) | weaker (one kernel bug affects all) |
| Mixed OS kernels | yes | no |
| Hypervisor types | Type 1 bare metal (ESXi, KVM, Xen) · Type 2 hosted (VirtualBox) | n/a |

### ★★★ How isolation works

A container is an ordinary Linux process with three things added:
- **Namespaces** limit what it can **see**: PID, NET, MNT, UTS (hostname), IPC, USER. Each container thinks it is PID 1 and has its own network and hostname.
- **cgroups** limit what it can **use**: CPU, memory (with an OOM kill when exceeded), I/O, PIDs.
- An **image** supplies its root filesystem.

The lab proved this: `uname -r` (the kernel) is the same inside and outside a container, but `/etc/os-release` differs.

![Namespaces and cgroups](figures/img/4b-namespaces-cgroups.png)

### ★★ Docker engine

**Image vs container.** An image is a read-only template made of layers. A container is a running instance of an image plus a thin writable layer. One image can start many containers.

`docker run` goes through this chain:
1. The **CLI** calls **dockerd** (images, networks, volumes, API).
2. dockerd asks **containerd** to manage the container lifecycle.
3. containerd uses **runc**, which creates the namespaces and cgroups and starts the process.

OCI standards make images and runtimes interchangeable, which is why Kubernetes can run Docker-built images on containerd.

![What happens on docker run](figures/img/4c-docker-architecture.png)

### ★★ Dockerfile, layers and caching

**Dockerfile instructions** (each one makes a layer):

| Instruction | Purpose |
|---|---|
| `FROM` | base image |
| `WORKDIR` | working directory |
| `COPY` | copy files into the image |
| `RUN` | run a command at build time |
| `ENV` | variable that persists at runtime |
| `ARG` | variable for build time only |
| `EXPOSE` | documents a port (does not publish it) |
| `USER` | user the process runs as |
| `CMD` | default command when the container starts |

**Caching:** layers are cached and reused. Once one layer changes, every layer above it is rebuilt, so put rarely-changing steps first.

![Image layers and build cache](figures/img/4d-image-layers.png)

**Image best practices:**
- small base image (alpine, slim, distroless)
- **multi-stage builds**: compile in stage 1, copy only the artifact into a small runtime image
- run as a **non-root user**
- combine `RUN` steps and clean package caches
- **layered JARs**: dependencies sit in their own cached layer
- **Cloud Native Buildpacks** build a best-practice image with no Dockerfile

---

## 5. Docker Networking, Storage, Compose ★★

**Networking basics:**
- Each container has its own network namespace and can only talk to containers on a network it shares with them.
- **Port publishing** (`-p [host_ip:]host_port:container_port`) exposes a container port on the host.
- **Masquerading** (NAT) rewrites the private source IP (172.17.x.x) so containers can reach the internet.

**Default bridge limits:**
- no DNS by name
- IPs change on restart
- every container is on one shared network

Use a **user-defined bridge** instead.

| Driver | Behaviour |
|---|---|
| **bridge** (default) | single host, NAT to the outside, no name DNS |
| **user-defined bridge** | adds **DNS by container name**, isolation, attach and detach live |
| **host** | uses the host network stack; fastest, no isolation, port clashes |
| **none** | loopback only, for maximum isolation |
| **overlay** | spans several hosts (Swarm, Kubernetes) |
| `container:<name>` | shares another container's network namespace (the Pod idea) |

### ★★★ Least-privilege network design

Put each tier on only the networks it needs:
- **web** on `frontend-net` only; it is the only container with a published port.
- **db** on an internal `backend-net` only, with no ports and no internet.
- **api** on **both** networks; it is the single controlled bridge between tiers.

Result: a compromised web container still cannot reach the database (**defence in depth**).

![Three-tier Docker networks](figures/img/5a-docker-three-tier-networks.png)

### ★★ Storage

A container's writable layer is lost on `docker rm`, so anything that must survive needs a mount:
- **Named volume:** managed by Docker; best for databases.
- **Bind mount:** any host path; good for live-reloading code in development.
- **tmpfs:** memory only, never written to disk; good for secrets.

![Volumes, bind mounts, tmpfs](figures/img/5b-docker-storage.png)

### ★★ Docker Compose

Compose describes a multi-container app (services, networks, volumes) in one YAML file and starts it with `docker compose up -d`.

**Trap:** `depends_on` only controls *start order*. It does not wait until the app inside is ready. Add a `healthcheck` and `condition: service_healthy`. This "running ≠ ready" idea comes back as Kubernetes readiness probes.

![depends_on vs healthcheck](figures/img/5c-compose-healthcheck.png)

---

## 6. Kubernetes ★★★

**Why orchestration.** Running Docker on one host has four problems:
- a single point of failure
- manual scaling
- no automatic recovery
- poor use of resources

Kubernetes (open-sourced by Google, based on its internal Borg system) runs containers across a **cluster** of machines. It automates:
- **scheduling**: which node runs what
- **service discovery** and **load balancing**
- **self-healing**
- **horizontal scaling**
- **rolling updates and rollbacks**

### ★★★ Architecture

The **control plane** decides; **worker nodes** do the work. Every component talks through the **API server**, and only the API server talks to **etcd**, which holds the cluster state.

![Kubernetes cluster architecture](figures/img/6a-k8s-architecture.png)

| Component | Job |
|---|---|
| kube-apiserver | REST front door; authentication, authorisation, validation; the only client of etcd |
| etcd | consistent key-value store, the source of truth for desired and actual state |
| kube-scheduler | picks a node for each new Pod (resources, constraints) |
| kube-controller-manager | runs control loops (ReplicaSet, Deployment, Node controllers) |
| cloud-controller-manager | creates cloud load balancers, volumes and routes |
| kubelet (node) | starts Pods through the runtime, runs probes, reports status |
| kube-proxy (node) | routes Service traffic to Pods |
| container runtime (node) | containerd or CRI-O, through the CRI |

### ★★★ Objects

![Kubernetes objects](figures/img/6b-k8s-objects.png)

- **Pod:** the smallest unit. One or more containers that share an IP (they talk over localhost), volumes and a lifecycle, and are always scheduled together. Pods are short-lived and get a new IP when replaced.
- **Labels and selectors:** key/value tags (`app=catalog`). Services and ReplicaSets find their Pods by label, not by name.
- **ReplicaSet:** keeps N identical Pods running.
- **Deployment:** manages ReplicaSets and adds declarative updates, rolling updates, revision history and `rollout undo`.
- **Service:** a stable DNS name and IP that load-balances across ready Pods. Types:
  - ClusterIP (internal only)
  - NodePort (a port on every node)
  - LoadBalancer (a cloud load balancer)
  - ExternalName (DNS alias)
- **ConfigMap / Secret:** config injected as environment variables or files. Secrets are base64-encoded, **not encrypted** by default.
- **Namespace:** splits one cluster into logical areas (the observability lab put its stack in its own namespace).

### ★★★ Declarative vs imperative

**Imperative** means giving commands step by step (`docker run`, `kubectl scale`). **Declarative** means describing the desired state in YAML (`kubectl apply -f`) and letting **controllers** loop forever (observe → diff → act) until actual = desired. Self-healing, drift correction and GitOps all depend on this loop.

![Reconcile loop](figures/img/6c-reconcile-loop.png)

### ★★★ Self-healing, probes, rolling updates

There are two kinds of recovery:
- **Container crash or failed liveness probe:** the kubelet restarts the container where it is.
- **Pod deleted or node lost:** the ReplicaSet controller sees too few replicas and creates a new Pod. The scheduler places it on a node, and that node's kubelet starts it.

![Self-healing sequence](figures/img/6d-self-healing-sequence.png)

**Probes** let Kubernetes tell "running" from "healthy":

| Probe | On failure |
|---|---|
| Readiness | Pod removed from Service traffic (not restarted) |
| Liveness | container restarted |
| Startup | holds the other two back while a slow app boots |

![Readiness vs liveness probes](figures/img/6e-probes.png)

**Rolling update:**
- Pods are replaced a few at a time.
- `maxSurge` = extra Pods allowed during the update; `maxUnavailable` = Pods allowed to be down.
- Because only ready Pods get traffic, users see no downtime.
- `kubectl rollout undo` goes back to the previous ReplicaSet.

![Rolling update](figures/img/6f-rolling-update.png)

---

## 7. Observability ★★★

Monitoring answers **known unknowns**: questions decided in advance, such as "is CPU over 80%?". **Observability** (from control theory: working out internal state from external outputs) answers **unknown unknowns**: questions nobody anticipated, asked after the fact.

Microservices need observability for four reasons:
- many services and short-lived Pods
- auto-scaling
- logs vanish with their containers
- one request crosses many services

Logging in with SSH and running `tail -f` stops working.

![Monitoring vs observability](figures/img/7a-monitoring-vs-observability.png)

### ★★★ The three pillars

![Three pillars](figures/img/7b-three-pillars.png)

| Pillar | What it is | Key details |
|---|---|---|
| **Metrics** | numbers over time; cheap and alertable | **Counter** (only goes up; use `rate()`) · **Gauge** (up and down) · **Histogram** (buckets → p95/p99) · **RED** = Rate, Errors, Duration |
| **Logs** | timestamped events | structured JSON, levels DEBUG < INFO < WARN < ERROR, always include the **traceId** |
| **Traces** | one request's path through services | a trace is a tree of **spans** (trace ID, span ID, parent ID, timing); the W3C `traceparent` header carries context between services |

The pillars are most useful when linked: time windows connect metrics to logs, and trace IDs connect logs to traces.

![Correlation workflow](figures/img/7c-correlation-workflow.png)

### ★★ The stack used in the lab

Instrument → collect → store → query → alert:
- **Prometheus** *pulls* (scrapes) metrics from `/actuator/prometheus`.
- Logs are shipped to **Loki**.
- Traces are pushed to **Tempo** using OTLP.
- **Grafana** queries all three (PromQL, LogQL).

![LGTM telemetry pipeline](figures/img/7d-lgtm-pipeline.png)

---

## 8. CI/CD and GitOps ★★★

**Continuous Integration** means integrating small changes at least daily. Every push triggers an automated build and test, and a broken build is fixed immediately. CI solves:
- "works on my machine"
- merge hell
- bugs found weeks later
- unreliable manual builds

### ★★★ Pipeline

![CI/CD with GitOps](figures/img/8a-cicd-gitops-pipeline.png)

1. **Commit stage:** build, unit tests and a vulnerability scan (Grype) act as a gate.
2. **Package stage:** build the image and tag it with the **commit SHA**, so it traces back to exact code.
3. **Registry** (GHCR, ECR, Docker Hub): the versioned hand-off point between CI and runtime.
4. **Deploy:** the same immutable image is promoted to every environment.

Avoid `latest` in production. Rollback = redeploy the previous tag.

![Delivery vs deployment](figures/img/8b-delivery-vs-deployment.png)

**GitHub Actions vocabulary:**
- **workflow**: YAML file in `.github/workflows`
- **event**: what starts it (`push`, `pull_request`, `workflow_run`)
- **job**: runs on a fresh runner; jobs run in parallel unless linked with `needs:`
- **step** and reusable **action**: e.g. `actions/checkout`
- **secrets**: `${{ secrets.X }}`, masked in logs

### ★★★ GitOps

**GitOps** (Weaveworks, 2017) makes Git the single source of truth for desired state. Its principles:
- **declarative**: the whole system is described as desired state
- **versioned and immutable**: every change is a Git commit
- **pulled automatically** by an agent inside the cluster
- **continuously reconciled**: drift is detected and fixed

Compared with push-based CD:
- no cluster credentials outside the cluster
- manual drift is reverted automatically
- rollback = `git revert`

**Argo CD** (UI, app-centric) vs **Flux** (CLI, modular). Argo CD options used in the lab: auto-sync, prune, self-heal.

![Push vs pull](figures/img/8c-push-vs-pull.png)

---

## 9. AWS: Decoupled, Serverless, Microservices ★★

### ★★★ Loose coupling

In a tightly coupled system, components call each other directly and synchronously, so they slow down, scale and fail together. Loose coupling puts something in between:
- **synchronous:** a load balancer or an API contract
- **asynchronous:** a queue (SQS) or a topic (SNS)

Queues absorb traffic spikes and let producers and consumers scale on their own.

![Tight vs loose coupling](figures/img/9a-tight-vs-loose-coupling.png)

| | SQS | SNS | Amazon MQ |
|---|---|---|---|
| Model | queue, point-to-point | topic, pub/sub (fan-out) | managed ActiveMQ/RabbitMQ |
| Delivery | consumers **pull** | **pushes** to subscribers | JMS, AMQP, MQTT |
| Stores messages | yes, up to 14 days | no | yes |

**SQS essentials:**
- **Standard** queues deliver at least once, in best-effort order. **FIFO** queues deliver exactly once, in order.
- The **visibility timeout** hides a message while one consumer works on it. If the consumer never deletes it, it reappears.
- A **DLQ** (dead-letter queue) catches messages that keep failing.
- **Long polling** cuts down on empty receives.

![SQS visibility timeout](figures/img/9b-sqs-visibility-timeout.png)

### ★★ Serverless

Serverless means no servers to manage, automatic scaling (including to zero), and paying per use. **Lambda** functions:
- run for at most 15 minutes, with up to 10 GB of memory
- are triggered by events (S3, SNS, SQS, DynamoDB streams, API Gateway)
- get permissions from an IAM execution role

![Serverless event flow](figures/img/9c-serverless-event-flow.png)

![Lambda or containers decision](figures/img/9d-lambda-or-containers.png)

### ★★ Microservices

A microservice is **autonomous** (deploys and scales on its own, with an API contract) and **specialised** (one business capability, its own data store).

**Benefits:**
- agility
- scaling each service independently
- freedom to pick technologies
- resilience

**Costs:**
- network calls and retries
- coordination between services
- harder monitoring

**AWS container services:**
- **ECS** is AWS's own orchestrator.
- **EKS** is managed Kubernetes.
- **Fargate** is serverless compute for either: no nodes to manage.
- Images live in **ECR**.
- **Step Functions** coordinates multi-step workflows.

![Monolith to microservices](figures/img/9e-monolith-to-microservices.png)

---

## 10. Labs: What Each Proves ★★

![Lab sequence](figures/img/10-labs-path.png)

| Lab | Concepts to be able to explain |
|---|---|
| Intro (Spring Boot) | embedded server in an executable JAR (vs WAR on an app server) · auto-configuration · Actuator health endpoint |
| Cloud Native Config | `@ConfigurationProperties` · profiles at runtime · precedence · Config Server `/{app}/{profile}` · retry with backoff · fail-fast · `/actuator/refresh` |
| Docker intro | image vs container · shared kernel, own userland · ephemeral filesystem · layer cache order · ARG vs ENV · custom network for DNS |
| Docker + Spring Boot | multi-stage layered JAR · non-root user · buildpacks · Compose healthcheck + `service_healthy` · volumes and network modes |
| Kubernetes | Deployment → ReplicaSet → Pods · delete a Pod and it returns · scaling · Service load balancing · readiness gives zero-downtime rollouts · liveness restarts a hung app · rollout undo |
| Observability | Micrometer → Prometheus · JSON logs with trace IDs → Loki · OpenTelemetry → Tempo · PromQL `rate`, `histogram_quantile` · RED dashboard |
| CI/CD + GitOps | commit stage with Grype security gate · package stage on `workflow_run` success · image `:<sha>` in GHCR · Argo CD auto-sync, prune, self-heal |
| AWS labs | SQS decoupling · S3 → Lambda → DynamoDB stream → Lambda → SNS · monolith split into ECS services behind ALB path routing |
