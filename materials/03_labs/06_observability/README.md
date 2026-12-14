<img src="./atuLogo2.jpg" height="200" align="centre"/>

# ATU Cloud Native Computing

# Lab: **Observability and Monitoring with the LGTM Stack**

## Lab Objectives

In this lab you'll:

- Experience the challenges of debugging distributed systems without proper observability
- Instrument a Spring Boot application with metrics, structured logs, and traces
- Deploy the LGTM stack (Loki, Grafana, Tempo, Mimir/Prometheus) to Kubernetes
- Use Grafana to visualise and correlate metrics, logs, and traces
- Understand how the three pillars of observability work together in practice

## Introduction

In the lecture, we explored why traditional monitoring falls short for cloud native systems. When your application runs as multiple replicas across a distributed infrastructure, questions like "Why is this request slow?" or "What happened at 3:47 AM?" become surprisingly difficult to answer.

The three pillars of observability address this challenge:

- **Metrics** tell you *what* is happening (request rates, error counts, latency percentiles)
- **Logs** tell you *why* something happened (detailed event records with context)
- **Traces** tell you *where* time is spent (the journey of a request across services)

In this lab, you'll instrument the catalog-service application with all three pillars and deploy the LGTM stack to collect, store, and visualise this telemetry data. By the end, you'll be able to trace a single request from ingress through your application, correlating metrics, logs, and traces in a unified dashboard.

## Prerequisites

Before starting this lab, ensure you have:

- Docker Desktop running with Kubernetes enabled

Verify your setup:

```bash
kubectl cluster-info
kubectl get nodes
```

## Part 1: Experiencing the Problem (Discovery Exercise)

Before we add observability tooling, let's experience what debugging looks like without it.

### Deploying the Application

1. Navigate to the catalog-service directory included in this repo and build a Docker image:

   ```bash
   docker build -t catalog-service:1.0 .
   ```

2. Update the Kubernetes deployment file `deployment.yaml` so that it will deploy 3 replicas:

   ```yaml
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: catalog-service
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
           - containerPort: 9001
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: catalog-service
   spec:
     type: LoadBalancer
     selector:
       app: catalog-service
     ports:
     - port: 9001
       targetPort: 9001
   ```

3. Deploy to Kubernetes:

   ```bash
   kubectl apply -f deployment.yaml
   ```

4. Wait for pods to be ready:

   ```bash
   kubectl get pods -w
   ```

### The Debugging Challenge

Now imagine you receive a report that "the application was slow yesterday afternoon." How would you investigate?

1. Try to find which pod handled a specific request:

   ```bash
   # Make a request
   http :9001/
   
   # Which pod handled it?
   kubectl logs deployment/catalog-service
   ```

   You'll see logs from all pods interleaved. Can you tell which pod handled your request?

2. Try to understand request latency:

   ```bash
   # Make several requests
   for i in {1..10}; do http :9001/; done
   
   # How long did each take? Which was slowest? Why?
   ```

   Without metrics, you have no visibility into request timing.

3. Imagine one pod is behaving differently. How would you know?

   ```bash
   kubectl logs <pod-name-1>
   kubectl logs <pod-name-2>
   kubectl logs <pod-name-3>
   ```

   You'd need to check each pod individually and manually correlate timestamps.

**Reflection:** This manual approach doesn't scale. With dozens of services and hundreds of pods, finding the root cause of an issue becomes like searching for a needle in a haystack. This is why we need proper observability.

## Part 2: Instrumenting the Application

Before we can collect telemetry, our application needs to emit it. We'll add Spring Boot Actuator for metrics, configure structured logging, and add OpenTelemetry for distributed tracing.

### Adding Dependencies

1. Update your `build.gradle` file to include the necessary dependencies:

   ```groovy
   dependencies {
       // Existing dependencies...
       
       // Spring Boot Actuator for health checks and metrics
       implementation 'org.springframework.boot:spring-boot-starter-actuator'
       
       // Micrometer Prometheus registry for metrics export
       runtimeOnly 'io.micrometer:micrometer-registry-prometheus'
       
       // OpenTelemetry for distributed tracing
       implementation 'io.micrometer:micrometer-tracing-bridge-otel'
       implementation 'io.opentelemetry:opentelemetry-exporter-otlp'
   }
   ```

