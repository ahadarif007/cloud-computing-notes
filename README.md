# Cloud Native Computing (COMP09034): 80/20 Study Notes

**Exam:** Thu 17 Dec, 15:00–17:00 · closed book · answer **3 of 4** questions
**Also:** [SAMPLE_EXAM_QA.md](SAMPLE_EXAM_QA.md) (worked answers) · [materials/](materials/INDEX.md) (slides, labs) · [LOG.md](LOG.md)

| Stars | Meaning |
|---|---|
| ★★★ | Core concept. Know it well enough to draw it and explain it from memory |
| ★★ | Important. Supports part (b)/(c) answers and comparisons |
| ★ | Context. Know the definitions |

Stars are based on the module's learning outcomes and how much lecture and lab time each topic gets. They are not based on the sample paper.

| § | Topic | Importance |
|---|---|---|
| 1 | Cloud foundations | ★ |
| 2 | Cloud native principles | ★★★ |
| 3 | Configuration | ★★ |
| 4 | Virtualisation and containers | ★★★ |
| 5 | Docker networking and storage | ★★ |
| 6 | Kubernetes | ★★★ |
| 7 | Observability | ★★★ |
| 8 | CI/CD and GitOps | ★★★ |
| 9 | AWS: decoupled, serverless, microservices | ★★ |
| 10 | Labs (concepts) | ★★ |
| 11 | Project | ★ (not examined) |

![How the course fits together](figures/00-course-map.png)

---

## 1. Cloud Computing Foundations ★

![Timeline from mainframes to cloud native](figures/1a-cloud-timeline.png)

**NIST definition:** on-demand network access to a shared pool of configurable resources. Resources are rapidly provisioned and released with minimal management effort.

| 5 essential characteristics | Meaning |
|---|---|
| On-demand self-service | provision without talking to a human |
| Broad network access | reachable over the network from any device |
| Resource pooling | multi-tenant shared hardware |
| Rapid elasticity | scale out and in automatically with demand |
| Measured service | metered, pay per use (CapEx → OpEx) |

![Who manages what in each service model](figures/1b-service-models.png)

| Deployment model | Key point |
|---|---|
| Public | provider-owned, shared (AWS, Azure, GCP) |
| Private | one organisation; more control, higher cost |
| Hybrid | public + private, workloads move between them |
| Multi-cloud | several providers; avoids lock-in |

---

## 2. Cloud Native ★★★

**Why it exists:** at scale, failure is normal. Traditional architectures also cannot meet modern needs: zero downtime, many releases a day, mobile and IoT scale, data-driven apps.

![Failure scopes: single AZ, multi-AZ, multi-region](figures/2a-failure-scopes.png)

![Platforms and practices produce properties](figures/2b-three-ps.png)

### ★★★ The five properties

![Five properties mapped to patterns](figures/2c-five-properties.png)

---

## 3. Cloud Native Configuration ★★

**Config** is everything that varies between deployments: URLs, credentials, feature flags, timeouts. *Code is the what; config is the where and how.*
**Factor III:** store config in the environment. Test: could the code be open-sourced right now without leaking a secret?

### ★★★ Build once, configure per environment

![Build, release, run](figures/3a-build-release-run.png)

| Traditional config | Cloud native config |
|---|---|
| bundled inside the JAR/WAR | **external** to the artifact |
| rebuild per environment | **environment-aware** (profiles) |
| restart to change | **dynamic** (refresh at runtime) |
| secrets in Git | **secure** (secret store, encryption) |
| scattered, no history | **centralised + versioned** (Git) |

**15-factor app** = 12-factor (Heroku, 2011) + API first, telemetry, authN/authZ. The most-used factors here:

| III Config | V Build, release, run | VI Stateless processes | IX Disposability | X Dev/prod parity | XI Logs as event streams |
|---|---|---|---|---|---|

![Spring property precedence](figures/3b-spring-config-precedence.png)

### ★★ Centralised config

![Spring Cloud Config Server](figures/3c-config-server.png)

---

## 4. Virtualisation and Containers ★★★

