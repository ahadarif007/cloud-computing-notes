# Cloud Native Computing (COMP09034): Study Notes

**Exam:** Thu 17 Dec, 15:00–17:00 · closed book · answer **3 of 4** questions (50 marks each, ~40 min each)
**Practice:** [SAMPLE_EXAM_QA.md](SAMPLE_EXAM_QA.md) has worked answers to the sample paper.

**How to use these notes:** look at the diagram, then read the text under it. If you can redraw a ★★★ diagram from memory and explain every box, you know that topic.

| Stars | Meaning |
|---|---|
| ★★★ | Core. Be able to draw it and explain it from memory |
| ★★ | Important. Needed for explain/compare answers |
| ★ | Context. Know the definitions |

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
| 11 | Exam technique and last-minute checklist | ★★★ |

![How the course fits together](figures/img/00-course-map.png)

**The course in one line:** failure and change are constant at cloud scale, so we package apps as **containers**, run them with a **declarative orchestrator** (Kubernetes), keep **config outside** the image, **observe** them through telemetry, and ship them through **automated pipelines** (CI/CD, GitOps).

---

## 1. Cloud Computing Foundations ★

Computing moved from owning machines (mainframes, PCs, client–server) to renting capacity on demand (AWS, 2006), and then to declaring desired state and letting platforms run it (Docker 2013, Kubernetes 2014).

![Timeline from mainframes to cloud native](figures/img/1a-cloud-timeline.png)

**NIST definition:** on-demand network access to a shared pool of configurable computing resources (networks, servers, storage, applications, services) that can be provisioned and released quickly with minimal management effort.

| 5 essential characteristics | Meaning |
|---|---|
| On-demand self-service | provision resources yourself, no human at the provider |
| Broad network access | reachable over the network from any device |
| Resource pooling | many tenants share the hardware (multi-tenancy) |
| Rapid elasticity | scale out and in quickly, often automatically |
| Measured service | metered, pay per use (**CapEx → OpEx**) |

**Why companies move to the cloud:** no up-front hardware (CapEx becomes OpEx), the provider's economies of scale, elasticity instead of overprovisioning for peak load, global reach in minutes, and teams focus on business logic, not infrastructure.

### Service models

Service models differ in **who manages which layer**. Moving up the stack, you operate less and control less.

![Who manages what in each service model](figures/img/1b-service-models.png)

| Model | You manage | Provider manages | Example |
|---|---|---|---|
| On-premises | everything | nothing | own data centre |
| **IaaS** | OS, runtime, app, data | hardware, network, virtualisation | AWS EC2, Azure VMs |
| **CaaS** | containers and app | cluster, OS, hardware | EKS, ECS, GKE |
| **PaaS** | app and data | runtime, OS, scaling | Heroku, Elastic Beanstalk |
| **FaaS** (serverless) | function code | everything else, scales to zero | AWS Lambda |
| **SaaS** | only your data/usage | the whole application | Gmail, Salesforce |

| Deployment model | Key point |
|---|---|
| Public | provider-owned, shared by many customers (AWS, Azure, GCP) |
| Private | one organisation only; more control and compliance, higher cost |
| Hybrid | public + private connected; workloads move between them |
| Multi-cloud | several public providers; avoids lock-in, adds complexity |

**AWS building blocks for resilience:** a **Region** is a geographic area; each region has several **Availability Zones (AZs)**, which are separate data centres with independent power and networking.

---

## 2. Cloud Native ★★★

### Why it exists

At scale, **failure is normal**. Even with very reliable servers (30-year MTBF), a system of 10,000 of them sees about one failure per day; every year 1–5% of disks die and networks fail too. Fault tolerance has to be in the software.

Users also expect things a traditional monolith cannot deliver:
- **zero downtime** and **many releases a day** (short feedback cycles)
- **mobile and multi-device** support (mobile overtook desktop in 2015)
- **IoT scale** (billions of devices, huge data volumes)
- **data-driven apps** (many smaller distributed databases instead of one big one)

**Case study:** in the September 2015 AWS US-East-1 outage, a DynamoDB issue cascaded across many services. Sites deployed in a single region (Reddit, Airbnb, Tinder) went down; **Netflix**, deployed across multiple regions and designed to expect failure (Chaos Monkey), stayed up.

![Failure scopes: single AZ, multi-AZ, multi-region](figures/img/2a-failure-scopes.png)

