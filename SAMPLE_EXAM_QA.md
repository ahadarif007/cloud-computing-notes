# COMP09034 Cloud Native Computing: Sample Exam, Model Answers

Source: [materials/01_exam/Cloud_Native_Sample_Exam.pdf](materials/01_exam/Cloud_Native_Sample_Exam.pdf) · 2 hours · answer 3 of 4 · 50 marks each

Approx. time per question: 40 min. Split it as (a) 16 min, (b) 12 min, (c) 12 min.

---

## Question 1: Cloud Native Properties (CNCF)

### 1(a) Explain three of: scalable, loosely coupled, resilient, manageable, observable (20)

**Scalable.** The application can handle growing (or shrinking) load by changing the resources it uses, ideally *horizontally* (more instances) rather than vertically (a bigger machine). In a distributed application, any instance can serve any request, so throughput grows roughly linearly as instances are added. On the cloud this uses *elasticity*: capacity is provisioned and released automatically so supply tracks demand, and you pay only for what is used.

**Loosely coupled.** Components depend on each other only through stable, well-defined interfaces (APIs, messages, events), not shared code, shared databases or knowledge of each other's internals or locations. Each component can then be developed, deployed, scaled and fail *independently*. A change to one service, or its unavailability, does not force changes or outages in the others.

**Resilient.** The system keeps providing acceptable service when parts of it fail, and recovers automatically. At cloud scale failure is normal: with 10,000 servers that each have a 30-year MTBF, one fails every day, and disks, networks and whole availability zones fail too. A resilient application assumes failure, isolates it so it does not cascade, degrades gracefully and heals itself. The 2015 AWS US-East-1 outage shows why: major sites went down, and Netflix was affected but recovered quickly because it was designed to run across several regions.

*(Alternatives)*
**Observable:** you can infer internal state and answer new questions about behaviour from the telemetry the system emits (metrics, logs, traces).
**Manageable:** behaviour can be changed from outside without rebuilding or redeploying code, through externalised configuration, feature flags and declarative management.

### 1(b) A pattern or practice for each (15)

![Five properties mapped to patterns](figures/img/2c-five-properties.png)

- **Scalable → stateless horizontal scaling behind a load balancer.** Keep session and state out of the instance (in a DB or cache, per 12-factor VI *Processes*) so any replica can serve any request. A load balancer (K8s Service, AWS ALB) spreads traffic. An auto-scaler (K8s Horizontal Pod Autoscaler, EC2 Auto Scaling) adds or removes replicas from metrics such as CPU or queue depth.
- **Loosely coupled → asynchronous messaging.** The producer puts work on a queue (SQS) or publishes an event to a topic (SNS) instead of calling the consumer directly. Producer and consumer no longer need to be up at the same time or run at the same speed, and either can scale or change on its own. The queue also buffers traffic spikes. Combined with microservices that each own their data, this removes hidden coupling.
- **Resilient → redundancy plus self-healing orchestration.** Run several replicas spread across availability zones. Kubernetes liveness and readiness probes and the ReplicaSet controller restart or replace failed Pods and keep traffic away from unready ones. Clients use timeouts, retries with exponential backoff and circuit breakers so one slow dependency does not exhaust threads and cascade.

*(Observable → three pillars with correlation IDs, e.g. OpenTelemetry + Prometheus/Loki/Tempo. Manageable → centralised Git-backed config server + env vars + `/actuator/refresh`.)*

### 1(c) Why these matter more from hundreds to millions of users globally (15)

![Failure probability at scale](figures/img/qa-1c-failure-at-scale.png)

| Hundreds of users | Millions of users, global |
|---|---|
| 1–2 servers; a failure is rare and an outage hurts few people | thousands of instances; **failure is constant** and outages cost money and reputation |
| load is predictable, so overprovisioning is cheap | spiky, time-zone-driven load; overprovisioning is very expensive, so **elasticity** is needed |
| one team, one codebase | many teams must release independently and often, so **loose coupling** is needed |
| SSH and read the log | hundreds of ephemeral pods across regions, so **observability** is the only way to debug |
| config edits by hand | many services × environments × regions, so **manageable** central config is needed |