### Configuring Actuator Endpoints

3. Update your `application.yml` to expose the necessary endpoints:

   ```yaml
   spring:
     application:
       name: catalog-service
   
   management:
     endpoints:
       web:
         exposure:
           include: health,info,metrics,prometheus
     endpoint:
       health:
         show-details: always
     metrics:
       tags:
         application: ${spring.application.name}
   ```

   This configuration:
   - Exposes health, info, metrics, and prometheus endpoints
   - Shows detailed health information
   - Adds an `application` label to all metrics for identification

### Configuring Structured Logging

4. Create a `logback-spring.xml` file in `src/main/resources/`:

   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <configuration>
       <include resource="org/springframework/boot/logging/logback/defaults.xml"/>
       
       <!-- Console output with JSON formatting for production -->
       <springProfile name="!local">
           <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender">
               <encoder class="net.logstash.logback.encoder.LogstashEncoder">
                   <includeMdcKeyName>traceId</includeMdcKeyName>
                   <includeMdcKeyName>spanId</includeMdcKeyName>
               </encoder>
           </appender>
       </springProfile>
       
       <!-- Pretty console output for local development -->
       <springProfile name="local">
           <appender name="CONSOLE" class="ch.qos.logback.core.ConsoleAppender">
               <encoder>
                   <pattern>%d{HH:mm:ss.SSS} [%thread] %-5level %logger{36} - %msg%n</pattern>
               </encoder>
           </appender>
       </springProfile>
       
       <root level="INFO">
           <appender-ref ref="CONSOLE"/>
       </root>
   </configuration>
   ```

This configuration makes your application output human-readable logs during local development but automatically switches to JSON-formatted logs (with trace IDs included) in production, so that log aggregation tools like Loki can easily parse, index, and correlate logs across distributed services.

5. Add the Logstash encoder dependency for JSON logging:

   **Gradle:**

   ```groovy
   implementation 'net.logstash.logback:logstash-logback-encoder:7.4'
   ```

Logstash collects logs from various sources, transforms them (often into JSON), and forwards them to a log aggregation system.

### Configuring Tracing

6. Add tracing configuration to `application.yml`:

   ```yaml
   management:
     tracing:
       sampling:
         probability: 1.0  # Sample 100% of traces (reduce in production)
     otlp:
       tracing:
         endpoint: http://tempo:4318/v1/traces
   
   logging:
     pattern:
       level: "%5p [${spring.application.name:},%X{traceId:-},%X{spanId:-}]"
   ```

   This configuration:
   - Samples all traces (set to 1.0 for development; reduce in production)
   - Sends traces to Tempo via OTLP protocol
   - Includes trace and span IDs in log output for correlation

### Testing the Instrumentation Locally

7. Rebuild your application and test the endpoints:


```bash
// scaling down older pods -- might need it later
kubectl scale deployment/catalog-service --replicas=0
```
```bash
// running on different port as 9001 is already occupied
SERVER_PORT=9002 ./gradlew bootRun
   ./gradlew bootRun    