| Deployment | Survives |
|---|---|
| Single AZ (e.g. IMDb example) | server failure only |
| Multi-AZ, one region (e.g. Nest) | loss of a data centre |
| Multi-AZ, multi-region (Netflix) | loss of a whole region |

### Definition (CNCF)

Cloud native technologies let organisations build and run **scalable** applications in modern, dynamic environments (public, private, hybrid clouds). Typical ingredients:
- **containers**
- **microservices**
- **service meshes**
- **immutable infrastructure**
- **declarative APIs**

These produce **loosely coupled** systems that are **resilient, manageable and observable**. Combined with **robust automation**, engineers can make high-impact changes **frequently and predictably** with minimal toil.

**The three Ps:** **platforms** (cloud, Kubernetes, containers) and **practices** (DevOps, CI/CD, 12/15-factor, microservices) together produce the **properties** (scalable, loosely coupled, resilient, manageable, observable).

![Platforms and practices produce properties](figures/img/2b-three-ps.png)

### ★★★ The five properties

For each property, give **meaning → mechanism → example**.

![Five properties mapped to patterns](figures/img/2c-five-properties.png)

| Property | Meaning | Mechanism / pattern | Example |
|---|---|---|---|
| **Scalable** | handles more (or less) load by adding/removing resources | **horizontal** scaling of **stateless** instances behind a load balancer; auto-scaling | K8s HPA adds Pods when CPU rises; EC2 Auto Scaling |
| **Loosely coupled** | parts depend only on stable interfaces, so they deploy, scale and fail independently | APIs/contracts, **asynchronous messaging**, each service owns its data | order service puts a message on SQS instead of calling billing directly |
| **Resilient** | keeps acceptable service when parts fail and recovers automatically | redundancy across AZs, self-healing, **timeouts, retries with backoff, circuit breakers, bulkheads** | K8s restarts a crashed Pod; Netflix survives a region outage |
| **Manageable** | easy to change behaviour and operate without rebuilding | externalised, centralised config; declarative desired state; automation | change a flag in the Config Server's Git repo, then `/actuator/refresh` |
| **Observable** | internal state can be inferred from outputs; can answer new questions | metrics, logs, traces with correlation (trace) IDs | Grafana: alert on error rate → logs → trace shows the slow service |

**Related ideas to use in answers:**
- **Horizontal vs vertical scaling:** horizontal = more instances (no ceiling, no single point of failure); vertical = a bigger machine (has a ceiling, needs downtime).
- **Stateless processes:** keep sessions and data in a database or cache, so any replica can serve any request and can be killed at any time.
- **Immutable infrastructure:** never patch a running server or container; build a new image and replace it. "Cattle, not pets": instances are interchangeable and disposable.
- **Circuit breaker:** after repeated failures, stop calling a broken dependency for a while and return a fallback, so threads are not exhausted and failure does not **cascade**.
- **Graceful degradation:** if a non-critical service is down, keep the core working (e.g. hide recommendations, still allow checkout).

**Why it matters more at millions of users:** more components → something is always broken (resilience); spiky global load → elasticity (scalability); many teams → independent releases (loose coupling); nobody can hold the system in their head → telemetry and automation (observability, manageability).

---

## 3. Cloud Native Configuration ★★

**Config** is everything that varies between deployments: URLs, credentials, feature flags, timeouts, resource limits. *Code is the what; config is the where and how.* Config must live **outside** the artifact (**15-factor III**). Test: could you open-source the code right now without leaking a secret?

### ★★★ Build once, configure per environment

One image is **built once**, then combined with each environment's config at **release** time and **run**. Changing config never needs a rebuild, and dev, test and prod run the *same* image (**dev/prod parity**). If prod breaks, the difference must be config, not code.

![Build, release, run](figures/img/3a-build-release-run.png)

| Traditional config | Cloud native config |
|---|---|
| bundled inside the JAR/WAR | **external** to the artifact |
| rebuild per environment | **environment-aware** (profiles, env vars) |
| restart to change | **dynamic** (refresh at runtime) |
| secrets in Git | **secure** (secret store, encryption) |
| scattered files, no history | **centralised + versioned** (Git) |

### 12-factor and 15-factor

**15-factor app** = 12-factor (Heroku, 2011) + **API first**, **telemetry**, **authentication/authorisation**. The factors that come up most:

| Factor | Rule |
|---|---|
| I Codebase | one codebase in version control, many deploys |
| III Config | store config in the environment, not the code |
| V Build, release, run | strictly separate stages; build artifacts are immutable |
| VI Processes | stateless processes; state lives in backing services |
| IX Disposability | fast start-up, graceful shutdown, can be killed at any time |
| X Dev/prod parity | keep environments as similar as possible |
| XI Logs | treat logs as event streams written to stdout |

### Spring Boot config

- Several sources can set the same property; the **higher one in the precedence order wins** (command-line args > env vars > profile-specific files > `application.yml` defaults).
- **Profiles** (`application-prod.yml`, activated with `--spring.profiles.active=prod`) layer environment settings on top of the defaults.
- **Relaxed binding** maps env var `ATU_GREETING` to property `atu.greeting`.
- `@ConfigurationProperties` binds a prefix into a typed, validated object (better than scattered `@Value`).

![Spring property precedence](figures/img/3b-spring-config-precedence.png)

### ★★ Centralised config

**Problem (config sprawl):** with many services × environments × regions, local files drift apart, one change means editing many places, and nobody knows who changed what.

A **Config Server** (Spring Cloud Config) serves `{app}-{profile}.yml` from a Git repo at `/{app}/{profile}`. Benefits:
- **one source of truth** for all services
- **audit and rollback** through Git history; changes go through **PR review**
- **refresh without redeploying** (`@RefreshScope` + `POST /actuator/refresh`)
- secrets can be encrypted or kept in a secret store (Vault, AWS Secrets Manager)

**Risk:** the Config Server becomes a critical dependency. Mitigate with several instances, **retry with exponential backoff**, and either **fail-fast** (refuse to start without config) or an optional local fallback.

![Spring Cloud Config Server](figures/img/3c-config-server.png)

---

## 4. Virtualisation and Containers ★★★

**Why isolate processes:**
- **stability:** one crash doesn't spread
- **resource guarantees:** no process starves the others ("noisy neighbour")
- **multi-tenancy:** many customers on one machine
- **security:** a compromised process can't see the others

**History:** chroot (1979) → FreeBSD jails (2000) → Linux namespaces (2002+) and cgroups (2007) → LXC (2008) → Docker (2013) → OCI standards (2015).

### ★★★ VM vs container

A **VM** virtualises **hardware**: a hypervisor gives each VM virtual CPU, memory and devices, and each VM boots its own full OS and kernel. A **container** virtualises the **operating system**: all containers share the host kernel and each gets only its own isolated user-space view. That one difference explains every row of the table.

![Virtual machines vs containers](figures/img/4a-vm-vs-container.png)

| | Virtual machine | Container |
|---|---|---|
| Virtualises | hardware | operating system |
| Each instance carries | full guest OS + kernel | app + libraries only |
| Size · start time | GBs · minutes | MBs · milliseconds |
| Overhead · density | high · tens per host | low · hundreds per host |
| Isolation | strong (hypervisor boundary) | weaker (shared kernel: one kernel bug affects all) |
| Different OS kernels | yes (Windows VM on Linux host) | no (Linux containers need a Linux kernel) |
| Hypervisor types | Type 1 bare metal (ESXi, KVM, Xen) · Type 2 hosted (VirtualBox) | n/a |

**When to use which:** VMs for strong isolation, different OS kernels, or legacy apps. Containers for microservices, fast scaling, CI/CD and dense packing. In the cloud they are often combined: containers run inside VMs.

### ★★★ How isolation works

A container is just an ordinary Linux process with three things added:
- **Namespaces** limit what it can **see**: PID, NET, MNT, UTS (hostname), IPC, USER. Each container thinks it is PID 1 and has its own network stack and hostname.
- **cgroups** (control groups) limit what it can **use**: CPU, memory (OOM kill when exceeded), I/O, number of PIDs.
- An **image** supplies its root filesystem (its userland).

The lab proved this: `uname -r` (the kernel) is the same inside and outside the container, but `/etc/os-release` (the userland) differs.

![Namespaces and cgroups](figures/img/4b-namespaces-cgroups.png)

### ★★ Docker engine

**Image vs container.** An **image** is a read-only template made of stacked layers. A **container** is a running instance of an image plus a thin **writable layer**. One image can start many containers. A **registry** (Docker Hub, GHCR, ECR) stores and distributes images.