- **Scalability:** demand rises by orders of magnitude and varies by region and time of day. Vertical scaling hits a ceiling and has a single point of failure. Only horizontal, elastic scaling keeps latency acceptable and cost proportional to use.
- **Resilience:** the probability that *something* is broken at any moment approaches 1 as component count grows. Users expect zero downtime across time zones, with no maintenance window. The design has to tolerate the loss of nodes, AZs, even regions (multi-AZ/multi-region, as Netflix did).
- **Loose coupling:** large systems are built by many teams. Tight coupling means coordinated big-bang releases, slow feedback and cascading failures. Decoupling lets each service scale to its own load profile and deploy many times a day.
- **Observability / manageability:** at this scale nobody can hold the whole system in their head. Unknown-unknown failure modes appear, so rich telemetry and automated, declarative management replace manual operation.

---

## Question 2: Containers, Docker Networks, Configuration

### 2(a) Containers vs virtual machines: what is virtualised, overhead, startup time (20)

![Virtual machines vs containers](figures/img/4a-vm-vs-container.png)

**What is virtualised.**
- *VM (hardware virtualisation):* a hypervisor presents virtual CPU, memory, disk and network devices. Type 1 (ESXi, KVM, Xen) runs on bare metal; Type 2 (VirtualBox) runs on a host OS. Each VM boots a **complete guest OS with its own kernel**, so different OSes can share one host. Isolation is strong because the boundary is the hardware abstraction.
- *Container (OS-level virtualisation):* the **operating system** is virtualised. All containers share the **host kernel**. Each one gets an isolated user-space view through **Linux namespaces** (PID, NET, MNT, UTS, IPC, USER: what a process can *see*), and resource limits through **cgroups** (CPU, memory, I/O: what it can *use*). A container is just an isolated process with its own root filesystem built from image layers. The lab showed this: `uname -r` gives the same kernel inside and outside the container, while `/etc/os-release` differs.

**Resource overhead.**
- VM: each instance carries a full OS (GBs of disk, hundreds of MB of RAM, its own background services), and the hypervisor adds an emulation/translation layer. Density is low: tens of VMs per host.
- Container: no guest OS, so the overhead is close to a native process. Images are MBs, and shared read-only layers are stored and cached once on disk. Density is high: hundreds of containers per host. The trade-off is weaker isolation, because a kernel vulnerability affects every container.

**Startup time.**
- VM: **minutes or tens of seconds**, since it must boot the BIOS/firmware, the kernel and init services.
- Container: **milliseconds to seconds**, since it only starts a process in new namespaces; the kernel is already running. This is what makes rapid auto-scaling, self-healing and disposability (12-factor IX) practical.

| | VM | Container |
|---|---|---|
| Virtualises | hardware | OS (kernel shared) |
| Unit contains | guest OS + kernel + app | app + dependencies |
| Size | GB | MB |
| Startup | minutes | ms–seconds |
| Isolation | strong | process-level (weaker) |
| Typical use | multi-tenant isolation, different OS | microservices, CI, dense packing |

### 2(b) Three-tier Docker network design with least privilege (15)

![Least-privilege three-tier Docker networks](figures/img/5a-docker-three-tier-networks.png)

```bash
docker network create frontend-net
docker network create --internal backend-net
docker run -d --name db  --network backend-net  -v dbdata:/var/lib/postgresql/data postgres
docker run -d --name api --network backend-net  myapi
docker network connect frontend-net api
docker run -d --name web --network frontend-net -p 443:443 myweb
```

Reasoning:
- **Two user-defined bridge networks.** Containers only talk to containers on a shared network. User-defined bridges also give **DNS by container name** (`api`, `db`), so no hard-coded IPs that change on restart, and they isolate the app from unrelated containers on the default bridge.
- **web** is on `frontend-net` only and is the **only container with a published port**. It can reach `api` but has **no route to the database**.
- **api** is the only container on **both** networks. It is the single controlled path between tiers.
- **db** is on `backend-net` only, with **no published port**. `--internal` also blocks outbound internet, so a compromised DB cannot exfiltrate data or pull tooling.
- Result: web ↔ api ✓, api ↔ db ✓, web ✗ db, internet ✗ api/db. Each component can reach only what it needs (**least privilege**). Compromising the frontend does not expose the data tier (**defence in depth**). The communication paths are explicit and auditable.
- Extras: run containers as non-root, give the DB a named volume for persistence, pass credentials as secrets or env vars rather than baking them into images, and avoid `--network host`, which removes isolation.