```

8. In another terminal, verify the Actuator endpoints:

   ```bash
   # Health endpoint
   http :9002/actuator/health
   
   # Prometheus metrics endpoint
   http :9002/actuator/prometheus
   ```

9. Look for key metrics in the Prometheus output:

   ```bash
   http :9001/actuator/prometheus | grep http_server_requests
   ```

   You should see metrics like:
   - `http_server_requests_seconds_count` - number of requests
   - `http_server_requests_seconds_sum` - total request time
   - `http_server_requests_seconds_bucket` - histogram buckets for percentile calculation

### Rebuilding the Container Image

10. Stop the local application and rebuild the Docker image:

    ```bash
    docker build -t catalog-service:2.0 .
    ```

11. Update `deployment.yaml` to use the new image and add environment variables for tracing:

    ```yaml
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: catalog-service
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
            env:
            - name: MANAGEMENT_OTLP_TRACING_ENDPOINT
              value: "http://tempo.observability.svc.cluster.local:4318/v1/traces"
            readinessProbe:
              httpGet:
                path: /actuator/health
                port: 9001
              initialDelaySeconds: 20
              periodSeconds: 5
            livenessProbe:
              httpGet:
                path: /actuator/health
                port: 9001
              initialDelaySeconds: 60
              periodSeconds: 10
    ```

12. Apply the updated deployment:

    ```bash
    kubectl apply -f deployment.yaml
    ```

13. Verify the Prometheus endpoint is accessible:

    ```bash
    kubectl port-forward deployment/catalog-service 9001:9001 &
    http :9001/actuator/prometheus | head -50
    ```

## Part 3: Deploying the LGTM Stack

Now we'll deploy the observability backend: Prometheus for metrics, Loki for logs, Tempo for traces, and Grafana for visualisation.

### Creating the Observability Namespace

1. Create a dedicated namespace for observability components:

   ```bash
   kubectl create namespace observability
   ```
This step creates a Kubernetes namespace called "observability," which acts as a virtual cluster within your physical cluster to logically isolate and organize all the monitoring components (Prometheus, Loki, Tempo, and Grafana) separate from your application workloads, providing resource separation, access control, and easier management.

### Deploying Prometheus

Prometheus will scrape metrics from our application pods.

2. Create a file called `prometheus.yaml`:

   ```yaml
   apiVersion: v1
   kind: ConfigMap
   metadata:
     name: prometheus-config
     namespace: observability
   data:
     prometheus.yml: |
       global:
         scrape_interval: 15s
         evaluation_interval: 15s
       
       scrape_configs:
         - job_name: 'prometheus'
           static_configs:
             - targets: ['localhost:9090']
         
         - job_name: 'catalog-service'
           kubernetes_sd_configs:
             - role: pod
               namespaces:
                 names:
                   - default
           relabel_configs:
             - source_labels: [__meta_kubernetes_pod_label_app]
               action: keep
               regex: catalog-service
             - source_labels: [__meta_kubernetes_pod_ip]
               action: replace
               target_label: __address__
               regex: (.+)
               replacement: ${1}:9001
           metrics_path: /actuator/prometheus
   ---
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: prometheus
     namespace: observability
   spec:
     replicas: 1
     selector:
       matchLabels:
         app: prometheus
     template:
       metadata:
         labels:
           app: prometheus
       spec:
         serviceAccountName: prometheus
         containers:
         - name: prometheus
           image: prom/prometheus:v2.47.0
           args:
             - '--config.file=/etc/prometheus/prometheus.yml'
             - '--storage.tsdb.path=/prometheus'
             - '--web.enable-lifecycle'
           ports:
           - containerPort: 9090
           volumeMounts:
           - name: config
             mountPath: /etc/prometheus
           - name: storage
             mountPath: /prometheus
         volumes:
         - name: config
           configMap:
             name: prometheus-config
         - name: storage
           emptyDir: {}
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: prometheus
     namespace: observability
   spec:
     selector:
       app: prometheus
     ports:
     - port: 9090
       targetPort: 9090
   ---
   apiVersion: v1
   kind: ServiceAccount
   metadata:
     name: prometheus
     namespace: observability
   ---
   apiVersion: rbac.authorization.k8s.io/v1
   kind: ClusterRole
   metadata:
     name: prometheus
   rules:
   - apiGroups: [""]
     resources: ["pods", "nodes", "services", "endpoints"]
     verbs: ["get", "list", "watch"]
   ---
   apiVersion: rbac.authorization.k8s.io/v1
   kind: ClusterRoleBinding
   metadata:
     name: prometheus
   roleRef:
     apiGroup: rbac.authorization.k8s.io
     kind: ClusterRole
     name: prometheus
   subjects:
   - kind: ServiceAccount
     name: prometheus
     namespace: observability
   ```

3. Apply the Prometheus configuration:

   ```bash
   kubectl apply -f prometheus.yaml
   ```

4. Wait for Prometheus to be ready:

   ```bash
   kubectl get pods -n observability -w
   ```

5. Verify Prometheus is scraping the catalog-service:

   ```bash
   kubectl port-forward -n observability svc/prometheus 9090:9090 &
   ```

   Open http://localhost:9090/targets in your browser. You should see the catalog-service targets listed as "UP".

### Deploying Loki

Loki will aggregate logs from our application.

6. Create a file called `loki.yaml`:

   ```yaml
   apiVersion: v1
   kind: ConfigMap
   metadata:
     name: loki-config
     namespace: observability
   data:
     loki.yaml: |
       auth_enabled: false
       
       server:
         http_listen_port: 3100
       
       common:
         path_prefix: /loki
         storage:
           filesystem:
             chunks_directory: /loki/chunks
             rules_directory: /loki/rules
         replication_factor: 1
         ring:
           kvstore:
             store: inmemory
       
       schema_config:
         configs:
           - from: 2020-10-24
             store: boltdb-shipper
             object_store: filesystem
             schema: v11
             index:
               prefix: index_
               period: 24h
       
       limits_config:
         allow_structured_metadata: true
   ---
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: loki
     namespace: observability
   spec:
     replicas: 1
     selector:
       matchLabels:
         app: loki
     template:
       metadata:
         labels:
           app: loki
       spec:
         containers:
         - name: loki
           image: grafana/loki:2.9.0
           args:
             - '-config.file=/etc/loki/loki.yaml'
           ports:
           - containerPort: 3100
           volumeMounts:
           - name: config
             mountPath: /etc/loki
           - name: storage
             mountPath: /loki
         volumes:
         - name: config
           configMap:
             name: loki-config
         - name: storage
           emptyDir: {}
   ---
   apiVersion: v1
   kind: Service
   metadata:
     name: loki
     namespace: observability
   spec:
     selector:
       app: loki
     ports:
     - port: 3100
       targetPort: 3100
   ```

7. Apply the Loki configuration:

   ```bash
   kubectl apply -f loki.yaml
   ```

### Deploying Promtail

Promtail collects logs from pods and sends them to Loki.

8. Create a file called `promtail.yaml`:

   ```yaml
   apiVersion: v1
   kind: ConfigMap
   metadata:
     name: promtail-config
     namespace: observability
   data:
     promtail.yaml: |
       server:
         http_listen_port: 9080
         grpc_listen_port: 0
       
       positions:
         filename: /tmp/positions.yaml
       
       clients:
         - url: http://loki.observability.svc.cluster.local:3100/loki/api/v1/push
       
       scrape_configs:
         - job_name: kubernetes-pods
           kubernetes_sd_configs:
             - role: pod
           relabel_configs:
             - source_labels: [__meta_kubernetes_pod_label_app]
               target_label: app
             - source_labels: [__meta_kubernetes_pod_name]
               target_label: pod
             - source_labels: [__meta_kubernetes_namespace]
               target_label: namespace
           pipeline_stages:
             - json:
                 expressions:
                   level: level
                   message: message
                   traceId: traceId
                   spanId: spanId
             - labels:
                 level:
                 traceId:
   ---
   apiVersion: apps/v1
   kind: DaemonSet
   metadata:
     name: promtail
     namespace: observability
   spec:
     selector:
       matchLabels:
         app: promtail
     template:
       metadata:
         labels:
           app: promtail
       spec:
         serviceAccountName: promtail
         containers:
         - name: promtail
           image: grafana/promtail:2.9.0
           args:
             - '-config.file=/etc/promtail/promtail.yaml'
           volumeMounts:
           - name: config
             mountPath: /etc/promtail
           - name: varlog
             mountPath: /var/log
             readOnly: true
           - name: varlibdockercontainers
             mountPath: /var/lib/docker/containers
             readOnly: true
         volumes:
         - name: config
           configMap:
             name: promtail-config
         - name: varlog
           hostPath:
             path: /var/log
         - name: varlibdockercontainers
           hostPath:
             path: /var/lib/docker/containers
   ---
   apiVersion: v1
   kind: ServiceAccount
   metadata:
     name: promtail
     namespace: observability
   ---
   apiVersion: rbac.authorization.k8s.io/v1
   kind: ClusterRole
   metadata:
     name: promtail
   rules:
   - apiGroups: [""]
     resources: ["pods", "nodes"]
     verbs: ["get", "list", "watch"]
   ---
   apiVersion: rbac.authorization.k8s.io/v1
   kind: ClusterRoleBinding
   metadata:
     name: promtail
   roleRef:
     apiGroup: rbac.authorization.k8s.io
     kind: ClusterRole
     name: promtail
   subjects:
   - kind: ServiceAccount
     name: promtail
     namespace: observability
   ```

9. Apply the Promtail configuration:

   ```bash
   kubectl apply -f promtail.yaml
   ```

### Deploying Tempo

Tempo stores distributed traces.

10. Create a file called `tempo.yaml`:

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: tempo-config
      namespace: observability
    data:
      tempo.yaml: |
        server:
          http_listen_port: 3200
        
        distributor:
          receivers:
            otlp:
              protocols:
                http:
                  endpoint: 0.0.0.0:4318
                grpc:
                  endpoint: 0.0.0.0:4317
        
        storage:
          trace:
            backend: local
            local:
              path: /tmp/tempo/blocks
            wal:
              path: /tmp/tempo/wal
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: tempo
      namespace: observability
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: tempo
      template:
        metadata:
          labels:
            app: tempo
        spec:
          containers:
          - name: tempo
            image: grafana/tempo:2.2.0
            args:
              - '-config.file=/etc/tempo/tempo.yaml'
            ports:
            - containerPort: 3200
              name: http
            - containerPort: 4317
              name: otlp-grpc
            - containerPort: 4318
              name: otlp-http
            volumeMounts:
            - name: config
              mountPath: /etc/tempo
            - name: storage
              mountPath: /tmp/tempo
          volumes:
          - name: config
            configMap:
              name: tempo-config
          - name: storage
            emptyDir: {}
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: tempo
      namespace: observability
    spec:
      selector:
        app: tempo
      ports:
      - port: 3200
        targetPort: 3200
        name: http
      - port: 4317
        targetPort: 4317
        name: otlp-grpc
      - port: 4318
        targetPort: 4318
        name: otlp-http
    ```