`docker run` goes through this chain:
1. The **CLI** sends a REST call to **dockerd** (manages images, networks, volumes).
2. dockerd asks **containerd** to manage the container lifecycle (pull, start, stop).
3. containerd uses **runc**, which creates the namespaces and cgroups and starts the process.

**OCI standards** (image spec + runtime spec) make images and runtimes interchangeable, which is why Kubernetes can run Docker-built images on containerd.

![What happens on docker run](figures/img/4c-docker-architecture.png)

### ★★ Dockerfile, layers and caching

| Instruction | Purpose |
|---|---|
| `FROM` | base image |
| `WORKDIR` | working directory |
| `COPY` | copy files into the image |
| `RUN` | run a command **at build time** (makes a layer) |
| `ENV` | variable that persists **at runtime** |
| `ARG` | variable for **build time only** |
| `EXPOSE` | documents a port (does **not** publish it) |
| `USER` | user the process runs as |
| `CMD` / `ENTRYPOINT` | default command when the container starts |

**Caching:** each layer is cached. When one layer changes, **every layer after it is rebuilt**, so put rarely-changing steps first (copy dependency files and install them before copying source code).

![Image layers and build cache](figures/img/4d-image-layers.png)

**Image best practices:**
- small base image (alpine, slim, distroless): faster pulls, smaller attack surface
- **multi-stage builds:** compile in stage 1 (JDK), copy only the artifact into a small runtime image (JRE)
- run as a **non-root user**
- combine `RUN` steps and clean package caches
- **layered JARs:** dependencies in their own cached layer, so code changes rebuild only a tiny layer
- **Cloud Native Buildpacks** build a best-practice image with no Dockerfile
- tag images with a version or commit SHA, not `latest`

---

## 5. Docker Networking, Storage, Compose ★★

**Networking basics:**
- Each container has its own network namespace; it can only reach containers on a network it shares.
- **Port publishing** (`-p host_port:container_port`) exposes a container port on the host.
- **Masquerading** (NAT) rewrites the private source IP (172.17.x.x) so containers can reach the internet.

The **default bridge** has no DNS by container name, IPs change on restart, and every container shares one network. Use a **user-defined bridge** instead.

| Driver | Behaviour |
|---|---|
| **bridge** (default) | single host, NAT to the outside, no name DNS |
| **user-defined bridge** | adds **DNS by container name**, isolation, attach/detach live |
| **host** | shares the host network stack; fastest, no isolation, port clashes |
| **none** | loopback only, maximum isolation |
| **overlay** | spans several hosts (Swarm, Kubernetes) |
| `container:<name>` | shares another container's network namespace (the Pod idea) |

### ★★★ Least-privilege network design

Put each tier only on the networks it needs:
- **web** on `frontend-net` only; the only container with a published port.
- **db** on an `internal` `backend-net` only: no published ports, no internet.
- **api** on **both** networks; the single controlled bridge between tiers.

Result: a compromised web container still cannot reach the database (**defence in depth**). Add secrets via env/secret files, not in the image.

![Three-tier Docker networks](figures/img/5a-docker-three-tier-networks.png)

### ★★ Storage

A container's writable layer is **ephemeral**: it is lost on `docker rm`. Anything that must survive needs a mount:
- **Named volume:** managed by Docker; best for databases.
- **Bind mount:** any host path; good for live-reloading code in development.
- **tmpfs:** memory only, never written to disk; good for secrets and scratch data.

![Volumes, bind mounts, tmpfs](figures/img/5b-docker-storage.png)

### ★★ Docker Compose

Compose describes a multi-container app (services, networks, volumes, env) in one YAML file and starts it with `docker compose up -d`.

**Trap:** `depends_on` only controls **start order**; it does not wait until the app inside is ready. Add a `healthcheck` and `condition: service_healthy`. This "**running ≠ ready**" idea returns as Kubernetes readiness probes.

![depends_on vs healthcheck](figures/img/5c-compose-healthcheck.png)

---

## 6. Kubernetes ★★★

**Why orchestration.** Docker on a single host gives you:
- a **single point of failure**
- **manual** scaling
- **no automatic recovery**
- poor use of resources across machines

