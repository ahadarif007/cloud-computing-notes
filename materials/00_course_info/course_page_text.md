# COMP09034 / 9651 Cloud Native Computing — Course Page Snapshot (captured 2026-12-13)

Lecturer: Dr. John French

## Assessment
| Component | Weight | Date |
|---|---|---|
| Written exam (closed book, answer 3 of 4) | 30% | Thu 17 Dec 2026, 15:00–17:00 |
| Academic Paper Presentation | 20% | Slides due 1 Nov 2026 (submitted) |
| Cloud Native Application Project | 50% | Due 10 Jan 2027 23:00, vivas week of 11 Jan |

## Learning Outcomes
- Contrast cloud native practices with traditional models
- Critically appraise cloud application architectures and communication patterns
- Implement modern strategies for building and deploying cloud applications
- Automate cloud infrastructure management
- Evaluate approaches for ensuring the security and resilience of cloud-based systems

## Indicative Syllabus
- Cloud native concepts and rationale
- Microservice and serverless architectures
- Communication patterns (REST, gRPC, event-driven)
- CI / CD
- Containers and container orchestration
- Infrastructure as Code
- Observability and monitoring
- Securing cloud deployments

## Topics (course sections)
| # | Topic | Slides | Lab |
|---|---|---|---|
| 5 | Introduction | introduction-handout.pdf | Intro to Cloud Native Java with Spring Boot |
| 6 | Cloud Native | cloud-native-handout.pdf | — |
| 7 | Cloud Native Configuration | cloud native config-handout.pdf | Cloud Native Configuration (Spring profiles, Spring Cloud Config) |
| 10 | Virtualisation & Intro to Containers | containers_intro.pdf | Intro to Docker |
| 11 | Containers with Docker | containers_with_docker-handout.pdf | Docker & Spring Boot Containerization |
| 12 | Container Orchestration | container_orchestration-handout.pdf | Intro to Kubernetes |
| 13 | Observability & Monitoring | observability-handout.pdf | Observability (LGTM stack) |
| 14 | CI/CD & GitOps | ci_cd-handout.pdf | CI/CD & GitOps (GitHub Actions, GHCR, ArgoCD) |
| 17 | Building Decoupled Architectures (AWS) | ACAv3 M13 deck (pptx) | Decoupled Architecture on AWS (SQS) |
| 18 | Serverless & Microservices (AWS) | ACAv3 M14 deck (pptx) | Serverless on AWS (Lambda, S3, DynamoDB, SNS); Monolith → Microservices (ECS) |

## Section summaries (as published)

**Cloud Native (6):** 2015 AWS outage (Netflix, Reddit); data centres, availability zones, redundancy. Why traditional architectures fail: zero downtime, mobile-first, IoT, continuous deployment, short feedback cycles. CNCF definition; "Three Ps": Platforms, Properties, Practices. Five properties: scalability, loose coupling, resilience, observability, manageability. Four pillars of observability: monitoring, alerting, distributed tracing, log aggregation.

**Cloud Native Configuration (7):** separation of code and config; Fifteen-Factor App (Factor III); bundled → centralised, Git-backed, HTTP config servers; Spring Boot properties, profiles, @ConfigurationProperties, precedence; Spring Cloud Config Server, refresh without restart.

**Virtualisation & Containers (10):** process isolation, virtualisation; mainframes → containers; container architecture, Docker fundamentals; layered filesystems; efficient images.

**Containers with Docker (11):** networking, network isolation; bridge/custom networks, DNS; volumes; multi-stage builds; Docker Compose; registries.

**Container Orchestration (12):** Pods, Deployments, Services, ReplicaSets; lifecycle, scaling, healing.

**Observability (13):** debugging distributed systems; metrics, structured logs, traces; LGTM stack (Loki, Grafana, Tempo, Mimir/Prometheus); correlating three pillars.

**CI/CD & GitOps (14):** build, test, vulnerability scan; GitHub Actions; GHCR images with traceable tags; ArgoCD GitOps; Build → Release → Run.

**Decoupled Architectures (17):** tightly coupled image processing app decoupled with an AWS message queue.

**Serverless (18):** Lambda triggered from S3 and DynamoDB; SNS notifications; monolithic Node.js → microservices on ECS.

## Labs (objectives)
- **Intro / Spring Boot:** WSL, Git, JDK, Gradle; Spring Initializr; skeleton REST API; embedded servers, auto-configuration; cloud native vs traditional.
- **Cloud Native Config:** custom properties, profiles, externalised config (CLI args, JVM props, env vars), Spring Cloud Config server, refresh.
- **Intro to Docker:** images vs containers, Dockerfile, layers, cache.
- **Docker & Spring Boot:** basic vs layered images, image security, Cloud Native Buildpacks, layered JARs.
- **Intro to Kubernetes:** single-node cluster; Pods, Deployments, Services, ReplicaSets; scaling and healing.
- **Observability:** metrics/logs/traces instrumentation, LGTM on K8s, Grafana correlation.
- **CI/CD & GitOps:** local build/test/scan → GitHub Actions; GHCR; ArgoCD.
- **AWS:** CloudShell & IDE; SQS decoupling; Lambda/S3/DynamoDB/SNS; Node.js monolith → ECS microservices.

## Links
- Course: https://vlegalwaymayo.atu.ie/course/view.php?id=16364
- Lab repos (Classroom50): lab-docker-intro, lab-cloud-config, introduction, docker-spring-boot, lab-k8s-intro, lab-observability, lab-cicd-gitops
- AWS Academy labs: courses 189415 / 189416