### 2(c) Why centralised configuration matters as services and environments grow (15)

![Config sprawl vs centralised config](figures/img/qa-2c-config-sprawl.png)

Config sprawl grows multiplicatively: *services × environments × instances* (for example 30 services × 4 environments = 120 config sets, on hundreds of instances). Local config files bundled with or placed beside each service cannot keep up:

| Problem with local files | How centralised config (e.g. Spring Cloud Config + Git) solves it |
|---|---|
| **Inconsistency/drift**: copies diverge; instances of one service run different values | a single source of truth; every instance fetches the same versioned config |
| **Change cost**: a shared value (DB host, feature flag) must be edited in N places, often with a rebuild/redeploy | change once in Git; services pick it up at startup or via **refresh without restart** (`/actuator/refresh`, webhook/bus) |
| **No audit trail**: who changed what, when? | Git history, PR review, and rollback with `git revert` |
| **Secrets** scattered in files or even in VCS inside artifacts | central secrets handling: encryption, Vault/Secrets Manager backends, access control |
| **Environment proliferation**: separate artifacts per environment break *build once, run anywhere* | the same immutable artifact everywhere; `{app}-{profile}.yml` supplies per-environment values (12-factor III, X) |
| **No runtime agility** for incidents (log level, rate limits, circuit-breaker thresholds) | dynamic update of operational parameters live |

Caveats worth mentioning: the config server becomes critical infrastructure, so it needs HA instances, client-side caching or fallback, and timeouts with retries/backoff. Refreshes need care: version the config and roll changes out gradually.

---

## Question 3: Observability and Kubernetes

### 3(a) Known unknowns vs unknown unknowns; monitoring vs observability (20)

![Monitoring vs observability](figures/img/7a-monitoring-vs-observability.png)

- **Known unknowns** are questions you can anticipate even though the answer changes: *what is the error rate? p99 latency? memory use? is the health check passing? is the disk filling up?* You decide in advance what to measure and set thresholds.
- **Unknown unknowns** are problems you did not predict and so did not instrument for specifically: *why do requests fail only on Tuesdays? why is only this one customer affected? why are requests from Germany slower than from Ireland? what happens when services A, B and C interact under load?*
- **Monitoring** handles known unknowns. It collects predefined metrics, compares them to thresholds and alerts. It is necessary but limited: it tells you *that* something is wrong (CPU > 80%, error rate > 1%) and only for the failure modes someone thought of.
- **Observability** (from control theory: a system is observable if its internal state can be worked out from its external outputs) handles unknown unknowns. Services are instrumented to emit rich, contextual telemetry, the **three pillars**: metrics (what), structured logs (why, with context) and distributed traces (where time goes across services), linked by shared IDs (trace ID in logs). Engineers can then ask *new* questions after the fact without shipping new code.
- **Why it matters in cloud native:** with 50+ microservices, hundreds of ephemeral pods, auto-scaling and multi-AZ deployments, most failures are emergent and novel, and the failing pod may no longer exist. SSH plus `tail -f` and a fixed dashboard cannot explain them. Monitoring stays as the *alerting* layer on top of an observable system. Example workflow: an alert fires on the error-rate metric (monitoring) → filter logs for that endpoint and time → take a trace ID → the trace reveals a slow DB query in one service (observability).

### 3(b) Kubernetes control plane components and responsibilities (15)

![Kubernetes cluster architecture](figures/img/6a-k8s-architecture.png)