**Kubernetes** (open-sourced by Google in 2014, based on its internal Borg system; now CNCF) runs containers across a **cluster** of machines and automates:
- **scheduling** (which node runs what)
- **service discovery** and **load balancing**
- **self-healing**
- **horizontal scaling** (manual or with the HorizontalPodAutoscaler)
- **rolling updates and rollbacks**
- config and secret management

### ★★★ Architecture

The **control plane** decides; **worker nodes** run the work. Every component talks through the **API server**, and only the API server talks to **etcd**, which stores the cluster state.

![Kubernetes cluster architecture](figures/img/6a-k8s-architecture.png)

| Component | Job |
|---|---|
| **kube-apiserver** | REST front door for `kubectl` and all components; authentication, authorisation, validation; the only client of etcd |
| **etcd** | consistent, distributed key-value store; source of truth for desired and actual state |
| **kube-scheduler** | watches for unscheduled Pods and picks a node (resources, affinity, taints) |
| **kube-controller-manager** | runs control loops (ReplicaSet, Deployment, Node, Endpoints controllers) |
| **cloud-controller-manager** | talks to the cloud: load balancers, volumes, routes |
| **kubelet** (node) | agent on each node; starts Pods through the runtime, runs probes, reports status |
| **kube-proxy** (node) | programs networking rules so Service traffic reaches Pods |
| **container runtime** (node) | containerd or CRI-O, through the CRI |

### ★★★ Objects

![Kubernetes objects](figures/img/6b-k8s-objects.png)

- **Pod:** the smallest deployable unit. One or more containers that share an IP (they talk over localhost), volumes and lifecycle, always scheduled together. Pods are **ephemeral**: a replacement gets a new name and IP.
- **Labels and selectors:** key/value tags (`app=catalog`). Services and ReplicaSets find their Pods **by label**, not by name.
- **ReplicaSet:** keeps N identical Pods running.
- **Deployment:** manages ReplicaSets; adds declarative updates, rolling updates, revision history and `rollout undo`. You normally create Deployments, not Pods.
- **Service:** a stable DNS name and virtual IP that load-balances across **ready** Pods.
  - **ClusterIP** (default, internal only)
  - **NodePort** (a fixed port on every node)
  - **LoadBalancer** (provisions a cloud load balancer)
  - **ExternalName** (DNS alias)
- **ConfigMap / Secret:** config injected as env vars or mounted files. Secrets are only **base64-encoded, not encrypted** by default.
- **Namespace:** splits one cluster into logical areas (teams, environments, the observability stack).

**Useful commands:** `kubectl apply -f deploy.yaml` · `kubectl get pods -o wide` · `kubectl describe pod <p>` · `kubectl logs <p>` · `kubectl scale deploy/catalog --replicas=5` · `kubectl rollout status|undo deploy/catalog`.

### ★★★ Declarative vs imperative

- **Imperative:** you give step-by-step commands (`docker run`, `kubectl run`, `kubectl scale`). Nothing remembers your intent.
- **Declarative:** you describe the **desired state** in YAML (`kubectl apply -f`), stored in etcd. **Controllers** loop forever: **observe** actual state → **diff** with desired state → **act** to close the gap.

This **reconcile loop** is the foundation of self-healing, drift correction, scaling and GitOps.

![Reconcile loop](figures/img/6c-reconcile-loop.png)

### ★★★ Self-healing, probes, rolling updates

Two levels of recovery:
- **Container crashes or fails its liveness probe:** the **kubelet** restarts the container in place (restart policy, with back-off: `CrashLoopBackOff`).
- **Pod deleted or node lost:** the **ReplicaSet controller** sees fewer replicas than desired and creates a new Pod object; the **scheduler** assigns it to a healthy node; that node's **kubelet** starts it. Meanwhile the **Service** only sends traffic to ready Pods.

![Self-healing sequence](figures/img/6d-self-healing-sequence.png)

**Probes** tell Kubernetes the difference between "running" and "healthy":

| Probe | Question | On failure |
|---|---|---|
| **Readiness** | can it serve traffic now? | Pod removed from Service endpoints (**not** restarted) |
| **Liveness** | is it stuck/dead? | container **restarted** |
| **Startup** | has a slow app finished booting? | holds back the other two until it passes |

In Spring Boot these map to `/actuator/health/readiness` and `/actuator/health/liveness`.

![Readiness vs liveness probes](figures/img/6e-probes.png)

