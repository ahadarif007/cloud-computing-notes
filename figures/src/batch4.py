"""Sections 7-11: observability, CI/CD, AWS, labs, project."""
from dd import D, C, MONO, SANS, KIND
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "html"


def mon_vs_obs():
    d = D("7a-monitoring-vs-observability", "Monitoring vs observability",
          "Quadrant of known versus unanticipated questions against whether telemetry tells you that something is wrong or why.",
          w=960, h=460, eyebrow="Quadrant")
    x0, y0, W, H = 200, 48, 480, 336
    d.raw(f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="{C["white"]}" stroke="{C["rules"]}" stroke-width="1"/>', "zones")
    d.raw(f'<rect x="{x0 + W / 2}" y="{y0}" width="{W / 2}" height="{H / 2}" fill="{C["tint"]}"/>', "zones")
    d.raw(f'<rect x="{x0}" y="{y0 + H / 2}" width="{W / 2}" height="{H / 2}" fill="rgba(26,39,68,0.05)"/>', "zones")
    d.raw(f'<line x1="{x0 + W / 2}" y1="{y0}" x2="{x0 + W / 2}" y2="{y0 + H}" stroke="{C["rules"]}" stroke-dasharray="4,4"/>', "zones")
    d.raw(f'<line x1="{x0}" y1="{y0 + H / 2}" x2="{x0 + W}" y2="{y0 + H / 2}" stroke="{C["rules"]}" stroke-dasharray="4,4"/>', "zones")
    d.eyebrow_txt(x0 + W - 12, y0 + 20, "observability", color=C["accent"], anchor="end", size=9)
    d.eyebrow_txt(x0 + 12, y0 + H - 12, "monitoring", color=C["muted"], size=9)
    pts = [(0.12, 0.18, "CPU > 80% alert", False), (0.08, 0.30, "error-rate threshold", False),
           (0.16, 0.42, "disk 90% full", False), (0.62, 0.66, "which deploy raised p99?", False),
           (0.56, 0.86, "why slow for customer X?", True)]
    for px, py, lab, foc in pts:
        cx, cy = x0 + px * W, y0 + H - py * H
        col = C["accent"] if foc else C["muted"]
        d.raw(f'<circle cx="{cx:g}" cy="{cy:g}" r="5" fill="{col if foc else C["white"]}" stroke="{col}" stroke-width="1.5"/>', "over")
        d.text(cx + 10, cy + 4, lab, size=10.5, color=C["ink"] if foc else C["muted"], weight=600 if foc else 400)
    d.text(x0, y0 + H + 22, "questions decided in advance", size=10, color=C["soft"], family=MONO)
    d.text(x0 + W, y0 + H + 22, "questions nobody anticipated →", size=10, color=C["soft"], family=MONO, anchor="end")
    d.text(x0 - 12, y0 + 12, "tells you WHY", size=10, color=C["soft"], family=MONO, anchor="end")
    d.text(x0 - 12, y0 + H, "tells you THAT", size=10, color=C["soft"], family=MONO, anchor="end")
    d.node(712, 64, 208, 128, "Monitoring", "known unknowns", align="left", kind="store",
           lines=["predefined metrics", "thresholds + alerts", "dashboards"])
    d.node(712, 240, 208, 128, "Observability", "unknown unknowns", align="left", kind="focal",
           lines=["rich, high-cardinality data", "explore after the fact", "metrics + logs + traces"])
    d.text(40, 444, "Observability (control theory): infer internal state from external outputs. Monitoring is part of it, not a rival.",
           size=11, color=C["muted"], italic=True)
    return d


def pillars():
    d = D("7b-three-pillars", "The three pillars of observability",
          "What metrics, logs and traces look like, the question each answers, and how a time window and trace ID link them.",
          w=960, h=440, eyebrow="Comparison")
    zs = [(40, "Metrics", "Is something wrong?"), (356, "Logs", "What happened?"), (672, "Traces", "Where is the time spent?")]
    for x, n, q in zs:
        d.zone(x, 48, 248, 304, n, kind="focal" if n == "Traces" else "plain", label_color=C["accent"] if n == "Traces" else None)
        d.text(x + 16, 80, q, size=13, color=C["ink"], weight=600)
    # metrics sparkline
    x = 40
    d.raw(f'<rect x="{x + 16}" y="96" width="216" height="128" rx="4" fill="{C["white"]}" stroke="{C["rules"]}"/>', "nodes")
    vals = [30, 32, 29, 35, 31, 33, 30, 34, 52, 88, 96, 70, 40, 34, 32]
    pts = " ".join(f"{x + 24 + i * 14.5:.1f},{216 - v:.1f}" for i, v in enumerate(vals))
    d.raw(f'<line x1="{x + 16}" y1="150" x2="{x + 232}" y2="150" stroke="{C["accent"]}" stroke-dasharray="4,3" stroke-width="1"/>'
          f'<polyline points="{pts}" fill="none" stroke="{C["ink"]}" stroke-width="1.6"/>', "nodes")
    d.text(x + 24, 112, "p95 latency (ms)", size=9, color=C["soft"], family=MONO, layer="nodes")
    d.text(x + 226, 146, "alert", size=9, color=C["accent"], family=MONO, anchor="end", layer="nodes")
    # logs
    x = 356
    d.raw(f'<rect x="{x + 16}" y="96" width="216" height="128" rx="4" fill="{C["white"]}" stroke="{C["rules"]}"/>', "nodes")
    for i, (t, col) in enumerate([("14:02:07 INFO  order 91 created", C["muted"]), ("14:02:09 WARN  payment retry 1/3", C["muted"]),
                                  ("14:02:12 ERROR payment timeout", C["ink"]), ("  traceId=4bf92f35", C["accent"]),
                                  ("14:02:13 INFO  order 92 created", C["muted"])]):
        d.text(x + 24, 120 + i * 21, t, size=9, color=col, family=MONO, layer="nodes", weight=600 if i == 2 else 400)
    # traces
    x = 672
    d.raw(f'<rect x="{x + 16}" y="96" width="216" height="128" rx="4" fill="{C["white"]}" stroke="{C["rules"]}"/>', "nodes")
    spans = [("gateway", 0, 1.0, False), ("order-svc", 0.06, 0.92, False), ("payment-svc", 0.12, 0.88, True), ("db query", 0.16, 0.06, False)]
    for i, (n, s, ln, foc) in enumerate(spans):
        y = 112 + i * 26
        d.text(x + 24, y + 12, n, size=9, color=C["ink"] if foc else C["muted"], family=MONO, layer="nodes", weight=600 if foc else 400)
        bx = x + 108 + s * 112
        d.raw(f'<rect x="{bx:.1f}" y="{y + 2}" width="{max(6, ln * 112):.1f}" height="12" rx="2" fill="{C["accent"] if foc else C["rules"]}"/>', "nodes")
    d.text(x + 24, 216, "one request = one trace", size=9, color=C["soft"], family=MONO, layer="nodes")
    facts = [["numbers over time", "counter · gauge · histogram", "cheap · aggregatable · alertable"],
             ["discrete timestamped events", "structured JSON + levels", "rich context · costly at scale"],
             ["request path across services", "spans: id · parent · timing", "needs context propagation"]]
    for (x, *_), fl in zip(zs, facts):
        for i, f in enumerate(fl):
            d.text(x + 16, 260 + i * 22, f, size=11, color=C["ink"] if i == 0 else C["muted"], weight=600 if i == 0 else 400)
    d.arrow([(288, 160), (356, 160)], kind="accent")
    d.label_h(288, 356, 160, "WHEN")
    d.arrow([(604, 160), (672, 160)], kind="accent")
    d.label_h(604, 672, 160, "TRACE ID")
    d.text(40, 392, "Debug flow: a metric fires → filter logs to that time window → copy the traceId → open the trace → find the slow span.",
           size=11, color=C["ink"])
    d.text(40, 412, "RED method for every service: Rate, Errors, Duration.", size=11, color=C["muted"])
    return d


def correlate():
    d = D("7c-correlation-workflow", "Debugging with correlated telemetry",
          "Six steps from a metric alert through logs and a trace ID to the root-cause span.",
          w=960, h=240, eyebrow="Steps")
    steps = [("METRIC", "Alert fires", ["error rate > 5%"]), ("METRIC", "Dashboard", ["which endpoint?", "/checkout"]),
             ("LOG", "Search logs", ["that service,", "that minute"]), ("LOG", "Grab trace ID", ["from the ERROR", "log line"]),
             ("TRACE", "Open trace", ["span waterfall"]), ("TRACE", "Root cause", ["payment-svc", "4.8 s timeout"])]
    for i, (tag, n, ls) in enumerate(steps):
        x = 40 + i * 148
        d.node(x, 56, 124, 104, n, tag=tag, num=f"0{i + 1}", lines=ls, kind="focal" if i == 5 else "backend",
               name_size=12, line_size=10)
        if i < 5:
            d.arrow([(x + 124, 108), (x + 148, 108)], kind="accent" if i == 4 else "muted")
    d.text(40, 200, "Works only if every log line carries the traceId and services propagate the W3C traceparent header.",
           size=11, color=C["muted"], italic=True)
    return d


def lgtm():
    d = D("7d-lgtm-pipeline", "Telemetry pipeline in the observability lab",
          "A Spring Boot app exposes metrics scraped by Prometheus, writes JSON logs shipped to Loki, and pushes traces to Tempo; Grafana queries all three.",
          w=960, h=420, eyebrow="Data flow")
    app = d.node(40, 140, 184, 120, "Spring Boot app", tag="SOURCE", align="left",
                 lines=["Actuator + Micrometer", "JSON logs to stdout", "OpenTelemetry agent"])
    pm = d.node(336, 48, 200, 64, "Prometheus", "metrics · PromQL", kind="store")
    lk = d.node(336, 168, 200, 64, "Loki", "logs · LogQL", kind="store")
    tp = d.node(336, 288, 200, 64, "Tempo", "traces · TraceQL", kind="store")
    gf = d.node(696, 140, 224, 120, "Grafana", "single pane of glass", tag="VIEW", kind="focal", align="left",
                lines=["dashboards (RED)", "Explore · alerts", "log ↔ trace links"])
    d.arrow([(app.r, 170), (264, 170), (264, 80), (pm.x, 80)])
    d.label_h(264, pm.x, 80, "SCRAPE")
    d.arrow([(app.r, 200), (lk.x, 200)])
    d.label(296, 186, "PROMTAIL")
    d.arrow([(app.r, 230), (264, 230), (264, 320), (tp.x, 320)])
    d.label_h(264, tp.x, 320, "OTLP PUSH")
    d.arrow([(pm.r, 80), (616, 80), (616, 176), (gf.x, 176)], kind="accent")
    d.arrow([(lk.r, 200), (gf.x, 200)], kind="accent")
    d.arrow([(tp.r, 320), (616, 320), (616, 224), (gf.x, 224)], kind="accent")
    d.label(576, 186, "QUERY")
    d.text(40, 392, "Metrics are PULLED (Prometheus scrapes /actuator/prometheus); logs and traces are PUSHED. Pipeline: instrument → collect → store → query → alert.",
           size=10.5, color=C["muted"], italic=True)
    return d


def cicd():
    d = D("8a-cicd-gitops-pipeline", "CI/CD with GitOps: from git push to running Pods",
          "GitHub Actions builds, tests, scans and pushes an image tagged with the commit SHA, updates the manifest in Git, and Argo CD syncs the cluster.",
          w=960, h=440, eyebrow="Process")
    d.zone(176, 56, 432, 160, "CI · GitHub Actions")
    d.zone(176, 288, 744, 112, "CD · GitOps (inside the cluster)", kind="focal", label_color=C["accent"])
    dev = d.node(40, 104, 104, 64, "git push", "app repo", kind="input")
    c1 = d.node(196, 88, 168, 96, "Commit stage", tag="STAGE 1", lines=["build + unit tests", "Grype vuln scan"])
    c2 = d.node(420, 88, 168, 96, "Package stage", tag="STAGE 2", lines=["docker build", "tag :<git-sha>"])
    rg = d.node(680, 88, 240, 96, "Container registry", "ghcr.io/org/app:<sha>", kind="store", lines=["immutable, versioned"], sub_size=9)
    gm = d.node(196, 308, 152, 72, "Git manifests", "image: app:<sha>", kind="store", sub_size=9)
    ag = d.node(432, 308, 156, 72, "Argo CD", "watches Git", kind="focal")
    k8 = d.node(680, 308, 220, 72, "Kubernetes", "runs the new Pods")
    d.arrow([(dev.r, 136), (c1.x, 136)])
    d.arrow([(c1.r, 136), (c2.x, 136)])
    d.label_h(c1.r, c2.x, 136, "PASS")
    d.arrow([(c2.r, 136), (rg.x, 136)])
    d.label_h(c2.r, rg.x, 136, "PUSH")
    d.arrow([(504, c2.b), (504, 252), (272, 252), (272, gm.y)])
    d.label_h(272, 504, 252, "BUMP IMAGE TAG")
    d.arrow([(ag.x, 344), (gm.r, 344)], kind="accent")
    d.label_h(gm.r, ag.x, 344, "PULL / WATCH")
    d.arrow([(ag.r, 344), (k8.x, 344)], kind="accent")
    d.label_h(ag.r, k8.x, 344, "SYNC")
    d.arrow([(800, rg.b), (800, k8.y)])
    d.label_v(800, rg.b, k8.y, "PULL IMAGE")
    d.text(40, 428, "CI builds once · the registry stores the immutable image · Git records what should run · Argo CD makes the cluster match.",
           size=11, color=C["muted"], italic=True)
    return d


def delivery():
    d = D("8b-delivery-vs-deployment", "Continuous delivery vs continuous deployment",
          "Two identical pipelines that differ only at the production gate: a manual approval for delivery, automated checks for deployment.",
          w=960, h=320, eyebrow="Process")
    rows = [(64, "Continuous", "DELIVERY", "Approve?", "manual button", "security"),
            (184, "Continuous", "DEPLOYMENT", "Auto checks", "no human", "backend")]
    for y, a, b, gname, gsub, gkind in rows:
        d.text(40, y + 26, a, size=12, color=C["ink"], weight=600)
        d.text(40, y + 44, b, size=10, color=C["accent"], family=MONO, track=0.12, weight=500)
        names = [("Commit", None, "backend"), ("Build + test", None, "backend"), ("Integration", None, "backend"),
                 ("Staging", None, "backend"), (gname, gsub, gkind), ("Production", None, "focal" if gkind == "backend" else "store")]
        for i, (n, s, k) in enumerate(names):
            x = 200 + i * 120
            d.node(x, y, 100, 64, n, s, kind=k, name_size=11.5, sub_size=8.5)
            if i < 5:
                d.arrow([(x + 100, y + 32), (x + 120, y + 32)])
    d.text(40, 284, "Delivery: every change is deployable. Deployment: every change that passes is deployed. Both need CI first.",
           size=11, color=C["muted"], italic=True)
    return d


def push_pull():
    d = D("8c-push-vs-pull", "Push-based CD vs pull-based GitOps",
          "In push CD the pipeline holds cluster credentials and applies changes from outside; in GitOps an agent inside the cluster pulls from Git and reconciles drift.",
          w=960, h=420, eyebrow="Architecture delta")
    d.zone(40, 40, 420, 296, "Push · traditional CD")
    d.zone(500, 40, 420, 296, "Pull · GitOps", kind="focal", label_color=C["accent"])
    d.zone(280, 104, 164, 160, "cluster", kind="security")
    ci = d.node(64, 152, 136, 64, "CI pipeline", "holds kubeconfig", kind="security", sub_size=9)
    cl = d.node(300, 152, 128, 64, "Workloads", "Pods")
    d.arrow([(ci.r, 184), (cl.x, 184)])
    d.label_h(ci.r, cl.x, 184, "KUBECTL APPLY")
    d.zone(700, 72, 204, 248, "cluster", kind="security")
    ci2 = d.node(524, 72, 136, 64, "CI pipeline", "no cluster creds", sub_size=9)
    gt = d.node(524, 232, 136, 64, "Git manifests", "desired state", kind="store", sub_size=9)
    ag = d.node(732, 96, 148, 64, "Argo CD", "agent in cluster", kind="focal", sub_size=9)
    wl = d.node(732, 232, 148, 64, "Workloads", "Pods")
    d.arrow([(592, ci2.b), (592, gt.y)])
    d.label_v(592, ci2.b, gt.y, "COMMIT TAG")
    d.arrow([(ag.x, 128), (680, 128), (680, 264), (gt.r, 264)], kind="accent")
    d.label(706, 114, "PULL")
    d.arrow([(806, ag.b), (806, wl.y)], kind="accent")
    d.label_v(806, ag.b, wl.y, "APPLY + HEAL")
    d.text(60, 296, "credentials outside the cluster ·", size=10.5, color=C["muted"])
    d.text(60, 314, "inbound access · drift unnoticed", size=10.5, color=C["muted"])
    d.text(40, 368, "GitOps principles: declarative · versioned and immutable (Git) · pulled automatically · continuously reconciled.",
           size=11, color=C["ink"])
    d.text(40, 388, "Rollback = git revert. Argo CD options: auto-sync, prune, self-heal.  “If it’s not in Git, it doesn’t exist.”",
           size=11, color=C["muted"], italic=True)
    return d


def coupling():
    d = D("9a-tight-vs-loose-coupling", "Tightly coupled vs loosely coupled on AWS",
          "A synchronous three-tier chain compared with load-balanced tiers that hand work to an SQS queue and fan out events through SNS.",
          w=960, h=460, eyebrow="Architecture delta")
    d.zone(40, 48, 880, 120, "Tightly coupled")
    w1 = d.node(72, 80, 136, 56, "Web server", kind="backend")
    a1 = d.node(304, 80, 136, 56, "App server", kind="backend")
    b1 = d.node(536, 80, 136, 56, "Database", kind="store")
    d.arrow([(w1.r, 108), (a1.x, 108)])
    d.label_h(w1.r, a1.x, 108, "SYNC CALL")
    d.arrow([(a1.r, 108), (b1.x, 108)])
    d.label_h(a1.r, b1.x, 108, "HARD-CODED")
    d.text(704, 100, "one slow tier blocks the rest", size=10.5, color=C["muted"])
    d.text(704, 118, "scale and fail together", size=10.5, color=C["muted"])
    d.zone(40, 216, 880, 200, "Loosely coupled", kind="focal", label_color=C["accent"])
    w2 = d.node(64, 280, 128, 64, "Web tier", "Auto Scaling", sub_size=9)
    lb = d.node(232, 280, 104, 64, "ALB", "health checks", sub_size=9)
    a2 = d.node(376, 280, 136, 64, "App tier", "Auto Scaling", sub_size=9)
    q = d.node(584, 240, 136, 56, "SQS queue", "buffer + retry", kind="focal", sub_size=9)
    wk = d.node(784, 240, 120, 56, "Workers", "scale on depth", sub_size=9)
    t = d.node(584, 336, 136, 56, "SNS topic", "fan-out", kind="store", sub_size=9)
    sb = d.node(784, 336, 120, 56, "Subscribers", "email · Lambda", kind="external", sub_size=9)
    d.arrow([(w2.r, 312), (lb.x, 312)])
    d.arrow([(lb.r, 312), (a2.x, 312)])
    d.arrow([(a2.r, 300), (548, 300), (548, 268), (q.x, 268)], kind="accent")
    d.arrow([(a2.r, 324), (548, 324), (548, 364), (t.x, 364)])
    d.arrow([(q.r, 268), (wk.x, 268)], kind="accent")
    d.label_h(q.r, wk.x, 268, "POLL")
    d.arrow([(t.r, 364), (sb.x, 364)])
    d.label_h(t.r, sb.x, 364, "PUSH")
    d.text(40, 444, "Loose coupling can be synchronous (load balancer, APIs) or asynchronous (SQS, SNS, Amazon MQ). Queues absorb spikes and failures.",
           size=11, color=C["muted"], italic=True)
    return d


def sqs_seq():
    d = D("9b-sqs-visibility-timeout", "SQS message lifecycle and the visibility timeout",
          "Sequence showing a message sent, received by consumer A and hidden from consumer B, then deleted; a crash would make it visible again.",
          w=960, h=500, eyebrow="Sequence")
    lx = {"p": 120, "q": 360, "a": 600, "b": 840}
    for k, n, s, kind in [("p", "Producer", "app tier", "backend"), ("q", "SQS queue", "standard", "focal"),
                          ("a", "Consumer A", "worker", "backend"), ("b", "Consumer B", "worker", "backend")]:
        d.raw(f'<line x1="{lx[k]}" y1="96" x2="{lx[k]}" y2="380" stroke="{C["rules"]}" stroke-width="1" stroke-dasharray="4,4"/>', "zones")
        d.node(lx[k] - 80, 40, 160, 56, n, s, kind=kind)
    d.raw(f'<rect x="{lx["q"] - 7}" y="224" width="14" height="128" rx="2" fill="{C["tint"]}" stroke="{C["accent"]}" stroke-width="1"/>', "nodes")
    d.text(lx["q"] - 16, 284, "hidden", size=10, color=C["accent"], anchor="end", family=MONO, weight=600)
    d.text(lx["q"] - 16, 298, "30 s timeout", size=9, color=C["accent"], anchor="end", family=MONO)
    msgs = [(144, "p", "q", "1 SEND", False, None), (188, "a", "q", "2 RECEIVE", False, None),
            (224, "q", "a", "MESSAGE", True, None), (268, "b", "q", "3 RECEIVE", False, 720),
            (304, "q", "b", "EMPTY", True, 720), (344, "a", "q", "4 DELETE", False, None)]
    for y, a, b, lab, ret, lp in msgs:
        x1, x2 = lx[a], lx[b]
        off = 8 if b == "q" else 2
        dirn = 1 if x2 > x1 else -1
        d.arrow([(x1, y), (x2 - dirn * off, y)], kind="accent" if lab.endswith("DELETE") else "muted", dashed=ret)
        d.label(lp or (x1 + x2) / 2, y - 14, lab)
    d.node(40, 396, 880, 64, None, kind="security", align="left", line_size=11, line_color=C["ink"],
           lines=["If A crashes before DELETE, the message becomes visible again after the timeout and B gets it (at-least-once delivery).",
                  "After maxReceiveCount failed attempts it moves to a dead-letter queue. Long polling (WaitTime > 0) cuts empty receives."])
    d.text(40, 488, "Standard: at-least-once, best-effort order · FIFO: exactly-once, ordered · message ≤ 256 KB · retention up to 14 days.",
           size=10.5, color=C["muted"], italic=True)
    return d


def serverless():
    d = D("9c-serverless-event-flow", "Event-driven serverless flow from the AWS lab",
          "Uploading a file to S3 triggers a Lambda that loads DynamoDB; a DynamoDB stream triggers a second Lambda that publishes to SNS, which emails subscribers.",
          w=960, h=360, eyebrow="Data flow")
    s3 = d.node(40, 72, 200, 72, "S3 bucket", "inventory.csv uploaded", kind="store", sub_size=9)
    l1 = d.node(360, 72, 200, 72, "Lambda · load", "parse CSV, write rows", tag="FUNCTION", sub_size=9)
    db = d.node(680, 72, 240, 72, "DynamoDB table", "inventory items", kind="store")
    l2 = d.node(680, 232, 240, 72, "Lambda · check stock", "quantity = 0 ?", tag="FUNCTION")
    sn = d.node(360, 232, 200, 72, "SNS topic", "NoStock", kind="focal")
    em = d.node(40, 232, 200, 72, "Email", "subscribed ops team", kind="external", sub_size=9)
    d.arrow([(s3.r, 108), (l1.x, 108)], kind="accent")
    d.label_h(s3.r, l1.x, 108, "OBJECT CREATED")
    d.arrow([(l1.r, 108), (db.x, 108)], kind="accent")
    d.label_h(l1.r, db.x, 108, "PUT ITEMS")
    d.arrow([(800, db.b), (800, l2.y)], kind="accent")
    d.label_v(800, db.b, l2.y, "STREAM EVENT")
    d.arrow([(l2.x, 268), (sn.r, 268)], kind="accent")
    d.label_h(sn.r, l2.x, 268, "PUBLISH")
    d.arrow([(sn.x, 268), (em.r, 268)], kind="accent")
    d.label_h(em.r, sn.x, 268, "EMAIL")
    d.text(40, 340, "No servers, nothing running between events, pay per invocation. Each function gets only the permissions in its IAM role.",
           size=11, color=C["muted"], italic=True)
    return d


def decision():
    d = D("9d-lambda-or-containers", "Lambda or containers?",
          "Three yes/no questions about duration, resources and load pattern that route a workload to containers or to Lambda.",
          w=960, h=360, eyebrow="Flowchart")
    q1 = d.node(40, 72, 200, 72, "Runs > 15 min?", "Lambda hard limit", tag="Q1", sub_size=9)
    q2 = d.node(300, 72, 200, 72, "> 10 GB RAM or GPU?", "Lambda resource limit", tag="Q2", sub_size=9)
    q3 = d.node(560, 72, 200, 72, "Steady 24/7 load?", "always busy", tag="Q3", sub_size=9)
    lm = d.node(820, 72, 100, 72, "Lambda", "pay per ms", kind="focal", sub_size=9)
    ct = d.node(40, 240, 720, 64, "Containers: ECS · EKS · Fargate · App Runner", "long-running, big, legacy, or steady (fixed cost is cheaper)",
                kind="store", sub_size=9.5)
    for a, b in [(q1, q2), (q2, q3), (q3, lm)]:
        d.arrow([(a.r, 108), (b.x, 108)], kind="accent")
        d.label_h(a.r, b.x, 108, "NO")
    for q in (q1, q2, q3):
        d.arrow([(q.cx, q.b), (q.cx, ct.y)])
        d.label_v(q.cx, q.b, ct.y, "YES")
    d.text(870, 168, "spiky, event-", size=10, color=C["muted"], anchor="middle")
    d.text(870, 184, "driven, short", size=10, color=C["muted"], anchor="middle")
    d.text(40, 340, "Lambda: max 15 min, up to 10 GB memory, sync / async / event-source (SQS, streams) invocation, scales to zero.",
           size=11, color=C["muted"], italic=True)
    return d


def monolith():
    d = D("9e-monolith-to-microservices", "Breaking a monolith into microservices",
          "A single Node.js application and database compared with users, threads and posts services behind an Application Load Balancer on ECS.",
          w=960, h=440, eyebrow="Architecture delta")
    d.zone(40, 48, 400, 344, "Before · monolith")
    d.zone(480, 48, 440, 344, "After · microservices on ECS", kind="focal", label_color=C["accent"])
    u1 = d.node(176, 72, 128, 48, "Users", kind="external")
    mo = d.node(72, 160, 336, 112, "Node.js message board", "one codebase · one deploy", tag="MONOLITH", align="center",
                lines=["users + threads + posts together", "scale or fail as one unit"])
    db = d.node(160, 312, 160, 56, "One database", kind="store")
    d.arrow([(240, u1.b), (240, mo.y)])
    d.arrow([(240, mo.b), (240, db.y)])
    u2 = d.node(636, 72, 128, 48, "Users", kind="external")
    lb = d.node(620, 152, 160, 56, "ALB", "path-based routing", kind="focal", sub_size=9)
    sv = [d.node(500 + i * 136, 272, 128, 72, n, p, tag="ECS SVC", sub_size=9) for i, (n, p) in
          enumerate([("users", "/api/users"), ("threads", "/api/threads"), ("posts", "/api/posts")])]
    d.arrow([(700, u2.b), (700, lb.y)])
    d.arrow([(660, lb.b), (660, 240), (sv[0].cx, 240), (sv[0].cx, sv[0].y)])
    d.arrow([(700, lb.b), (sv[1].cx, sv[1].y)] if sv[1].cx == 700 else [(700, lb.b), (700, 240), (sv[1].cx, 240), (sv[1].cx, sv[1].y)])
    d.arrow([(740, lb.b), (740, 240), (sv[2].cx, 240), (sv[2].cx, sv[2].y)])
    d.text(700, 372, "each service: own code, data, scaling and deploys", size=10.5, color=C["muted"], anchor="middle")
    d.text(40, 424, "Microservice traits: autonomous + specialised. Trade-off: more moving parts (network calls, retries, monitoring).",
           size=11, color=C["muted"], italic=True)
    return d


def labs():
    d = D("10-labs-path", "The lab sequence and what each proves",
          "Eight labs in order, from a Spring Boot service to configuration, Docker, Kubernetes, observability, CI/CD with GitOps and AWS.",
          w=960, h=360, eyebrow="Steps")
    L = [("Intro", "Spring Boot service", ["embedded server · Actuator"]),
         ("Config", "profiles · Config Server", ["precedence · refresh"]),
         ("Docker intro", "images · layers · cache", ["shared kernel · networks"]),
         ("Docker + Spring", "multi-stage · non-root", ["buildpacks · Compose"]),
         ("Kubernetes", "Deployment · Service", ["self-healing · probes"]),
         ("Observability", "LGTM on K8s", ["PromQL · LogQL · traces"]),
         ("CI/CD + GitOps", "Actions → GHCR → Argo", ["Grype gate · self-heal"]),
         ("AWS labs", "SQS · Lambda · ECS", ["decouple · serverless"])]
    pos = [(40, 56), (268, 56), (496, 56), (724, 56), (724, 216), (496, 216), (268, 216), (40, 216)]
    for i, ((n, s, ls), (x, y)) in enumerate(zip(L, pos)):
        d.node(x, y, 196, 96, n, s, lines=ls, num=f"{i + 1:02d}", kind="focal" if n in ("Kubernetes",) else "backend",
               sub_size=9.5, line_size=10)
    for i in range(3):
        x, y = pos[i]
        d.arrow([(x + 196, y + 48), (pos[i + 1][0], y + 48)])
    d.arrow([(822, 152), (822, 216)])
    for i in range(4, 7):
        x, y = pos[i]
        d.arrow([(x, y + 48), (pos[i + 1][0] + 196, y + 48)])
    d.text(40, 344, "Each lab adds one layer to the same catalog-service: code → config → image → cluster → telemetry → automated delivery.",
           size=11, color=C["muted"], italic=True)
    return d


def project():
    d = D("11-aws-container-spectrum", "AWS container services: control vs abstraction",
          "Six AWS services ordered from most control and operational work to most abstraction.",
          w=960, h=300, eyebrow="Spectrum")
    S = [("EKS", "managed Kubernetes"), ("ECS on EC2", "you manage instances"), ("ECS on Fargate", "serverless tasks"),
         ("Elastic Beanstalk", "PaaS: upload app"), ("App Runner", "image → HTTPS URL"), ("Lambda (image)", "functions ≤ 15 min")]
    for i, (n, s) in enumerate(S):
        x = 40 + i * 148
        d.node(x, 64, 136, 72, n, s, kind="focal" if i == 2 else "backend", name_size=12, sub_size=8.5)
        d.raw(f'<line x1="{x + 68}" y1="136" x2="{x + 68}" y2="184" stroke="{C["rules"]}" stroke-width="1"/>'
              f'<circle cx="{x + 68}" cy="188" r="4" fill="{C["paper"]}" stroke="{C["muted"]}" stroke-width="1.2"/>', "arrows")
    d.arrow([(40, 188), (920, 188)], kind="accent", both=True)
    d.text(40, 220, "← more control · more ops work", size=10.5, color=C["ink"], family=MONO)
    d.text(920, 220, "more abstraction · less ops →", size=10.5, color=C["ink"], family=MONO, anchor="end")
    d.text(40, 264, "Project: deploy catalog-service to two of these, then compare abstraction, scaling, HA, observability, cost, developer experience.",
           size=11, color=C["muted"], italic=True)
    return d


if __name__ == "__main__":
    for fn in [mon_vs_obs, pillars, correlate, lgtm, cicd, delivery, push_pull, coupling, sqs_seq, serverless,
               decision, monolith, labs, project]:
        print(fn().save(OUT))