| Component | Responsibility |
|---|---|
| **kube-apiserver** | Front end of the control plane. Exposes the RESTful Kubernetes API that kubectl, controllers, kubelets and CI use. Authenticates, authorises and validates (admission) requests, persists objects, and is the **only component that talks to etcd**. Scales horizontally. |
| **etcd** | Distributed, consistent key-value store (Raft); the **single source of truth** for all cluster state: Pods, Deployments, Services, ConfigMaps, Secrets, desired and actual status. Run as 3–5 replicas for HA; it must be backed up. |
| **kube-scheduler** | Watches for newly created Pods with no node assigned and **chooses a node** for each. It filters out infeasible nodes (resource requests, taints, node selectors, affinity) and scores the rest. It only writes the binding; it does not start containers. |
| **kube-controller-manager** | Runs the **controllers**: control loops that watch actual state through the API server and act to move it towards the desired state. Examples: ReplicaSet/Deployment controllers (replica counts, rolling updates), Node controller (node health, evicting Pods from dead nodes), Job, EndpointSlice and ServiceAccount controllers. |
| **cloud-controller-manager** (when on a cloud) | Integrates with the cloud provider API: provisions load balancers for `LoadBalancer` Services, manages routes, and handles node lifecycle against cloud VMs. |

(Worker node, for contrast: **kubelet** runs and probes Pods and reports status · **kube-proxy** routes Service traffic · **container runtime** such as containerd/CRI-O, via CRI.) The control plane makes the decisions; the nodes carry them out.

### 3(c) How Kubernetes self-heals Pods (15)

Self-healing comes from the **declarative desired-state model plus continuous reconciliation**. A Deployment declares `replicas: 3`; the system keeps working to make actual = desired.

![Two self-healing paths](figures/img/qa-3c-self-healing-paths.png)

![Self-healing message sequence](figures/img/6d-self-healing-sequence.png)

1. **Container-level failure (process crash or hang).** The **kubelet** on the node watches its containers. If the process exits, or the **liveness probe** (e.g. HTTP `/actuator/health`) fails `failureThreshold` times, the kubelet **restarts the container** in the same Pod under the `restartPolicy`, with exponential backoff (CrashLoopBackOff) if it keeps failing. It reports status to the API server.
2. **Pod-level failure (Pod deleted or evicted, or the node lost).** The kubelet stops heartbeating, so the **node controller** marks the node `NotReady` and its Pods are evicted. The **ReplicaSet controller** (in kube-controller-manager), watching through the API server, sees actual replicas (2) < desired (3) and **creates a replacement Pod** object, stored in **etcd**.
3. **Rescheduling.** The **kube-scheduler** spots the unscheduled Pod and binds it to a healthy node with capacity. That node's **kubelet** has the **container runtime** pull the image and start the container.
4. **Traffic safety.** The new Pod gets a new IP. The **Service**/EndpointSlice adds it only after its **readiness probe** passes; kube-proxy then routes to it. In the lab, Spring Boot took 20–30 s to start, and without a readiness probe users saw 502/503 errors.
5. Unhealthy-but-running Pods failing readiness are removed from load balancing until they recover.

Components involved: kubelet, container runtime, API server, etcd, controller manager (ReplicaSet and Node controllers), scheduler, Service/kube-proxy. In the lab, deleting a Pod produced an immediate replacement with a newer AGE, and `kill -9` on the Java process led to a liveness restart.

---

## Question 4: CI, Registries, GitOps

### 4(a) Problems Continuous Integration addresses (20)

![Without CI vs with CI](figures/img/qa-4a-ci-feedback.png)

**Definition:** developers integrate small changes into a shared mainline frequently (at least daily). Every push triggers an **automated build and test** on a CI server (e.g. GitHub Actions). Broken builds are fixed immediately and the build is kept fast.