**Rolling update** (default Deployment strategy):
- Pods are replaced a few at a time; a new ReplicaSet grows while the old one shrinks.
- `maxSurge` = extra Pods allowed during the update; `maxUnavailable` = Pods allowed to be down.
- Only **ready** Pods get traffic, so users see **zero downtime**.
- `kubectl rollout undo` scales the previous ReplicaSet back up.

![Rolling update](figures/img/6f-rolling-update.png)

---

## 7. Observability ★★★

| | Monitoring | Observability |
|---|---|---|
| Answers | **known unknowns**: questions decided in advance ("is CPU > 80%?") | **unknown unknowns**: new questions after the fact ("why are German users slower only on iOS?") |
| Tells you | **that** something is wrong | **why** it is wrong |
| Based on | predefined dashboards and thresholds | rich, correlated telemetry you can slice freely |

The term comes from **control theory**: how well a system's internal state can be inferred from its external outputs. Monitoring is a subset of observability.

**Why microservices need it:**
- many services and short-lived Pods; auto-scaling changes the set constantly
- logs disappear with their containers
- one user request crosses many services, so the failing one is hard to find

"SSH in and `tail -f` the log" no longer works.

![Monitoring vs observability](figures/img/7a-monitoring-vs-observability.png)

### ★★★ The three pillars

![Three pillars](figures/img/7b-three-pillars.png)

| Pillar | What it is | Strengths | Key details |
|---|---|---|---|
| **Metrics** | numbers aggregated over time | cheap, fast, **alertable**, show trends | **Counter** (only goes up; query with `rate()`) · **Gauge** (up and down, e.g. memory) · **Histogram** (buckets → p95/p99 latency) |
| **Logs** | timestamped records of discrete events | rich detail and context | **structured JSON**, levels DEBUG < INFO < WARN < ERROR, include the **traceId**; centralise them |
| **Traces** | the path of one request through all services | show **where** time is spent | a trace is a tree of **spans** (trace ID, span ID, parent ID, start, duration); the W3C `traceparent` header propagates context |

**RED method** for services: **R**ate (requests/s), **E**rrors (failed requests/s), **D**uration (latency distribution). Average latency hides outliers; use **percentiles** (p95, p99).

**Correlation is the point:** metrics tell you *something* is wrong → filter logs in the same time window → follow the **trace ID** to the exact service and operation that is slow.

![Correlation workflow](figures/img/7c-correlation-workflow.png)

### ★★ The stack used in the lab (LGTM)

Pipeline: **instrument → collect → store → query/visualise → alert**.
- **Micrometer** (Spring Boot) exposes metrics at `/actuator/prometheus`; **Prometheus** *pulls* (scrapes) them.
- Logs are shipped to **Loki** (queried with LogQL).
- **OpenTelemetry** instruments traces and pushes them to **Tempo** via OTLP.
- **Grafana** queries all three (PromQL, LogQL, TraceQL), draws dashboards, and alerts.

![LGTM telemetry pipeline](figures/img/7d-lgtm-pipeline.png)

---

## 8. CI/CD and GitOps ★★★

### Continuous Integration

**CI** means every developer integrates small changes into the main branch **at least daily**. Every push triggers an **automated build and test**; a broken build is fixed immediately. CI solves:
- "**works on my machine**" (builds run in a clean, standard environment)
- **merge hell** (big, late merges full of conflicts)
- **bugs found weeks later** (fast feedback: the bug is found minutes after the commit that caused it)
- **unreliable manual builds** (automation makes builds repeatable)

### Continuous Delivery vs Continuous Deployment

| Continuous **Delivery** | Continuous **Deployment** |
|---|---|
| every change is **deployable** | every change is **deployed** |
| production release needs a **manual approval** ("push button") | **no manual gate**; fully automated |
| human decides when to release | requires very high test confidence |

Continuous Deployment = Continuous Delivery with the final step automated.

![Delivery vs deployment](figures/img/8b-delivery-vs-deployment.png)

### ★★★ Pipeline

**Build → Test → Package → Deploy.**

![CI/CD with GitOps](figures/img/8a-cicd-gitops-pipeline.png)