11. Apply the Tempo configuration:

    ```bash
    kubectl apply -f tempo.yaml
    ```
### Deploying Grafana

Grafana provides the unified visualisation layer.

12. Create a file called `grafana.yaml`:

    ```yaml
    apiVersion: v1
    kind: ConfigMap
    metadata:
      name: grafana-datasources
      namespace: observability
    data:
      datasources.yaml: |
        apiVersion: 1
        datasources:
          - name: Prometheus
            type: prometheus
            access: proxy
            url: http://prometheus.observability.svc.cluster.local:9090
            isDefault: true
          
          - name: Loki
            type: loki
            access: proxy
            url: http://loki.observability.svc.cluster.local:3100
            jsonData:
              derivedFields:
                - datasourceUid: tempo
                  matcherRegex: "traceId=([a-f0-9]+)"
                  name: TraceID
                  url: "$${__value.raw}"
          
          - name: Tempo
            type: tempo
            access: proxy
            uid: tempo
            url: http://tempo.observability.svc.cluster.local:3200
            jsonData:
              tracesToLogsV2:
                datasourceUid: loki
                spanStartTimeShift: '-1h'
                spanEndTimeShift: '1h'
                filterByTraceID: true
                filterBySpanID: false
              tracesToMetrics:
                datasourceUid: prometheus
                spanStartTimeShift: '-1h'
                spanEndTimeShift: '1h'
              serviceMap:
                datasourceUid: prometheus
              nodeGraph:
                enabled: true
              lokiSearch:
                datasourceUid: loki
    ---
    apiVersion: apps/v1
    kind: Deployment
    metadata:
      name: grafana
      namespace: observability
    spec:
      replicas: 1
      selector:
        matchLabels:
          app: grafana
      template:
        metadata:
          labels:
            app: grafana
        spec:
          containers:
          - name: grafana
            image: grafana/grafana:10.1.0
            ports:
            - containerPort: 3000
            env:
            - name: GF_SECURITY_ADMIN_PASSWORD
              value: "admin"
            - name: GF_AUTH_ANONYMOUS_ENABLED
              value: "true"
            - name: GF_AUTH_ANONYMOUS_ORG_ROLE
              value: "Admin"
            volumeMounts:
            - name: datasources
              mountPath: /etc/grafana/provisioning/datasources
          volumes:
          - name: datasources
            configMap:
              name: grafana-datasources
    ---
    apiVersion: v1
    kind: Service
    metadata:
      name: grafana
      namespace: observability
    spec:
      type: LoadBalancer
      selector:
        app: grafana
      ports:
      - port: 3000
        targetPort: 3000
    ```