- **Integration problems.** Long-lived branches drift apart, so merging at the end of a sprint ("merge hell") causes large conflicts and subtle semantic breakages that are hard to untangle. CI forces **small, frequent integrations**, so conflicts are small and resolved while the context is fresh. The mainline is always in a **buildable, releasable** state and everyone builds on current code.
- **Feedback loops.** Without CI, a defect may surface days or weeks later (in QA or production). By then the developer has moved on, context switching is expensive, and the root cause is buried in a large change set. CI gives **feedback within minutes of the commit**: which change broke what is obvious (small diff), so debugging is cheap. Shorter loops reduce risk and allow more frequent releases.
- **Build reliability.** Manual builds are inconsistent: "works on my machine", hidden local dependencies, skipped tests, wrong versions, human error. CI runs the **same codified, repeatable steps on a clean, fresh environment** every time (checkout → install deps → compile → unit/integration tests → quality and **vulnerability scans** such as Grype → report). That gives reproducible builds, catches missing dependencies early, replaces tribal knowledge with a version-controlled pipeline definition (YAML), and makes build status visible to the whole team.
- Overall: early bug detection, fewer integration problems, confidence in the codebase, and the foundation for Continuous Delivery/Deployment.

### 4(b) Container registries in CI/CD; source code to deployed container (15)

**Role of the registry:** the central, versioned store and **hand-off point** between CI (which builds and pushes images) and runtime environments (which pull them). Examples: Docker Hub, GHCR, Amazon ECR, Azure ACR, Google Artifact Registry. It provides:
- **Immutable, versioned artifacts.** One image is built once and promoted unchanged through dev → staging → prod (12-factor *build, release, run* and *dev/prod parity*).
- **Traceability and rollback** through tags (the commit SHA maps an image to exact source); redeploying a previous tag is a rollback.
- **Access control** (private repos, pull secrets/IAM), **vulnerability scanning**, and layer de-duplication and caching for fast pulls.

![Registry hand-off](figures/img/qa-4b-registry-flow.png)

1. **Commit/push** triggers the pipeline.
2. **Commit stage:** compile, run tests and a security scan; stop if anything fails.
3. **Package stage:** `docker build` from the Dockerfile (multi-stage, non-root) produces the image.
4. **Tag** it traceably: commit SHA, plus semantic version; avoid relying on `latest` in production.
5. **Push** to the registry using credentials from CI secrets (`GITHUB_TOKEN` with `packages: write`).
6. **Release/deploy:** update the deployment manifest with the new tag (push model: pipeline runs `kubectl apply`; GitOps: commit the tag to the config repo).
7. **Run:** the cluster's container runtime **pulls** the image from the registry (with an image pull secret if private), and Kubernetes rolls the new Pods out gradually behind readiness probes.

### 4(c) GitOps principles; pull vs push deployment (15)

**GitOps** (term from Weaveworks, 2017): Git is the **single source of truth** for the desired state of infrastructure and applications. An automated agent makes the live system match Git.

| Principle | Meaning |
|---|---|
| **Declarative** | the whole system (K8s manifests, Helm/Kustomize) describes *what* should exist, not the steps |
| **Versioned and immutable** | desired state lives in Git: every change is a commit, reviewed by PR, attributable, revertible |
| **Pulled automatically** | software agents (Argo CD, Flux) running *inside* the cluster pull approved state from Git |
| **Continuously reconciled** | agents constantly compare actual vs desired and correct **drift** (self-heal) |

![Push vs pull deployment](figures/img/8c-push-vs-pull.png)

| | Push (traditional CD) | Pull (GitOps) |
|---|---|---|
| Who deploys | external CI pipeline | agent inside the cluster |
| Credentials | CI needs cluster admin credentials and network access to the API, a large attack surface | **no cluster credentials outside**; only read access to Git (and the registry) is needed |
| Trigger | pipeline run, one-shot | continuous reconciliation loop |
| Drift (manual `kubectl edit`) | goes undetected until the next deploy | **detected and reverted** automatically (self-heal) |
| Source of truth | pipeline scripts plus whatever is in the cluster | the Git repository |
| Audit / rollback | pipeline logs; rollback is a re-run | Git history; **rollback = `git revert`** |
| Recreate env | re-run pipelines | point a new cluster at the repo |

Benefits: auditability, reproducibility, easy rollback, better security, self-healing. CI still builds, tests and pushes images; GitOps only changes *how deployment happens*, cleanly separating concerns (Actions builds; Argo CD deploys; Git is the truth). In the lab, Argo CD was configured with **auto-sync, prune and self-heal**. *"If it's not in Git, it doesn't exist."*