1. **Commit stage:** compile, unit tests, code quality and a **vulnerability scan** (Grype) act as a **gate** (shift security left).
2. **Package stage:** build the image and tag it with the **commit SHA**, so every image traces back to exact code.
3. **Registry** (GHCR, ECR, Docker Hub): the versioned **hand-off point** between CI and runtime; stores immutable, scanned images.
4. **Deploy:** the **same immutable image** is promoted through dev → test → prod (only config changes, 12-factor V).

Avoid `latest` in production: it is mutable and untraceable. **Rollback = redeploy the previous tag.**

**Release strategies:** **rolling** (replace gradually), **blue-green** (two full environments, switch traffic at once, instant rollback), **canary** (send a small % of traffic to the new version first, then increase).

**GitHub Actions vocabulary:**
- **workflow:** YAML file in `.github/workflows/`
- **event:** what triggers it (`push`, `pull_request`, `workflow_run`)
- **job:** runs on a fresh **runner**; jobs run in parallel unless linked with `needs:`
- **step:** a shell command or a reusable **action** (e.g. `actions/checkout`)
- **secrets:** `${{ secrets.X }}`, masked in logs

### ★★★ GitOps

**GitOps** (Weaveworks, 2017) makes **Git the single source of truth** for the desired state of the system. Four principles:
1. **Declarative:** the whole system is described as desired state (YAML manifests).
2. **Versioned and immutable:** desired state is stored in Git; every change is a reviewed commit.
3. **Pulled automatically:** an agent **inside the cluster** pulls the desired state.
4. **Continuously reconciled:** the agent detects **drift** between Git and the cluster and corrects it.

| Push-based CD | Pull-based (GitOps) |
|---|---|
| CI server runs `kubectl apply` into the cluster | agent in the cluster (Argo CD, Flux) pulls from Git |
| CI needs **cluster credentials** (big attack surface) | credentials never leave the cluster |
| manual changes in the cluster go unnoticed (drift) | drift is detected and **reverted automatically** |
| rollback = rerun an old pipeline | rollback = **`git revert`** |

**Argo CD** (web UI, app-centric) vs **Flux** (CLI, modular toolkit). Argo CD options used in the lab: **auto-sync**, **prune** (delete resources removed from Git), **self-heal** (undo manual changes).

![Push vs pull](figures/img/8c-push-vs-pull.png)

---

## 9. AWS: Decoupled, Serverless, Microservices ★★

### ★★★ Loose coupling

In a **tightly coupled** system, components call each other directly and synchronously, so they slow down, scale and fail **together**. Loose coupling puts something in between:
- **synchronous:** a load balancer (ELB/ALB) or a stable API contract (API Gateway)
- **asynchronous:** a queue (**SQS**) or a topic (**SNS**)

Queues **buffer traffic spikes** and let producers and consumers scale and fail independently.

![Tight vs loose coupling](figures/img/9a-tight-vs-loose-coupling.png)

| | SQS | SNS | Amazon MQ |
|---|---|---|---|
| Model | queue, point-to-point | topic, pub/sub (**fan-out**) | managed ActiveMQ/RabbitMQ |
| Delivery | consumers **pull** | **pushes** to all subscribers | JMS, AMQP, MQTT (for migrating existing apps) |
| Stores messages | yes, up to 14 days | no | yes |

**Fan-out pattern:** publish once to SNS, which delivers to several SQS queues, each processed by a different consumer.

**SQS essentials:**
- **Standard** queue: at-least-once delivery, best-effort order, nearly unlimited throughput. **FIFO** queue: exactly-once processing, strict order. Consumers must be **idempotent** for Standard queues.
- **Visibility timeout:** while one consumer processes a message it is hidden from others; if the consumer doesn't **delete** it in time, it reappears and is retried.
- **Dead-letter queue (DLQ):** catches messages that fail repeatedly (after `maxReceiveCount`).
- **Long polling:** waits up to 20 s for messages, reducing empty responses and cost.

![SQS visibility timeout](figures/img/9b-sqs-visibility-timeout.png)

### ★★ Serverless

**Serverless** = no servers to manage, automatic scaling (including **to zero**), pay only for actual use, built-in availability. **AWS Lambda** functions:
- are **event-driven**: triggered by S3, SNS, SQS, DynamoDB Streams, API Gateway, EventBridge
- run for at most **15 minutes**, with up to **10 GB** memory
- are **stateless**; state goes to DynamoDB or S3
- get permissions from an **IAM execution role**
- can have **cold starts** (extra latency when a new instance starts)