13. Apply the Grafana configuration:

    ```bash
    kubectl apply -f grafana.yaml
    ```

### Verifying the Stack

14. Check all pods are running:

    ```bash
    kubectl get pods -n observability
    ```

    You should see:
    - `prometheus-...` - Running
    - `loki-...` - Running
    - `promtail-...` - Running (one per node)
    - `tempo-...` - Running
    - `grafana-...` - Running

15. Access Grafana:

    ```bash
    kubectl get svc -n observability grafana
    ```

    Open http://localhost:3000 in your browser. The default credentials are admin/admin.

## Part 4: Exploring Observability in Practice

Now that the stack is deployed, let's see how the three pillars work together.

### Generating Traffic

1. Generate some traffic to the catalog-service:

   ```bash
   for i in {1..100}; do
     http :9001/
     sleep 0.1
   done
   ```

2. Generate some varied traffic patterns:

   ```bash
   # Health checks
   for i in {1..20}; do http :9001/actuator/health; done
   
   # Different endpoints if available
   http :9001/books 2>/dev/null || echo "Endpoint not available"
   ```

### Exploring Metrics in Grafana

3. Open Grafana (http://localhost:3000) and go to **Explore** (compass icon in the left sidebar).

4. Select **Prometheus** as the data source.

5. Try these PromQL queries:

   ```promql
   # Request rate (requests per second)
   rate(http_server_requests_seconds_count{application="catalog-service"}[5m])
   
   # Average response time
   rate(http_server_requests_seconds_sum{application="catalog-service"}[5m]) 
   / rate(http_server_requests_seconds_count{application="catalog-service"}[5m])
   
   # 95th percentile response time
   histogram_quantile(0.95, 
     rate(http_server_requests_seconds_bucket{application="catalog-service"}[5m])
   )
   
   # JVM memory usage
   jvm_memory_used_bytes{application="catalog-service", area="heap"}
   ```

6. Observe how metrics are automatically labelled with:
   - `application` - from our configuration
   - `method` - HTTP method (GET, POST, etc.)
   - `uri` - request path
   - `status` - HTTP status code

### Exploring Logs in Grafana

7. Switch the data source to **Loki**.

8. Try these LogQL queries:

   ```logql
   # All logs from catalog-service
   {app="catalog-service"}
   
   # Filter for errors
   {app="catalog-service"} |= "error"
   
   # Parse JSON logs and filter by level
   {app="catalog-service"} | json | level="ERROR"
   
   # Search for specific content
   {app="catalog-service"} |= "request"
   ```

9. Notice how logs include trace IDs when available. This enables correlation with traces.

### Exploring Traces in Grafana

10. Switch the data source to **Tempo**.

11. In the **Search** tab, look for traces from the catalog-service.

12. Click on a trace to see:
    - The complete request timeline
    - Individual spans showing time spent in each component
    - Tags and attributes associated with each span

### Correlating Across Pillars

The real power of observability comes from correlation. Let's trace a request across all three pillars.

13. Make a request and note the response time:

    ```bash
    time http :9001/
    ```

14. In Grafana, go to **Explore** and select **Loki**.

15. Search for recent logs:

    ```logql
    {app="catalog-service"} | json
    ```

16. Find a log entry with a `traceId` and click on the trace ID link. This takes you directly to the corresponding trace in Tempo.

17. From the trace view, you can:
    - Click "Logs for this span" to see associated logs
    - View related metrics
    - Understand the complete request journey

**This is the power of correlated observability**: starting from a metric anomaly, you can drill down to logs showing the error, then trace to see exactly where in the request path the problem occurred.

## Part 5: Creating a Dashboard

Let's create a simple dashboard that shows the RED metrics (Rate, Errors, Duration) for our service.

### Creating a New Dashboard

1. In Grafana, click the **+** icon and select **Dashboard**.

2. Click **Add visualization**.

3. Select **Prometheus** as the data source.

### Adding Panels

4. **Request Rate Panel:**
   
   - Title: "Request Rate"
   - Query:
     ```promql
     sum(rate(http_server_requests_seconds_count{application="catalog-service"}[5m]))
     ```
   - Visualization: Time series
   - Click **Apply**

5. Add another panel for **Error Rate:**
   
   - Title: "Error Rate (%)"
   - Query:
     ```promql
     sum(rate(http_server_requests_seconds_count{application="catalog-service",status=~"5.."}[5m])) 
     / sum(rate(http_server_requests_seconds_count{application="catalog-service"}[5m])) * 100
     ```
   - Visualization: Stat or Time series
   - Click **Apply**

6. Add a panel for **Response Time:**
   
   - Title: "P95 Response Time"
   - Query:
     ```promql
     histogram_quantile(0.95, 
       sum(rate(http_server_requests_seconds_bucket{application="catalog-service"}[5m])) by (le)
     )
     ```
   - Visualization: Time series
   - Unit: seconds
   - Click **Apply**

7. Add a **Logs Panel:**
   
   - Title: "Recent Logs"
   - Data source: Loki
   - Query:
     ```logql
     {app="catalog-service"} | json
     ```
   - Visualization: Logs
   - Click **Apply**

8. Save the dashboard with a meaningful name like "Catalog Service Overview".

## Part 6: Simulating and Diagnosing Issues

Let's simulate some problems and use observability to diagnose them.

### Simulating Increased Load

1. Open a new terminal and generate high load:

   ```bash
   while true; do
     for i in {1..10}; do http :9001/ &; done
     wait
     sleep 0.1
   done
   ```

2. Watch the dashboard in Grafana. You should see:
   - Request rate increase
   - Possible response time increase
   - JVM memory usage changes

3. Stop the load (Ctrl+C) and observe the system returning to normal.

### Simulating a Pod Failure

4. Delete one of the pods:

   ```bash
   kubectl delete pod -l app=catalog-service --field-selector=status.phase=Running | head -1
   ```

5. Observe in Grafana:
   - Metrics may show gaps or changes
   - Logs will show the pod termination
   - New pod logs will appear as Kubernetes creates a replacement

### Diagnosing Slow Requests

6. If you have endpoints that are slower (e.g., database operations), you can:
   - Look at the P95 response time metric
   - Filter logs for requests above a certain duration
   - Examine traces to see which span took the most time

## Cleanup

When you're finished with the lab, clean up the resources:

1. Delete the observability stack:

   ```bash
   kubectl delete namespace observability
   ```

2. Delete the catalog-service deployment:

   ```bash
   kubectl delete -f deployment.yaml
   ```

3. Verify cleanup:

   ```bash
   kubectl get pods --all-namespaces | grep -E "(catalog|observability)"
   ```

## Conclusion

In this lab, you've experienced the transformation from flying blind to having full visibility into your application's behaviour.

Key concepts you've explored:

- **Metrics** (Prometheus): Quantitative measurements over time, queryable with PromQL
- **Logs** (Loki): Event records with structured data, queryable with LogQL
- **Traces** (Tempo): Request journey across services, showing time spent in each component
- **Visualisation** (Grafana): Unified interface for exploring and correlating all telemetry
- **Correlation**: Connecting metrics, logs, and traces through common identifiers like trace IDs

The LGTM stack you've deployed represents a modern, cloud native approach to observability. The same concepts apply regardless of the specific tools: you need a way to collect metrics, aggregate logs, trace requests, and visualise everything together.

In production environments, you would additionally configure:

- **Alerting rules** in Prometheus to notify on anomalies
- **Retention policies** for managing storage costs
- **Sampling strategies** to reduce trace volume at scale
- **Access control** for multi-team environments

Observability is not just about tools—it's about building a culture where teams can quickly understand and respond to system behaviour. The dashboards you create and the queries you learn become essential tools for operating cloud native systems reliably.