**Why isolate:** stability (one crash doesn't spread), resource guarantees (no starvation), multi-tenancy, security.
**History:** chroot (1979) → FreeBSD jails (2000) → namespaces (2002+) + cgroups (2007) → LXC (2008) → Docker (2013) → OCI standards (2015).

### ★★★ VM vs container

![Virtual machines vs containers](figures/4a-vm-vs-container.png)

| | Virtual machine | Container |
|---|---|---|
| Virtualises | hardware | operating system |
| Each instance carries | full guest OS + kernel | app + libraries only |
| Size · start time | GBs · minutes | MBs · milliseconds |
| Isolation | strong (hypervisor boundary) | weaker (shared kernel) |
| Different OS kernels | yes | no |

### ★★★ How isolation works

![Namespaces and cgroups](figures/4b-namespaces-cgroups.png)

### ★★ Docker engine

![What happens on docker run](figures/4c-docker-architecture.png)

**Image vs container:** an image is a read-only template made of layers; a container is a running instance of an image plus a writable layer.

### ★★ Layers and caching

![Image layers and build cache](figures/4d-image-layers.png)

**Image best practices:**
- small base image (alpine, slim, distroless)
- **multi-stage builds**: build tools stay in stage 1, so the runtime image is tiny
- **non-root user**
- combine `RUN` steps and clean package caches
- **Cloud Native Buildpacks** build an image with no Dockerfile
- `ARG` is build-time only; `ENV` persists at runtime

---

## 5. Docker Networking and Storage ★★

| Network driver | Behaviour |
|---|---|
| **bridge** (default) | single host, NAT to the outside, **no DNS by name** |
| **user-defined bridge** | adds automatic **DNS by container name** and isolation |
| **host** | shares the host network stack; fastest, no isolation |
| **none** | loopback only |
| **overlay** | spans multiple hosts (Swarm, Kubernetes) |

### ★★★ Least-privilege network design

![Three-tier Docker networks](figures/5a-docker-three-tier-networks.png)

![Volumes, bind mounts, tmpfs](figures/5b-docker-storage.png)

![depends_on vs healthcheck](figures/5c-compose-healthcheck.png)

---

## 6. Kubernetes ★★★

**Problems with Docker on one host:** single point of failure, manual scaling, no auto-recovery, poor utilisation.
**Orchestration** automates the following across a cluster:
- scheduling
- service discovery
- load balancing
- self-healing
- scaling
- rolling updates

### ★★★ Architecture

![Kubernetes cluster architecture](figures/6a-k8s-architecture.png)

### ★★★ Objects

![Kubernetes objects](figures/6b-k8s-objects.png)

| Object | One-liner |
|---|---|
| Pod | smallest unit; containers sharing one IP, volumes and lifecycle |
| ReplicaSet | keeps N identical Pods running |
| Deployment | manages ReplicaSets: rolling update, rollback, history |
| Service | stable name/IP + load balancing to Pods chosen by label (ClusterIP, NodePort, LoadBalancer) |
| ConfigMap / Secret | config injected as env vars or files (Secret is base64, not encrypted by default) |
| Namespace | logical partition of a cluster |

### ★★★ Declarative vs imperative

![Reconcile loop](figures/6c-reconcile-loop.png)

### ★★★ Self-healing

![Self-healing sequence](figures/6d-self-healing-sequence.png)

![Readiness vs liveness probes](figures/6e-probes.png)

![Rolling update](figures/6f-rolling-update.png)

---

## 7. Observability ★★★

**Why logging in with SSH and tailing logs breaks:**
- 50+ services and 200+ short-lived Pods
- auto-scaling
- logs vanish with their containers
- one request crosses many services

![Monitoring vs observability](figures/7a-monitoring-vs-observability.png)

### ★★★ The three pillars

![Three pillars](figures/7b-three-pillars.png)

| Metric type | Behaviour |
|---|---|
| Counter | only goes up; query with `rate()` |
| Gauge | goes up and down (memory, queue depth) |
| Histogram | buckets → percentiles (p95, p99); aggregatable |

**Log levels:** TRACE < DEBUG < INFO (prod default) < WARN < ERROR. **Trace:** one request = one trace; a trace is a tree of spans (trace ID, span ID, parent ID, timing).

![Correlation workflow](figures/7c-correlation-workflow.png)

### ★★ The stack used in the lab

![LGTM telemetry pipeline](figures/7d-lgtm-pipeline.png)

---

## 8. CI/CD and GitOps ★★★

**What CI fixes:** "works on my machine", merge hell, bugs found weeks later, manual builds, knowledge held in one person's head.
**CI practice:**
- integrate at least daily
- every push builds and tests
- fix a broken build first
- keep main green

### ★★★ Pipeline

![CI/CD with GitOps](figures/8a-cicd-gitops-pipeline.png)

![Delivery vs deployment](figures/8b-delivery-vs-deployment.png)

**GitHub Actions vocabulary:**
- **workflow**: YAML file in `.github/workflows`
- **event**: what triggers it (`push`, `pull_request`, `workflow_run`, `schedule`)
- **job**: runs on a fresh runner; jobs run in parallel unless linked with `needs:`
- **step** and **action**: reusable units, e.g. `actions/checkout`
- **secrets**: `${{ secrets.X }}`, masked in logs

**Registries:** Docker Hub, GHCR, ECR, ACR. A registry is the versioned store between CI (push) and runtime (pull).
**Image tags:**
- avoid `latest` in production
- use semver `v1.2.3` for releases
- use the **commit SHA** to trace an image to its exact code

### ★★★ GitOps

![Push vs pull](figures/8c-push-vs-pull.png)

| Argo CD | Flux |
|---|---|
| UI-first, app-centric, SSO/RBAC | CLI-first, modular toolkit, Helm/Kustomize |

---

## 9. AWS: Decoupled, Serverless, Microservices ★★

### ★★★ Loose coupling

![Tight vs loose coupling](figures/9a-tight-vs-loose-coupling.png)

| | SQS | SNS | Amazon MQ |
|---|---|---|---|
| Model | queue, point-to-point | topic, pub/sub | managed ActiveMQ/RabbitMQ |
| Delivery | consumers **pull** | **pushes** to subscribers | JMS, AMQP, MQTT |
| Fan-out | one consumer per message | one-to-many | queues + topics |
| Stores messages | yes, up to 14 days | no | yes |

![SQS visibility timeout](figures/9b-sqs-visibility-timeout.png)

### ★★ Serverless

![Serverless event flow](figures/9c-serverless-event-flow.png)

![Lambda or containers decision](figures/9d-lambda-or-containers.png)

### ★★ Microservices

![Monolith to microservices](figures/9e-monolith-to-microservices.png)

| | ECS | EKS | Fargate |
|---|---|---|---|
| What | AWS-native orchestrator | managed Kubernetes | serverless compute for ECS/EKS |
| Choose when | simpler, AWS-only | K8s skills, portability | no node management wanted |

**AWS container pipeline:** Dockerfile → image → **ECR** → ECS/EKS → EC2 or Fargate. **Step Functions** orchestrates multi-step workflows as state machines.

---

## 10. Labs: What Each Proves ★★

![Lab sequence](figures/10-labs-path.png)

| Lab | Concepts to be able to explain |
|---|---|
| Intro (Spring Boot) | embedded server in an executable JAR (vs WAR on an app server) · auto-configuration · Actuator health endpoint |
| Cloud Native Config | `@ConfigurationProperties` · profiles at runtime · precedence · Config Server `/{app}/{profile}` · retry with backoff · fail-fast · `/actuator/refresh` |
| Docker intro | image vs container · shared kernel (same `uname -r`), own userland · ephemeral filesystem · layer cache order · ARG vs ENV · custom network for DNS |
| Docker + Spring Boot | multi-stage layered JAR · non-root user · buildpacks · Compose healthcheck + `service_healthy` · volumes and network modes |
| Kubernetes | Deployment → ReplicaSet → Pods · delete a Pod and it returns · scaling · Service load balancing · readiness gives zero-downtime rollouts · liveness restarts a hung app · rollout undo |
| Observability | Micrometer → Prometheus · JSON logs with trace IDs → Loki · OpenTelemetry → Tempo · PromQL `rate`, `histogram_quantile` · RED dashboard |
| CI/CD + GitOps | commit stage with Grype security gate · package stage on `workflow_run` success · image `:<sha>` in GHCR · Argo CD auto-sync, prune, self-heal |
| AWS labs | SQS decoupling · S3 → Lambda → DynamoDB stream → Lambda → SNS · monolith split into ECS services behind ALB path routing |

---

## 11. Project (50%, due 10 Jan) ★

![AWS container services spectrum](figures/11-aws-container-spectrum.png)

**Rubric (100 marks):**
- deployments 30
- technical understanding 25
- comparative analysis 25
- critical evaluation 10
- documentation 10

---

*Diagram sources:* `figures/html/*.html` (open in a browser). They are generated by `figures/src/*.py` in the diagram-design blueprint style. To change one, edit its function, rebuild, and re-export the PNG.