![Serverless event flow](figures/img/9c-serverless-event-flow.png)

**Lambda or containers?** Lambda for short, spiky, event-driven work; containers (ECS/EKS/Fargate) for long-running, steady, or high-throughput services, or when you need full control of the runtime.

![Lambda or containers decision](figures/img/9d-lambda-or-containers.png)

### ★★ Microservices

A microservice is **autonomous** (developed, deployed and scaled independently, communicating only through an API contract) and **specialised** (one business capability, its **own data store**).

| Monolith | Microservices |
|---|---|
| one codebase and deployment | many small services |
| scale the whole app | scale each service on its own |
| one failure can take everything down | failures isolated |
| one technology stack | pick the best tool per service |
| simple calls, easy debugging | network calls, harder monitoring, distributed data |

**Costs to mention:** network latency and partial failures, data consistency across services, operational and monitoring complexity (which is why observability and automation are required).

**AWS container services:**
- **ECS:** AWS's own container orchestrator.
- **EKS:** managed Kubernetes.
- **Fargate:** serverless compute for ECS or EKS (no nodes to manage).
- **ECR:** container image registry.
- **ALB path routing:** sends `/users` and `/orders` to different services.
- **Step Functions:** coordinates multi-step workflows.

**Migration** uses the **strangler pattern**: put a router/ALB in front of the monolith and move one capability at a time into its own service.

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
| Kubernetes | Deployment → ReplicaSet → Pods · delete a Pod and it comes back · scaling · Service load balancing · readiness gives zero-downtime rollouts · liveness restarts a hung app · rollout undo |
| Observability | Micrometer → Prometheus · JSON logs with trace IDs → Loki · OpenTelemetry → Tempo · PromQL `rate`, `histogram_quantile` · RED dashboard |
| CI/CD + GitOps | commit stage with Grype security gate · package stage on `workflow_run` success · image `:<sha>` in GHCR · Argo CD auto-sync, prune, self-heal |
| AWS labs | SQS decoupling · S3 → Lambda → DynamoDB stream → Lambda → SNS · monolith split into ECS services behind ALB path routing |

---

## 11. Exam Technique and Last-Minute Checklist ★★★

**Answer structure** (each question: (a) 20 marks, (b) 15, (c) 15; ~16 / 12 / 12 minutes):
1. **Define** the term in one precise sentence.
2. **Explain the mechanism** (how it works), ideally with a **labelled diagram**.
3. Give a **concrete example** (Netflix outage, K8s Pod restart, SQS buffering, Argo CD self-heal).
4. For "compare" questions, use a **table**; for "why" questions, give **problem → solution → benefit**.
5. Use the course vocabulary: desired state, reconcile, immutable, stateless, horizontal, decoupled, telemetry, drift.

**Diagrams worth practising:** VM vs container stacks · K8s architecture · reconcile loop · self-healing sequence · three-tier Docker networks · build/release/run · Config Server · three pillars + correlation · CI/CD + GitOps pipeline · push vs pull · tight vs loose coupling.

**Common traps:**
- `EXPOSE` does not publish a port; `-p` does.
- `depends_on` ≠ ready; use a healthcheck.
- Readiness failure removes traffic; liveness failure restarts the container.
- Kubernetes Secrets are base64, not encrypted.
- Only the API server talks to etcd.
- Continuous Delivery has a manual gate; Continuous Deployment does not.
- GitOps is **pull**-based; the CI server holds no cluster credentials.
- SQS Standard can deliver a message more than once: make consumers idempotent.
- Monitoring = known unknowns; observability = unknown unknowns.

**Key terms in one line each:**

| Term | One-line definition |
|---|---|
| Elasticity | resources grow and shrink automatically with demand |
| Desired state | what the system should look like, declared in YAML/Git |
| Reconciliation | controller loop that makes actual state match desired state |
| Drift | difference between the running system and its declared state |
| Immutable artifact | built once, never changed; replaced instead of patched |
| Stateless | instance holds no session data, so any replica can serve any request |
| Idempotent | doing it twice has the same effect as doing it once |
| Span | one timed operation inside a distributed trace |
| Cardinality | number of distinct label values in a metric; high cardinality is costly |
| Fan-out | one message delivered to many consumers (SNS → several SQS) |
| Cold start | extra latency when a serverless function starts a new instance |
| Blast radius | how much of the system one failure can affect |
