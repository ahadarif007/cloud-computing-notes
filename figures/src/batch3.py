"""Sections 4-6: containers, Docker, Kubernetes."""
from dd import D, C, MONO, SANS, KIND
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "html"


def ns_cgroups():
    d = D("4b-namespaces-cgroups", "A container is just a process with namespaces and cgroups",
          "Two containers each see their own PID 1, network and hostname through namespaces, are limited by cgroups, and appear to the host as ordinary processes on one kernel.",
          w=960, h=440, eyebrow="Nested")
    for i, (x, name, pid, ip, host, lim) in enumerate([(40, "web", "PID 1 = nginx", "eth0 172.18.0.2", "hostname: web", "≤ 0.5 CPU · ≤ 256 MiB"),
                                                        (360, "db", "PID 1 = postgres", "eth0 172.18.0.3", "hostname: db", "≤ 1 CPU · ≤ 1 GiB")]):
        d.zone(x, 48, 296, 240, f"container: {name}")
        d.node(x + 16, 72, 264, 128, "Namespaces", "what it can SEE", tag="ISOLATION", align="left",
               lines=[pid, ip, host, "own root filesystem /"])
        d.node(x + 16, 212, 264, 60, "cgroups", lim, tag="LIMITS", kind="store", align="left")
    d.node(696, 72, 224, 200, "Host view", "ps aux on the host", tag="REALITY", kind="external", align="left",
           lines=["PID 4211  nginx", "PID 4388  postgres", "just two Linux processes", "sharing one kernel"])
    d.node(40, 320, 880, 56, "One shared Linux kernel", "namespaces = what a process can SEE  ·  cgroups = what it can USE",
           kind="focal")
    d.text(40, 412, "Namespaces: PID · NET · MNT · UTS (hostname) · IPC · USER.  cgroups: CPU · memory (OOM kill) · block I/O · PIDs.",
           size=11, color=C["muted"], italic=True)
    return d


def docker_arch():
    d = D("4c-docker-architecture", "What happens on docker run",
          "The Docker CLI calls dockerd over REST, dockerd delegates to containerd, which uses runc to create the container process; images come from a registry.",
          w=960, h=400, eyebrow="Architecture")
    cli = d.node(40, 96, 128, 80, "docker CLI", "build · run · push", kind="input")
    dd = d.node(232, 96, 168, 80, "dockerd", "images · networks · volumes", tag="DAEMON", kind="focal", sub_size=9)
    cd = d.node(464, 96, 160, 80, "containerd", "pull · start · stop", tag="LIFECYCLE")
    rc = d.node(688, 96, 104, 80, "runc", "OCI runtime", tag="LOW-LEVEL")
    pr = d.node(832, 96, 88, 80, "process", "your app")
    reg = d.node(232, 264, 168, 64, "Registry", "Docker Hub · GHCR · ECR", kind="store", sub_size=9)
    d.arrow([(cli.r, 136), (dd.x, 136)], kind="accent")
    d.label_h(cli.r, dd.x, 136, "REST API")
    d.arrow([(dd.r, 136), (cd.x, 136)], kind="accent")
    d.label_h(dd.r, cd.x, 136, "gRPC")
    d.arrow([(cd.r, 136), (rc.x, 136)], kind="accent")
    d.label_h(cd.r, rc.x, 136, "OCI SPEC")
    d.arrow([(rc.r, 136), (pr.x, 136)], kind="accent")
    d.arrow([(292, reg.y), (292, dd.b)])
    d.label_v(292, dd.b, reg.y, "PULL", side="left")
    d.arrow([(340, dd.b), (340, reg.y)], dashed=True)
    d.label_v(340, dd.b, reg.y, "PUSH")
    d.node(464, 216, 456, 112, "runc does the isolation", tag="KEY IDEA", kind="plain", align="left",
           lines=["creates namespaces + cgroups, starts the process, then exits", "containerd keeps supervising the container",
                  "OCI standards make images and runtimes interchangeable"])
    d.legend([("focal", "Docker Engine"), ("store", "Image store"), ("accent", "docker run path"),
              ("muted-dashed", "docker push")], y=356)
    return d


def layers():
    d = D("4d-image-layers", "Image layers and the build cache",
          "Each Dockerfile instruction makes a read-only layer; changing source code invalidates the cache from COPY . . upwards, while earlier layers are reused.",
          w=960, h=500, eyebrow="Layer stack")
    rows = [("Writable container layer", "created by docker run", "w"),
            ('CMD ["node", "app.js"]', "metadata only", "rebuilt"),
            ("COPY . .", "your source code: changes often", "changed"),
            ("RUN npm install", "slow: downloads dependencies", "cached"),
            ("COPY package*.json ./", "changes rarely", "cached"),
            ("WORKDIR /app", "", "cached"),
            ("FROM node:18-alpine", "base image, shared by many images", "cached")]
    d.eyebrow_txt(232, 52, "dockerfile → layers (top = last)")
    d.eyebrow_txt(672, 52, "after you edit app.js")
    for i, (n, s, st) in enumerate(rows):
        y = 64 + i * 52 + (12 if i > 0 else 0)
        kind = "optional" if st == "w" else ("focal" if st == "changed" else "backend")
        d.node(232, y, 392, 44, n, s or None, kind=kind, name_size=12, sub_size=9)
        if st == "w":
            continue
        tag = {"cached": ("CACHED · reused", "store"), "changed": ("REBUILT · changed", "focal"),
               "rebuilt": ("REBUILT · above a change", "plain")}[st]
        d.node(672, y + 6, 248, 32, tag[0], kind=tag[1], name_size=11)
    ycut = 64 + 3 * 52 + 12 - 4
    d.raw(f'<line x1="216" y1="{ycut}" x2="920" y2="{ycut}" stroke="{C["accent"]}" stroke-width="1.6" stroke-dasharray="6,4"/>', "over")
    d.text(188, ycut + 4, "CACHE BREAK", size=8, color=C["accent"], anchor="end", family=MONO, track=0.12, weight=500)
    d.raw(f'<line x1="200" y1="128" x2="200" y2="424" stroke="{C["rules"]}" stroke-width="1.5"/>', "arrows")
    d.text(188, 270, "READ-ONLY", size=8, color=C["soft"], anchor="end", family=MONO, track=0.12, weight=500)
    d.text(188, 284, "image layers", size=9, color=C["soft"], anchor="end", family=MONO)
    d.text(188, 90, "PER", size=8, color=C["soft"], anchor="end", family=MONO, track=0.12, weight=500)
    d.text(188, 104, "container", size=9, color=C["soft"], anchor="end", family=MONO)
    d.text(40, 456, "Cache rule: once a layer changes, every layer above it rebuilds. Put rarely-changing steps first so npm install stays cached.",
           size=11, color=C["ink"])
    d.text(40, 476, "The writable layer disappears with docker rm, so persistent data needs a volume.", size=11, color=C["muted"])
    return d


def storage():
    d = D("5b-docker-storage", "Where container data lives: volumes, bind mounts, tmpfs",
          "A container mounts a named volume in Docker's storage area, a bind mount from any host path, and tmpfs in memory, each with different persistence.",
          w=960, h=440, eyebrow="Architecture")
    ct = d.node(120, 48, 720, 72, "Container", "writable layer is lost on docker rm, so mount storage for anything that must survive",
                tag="RUNTIME", sub_size=9.5)
    d.zone(40, 192, 880, 192, "Docker host")
    d.zone(56, 216, 584, 152, "host filesystem", fill="none")
    d.zone(664, 216, 240, 152, "memory", fill="none")
    v = d.node(72, 240, 264, 112, "Named volume", "/var/lib/docker/volumes", tag="-v pgdata:/data", kind="focal",
               lines=["managed by Docker · survives rm", "use: databases, shared data"], sub_size=9)
    b = d.node(360, 240, 264, 112, "Bind mount", "any path you choose", tag="-v ./src:/app", align="center",
               lines=["host owns it · survives rm", "use: dev live reload, config"])
    t = d.node(680, 240, 224, 112, "tmpfs", "RAM only", tag="--tmpfs /run", kind="store",
               lines=["never written to disk", "use: secrets, scratch files"])
    for x, lab in [(v.cx, "MOUNT"), (b.cx, "MOUNT"), (t.cx, "MOUNT")]:
        d.arrow([(x, ct.b), (x, 240)])
    d.label_v(v.cx, ct.b, 216, "PERSISTENT")
    d.label_v(b.cx, ct.b, 216, "HOST FILES")
    d.label_v(t.cx, ct.b, 216, "GONE ON STOP")
    d.text(40, 416, "Anonymous volumes get a random name and are removed with docker rm -v. Compose: named volumes in volumes: are shared by services.",
           size=11, color=C["muted"], italic=True)
    return d


def compose_health():
    d = D("5c-compose-healthcheck", "depends_on starts containers, healthchecks wait for readiness",
          "Two timelines: with depends_on alone the API starts before Postgres is ready and fails; with a healthcheck and service_healthy it waits.",
          w=960, h=420, eyebrow="Timeline")
    x0, sx = 232, 64  # t=0 at x0, 64px per second
    X = lambda t: x0 + t * sx

    def bar(t1, t2, y, text, kind):
        fill, stroke, dash, _ = KIND[kind]
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        d.raw(f'<rect x="{X(t1):g}" y="{y}" width="{X(t2) - X(t1):g}" height="28" rx="4" fill="{C["paper"]}"/>'
              f'<rect x="{X(t1):g}" y="{y}" width="{X(t2) - X(t1):g}" height="28" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1"{dd}/>'
              f'<text x="{(X(t1) + X(t2)) / 2:g}" y="{y + 18}" fill="{C["ink"]}" font-size="10.5" font-family="{SANS}" text-anchor="middle">{text}</text>', "nodes")

    lanes = [(56, "depends_on: [db]", "order only", False), (208, "depends_on: db:", "condition: service_healthy", True)]
    for y0, a, b, good in lanes:
        d.zone(40, y0, 880, 128, None, kind="focal" if good else "plain")
        d.text(56, y0 + 28, a, size=11, color=C["ink"], weight=600, family=MONO)
        d.text(56, y0 + 46, b, size=10, color=C["muted"], family=MONO)
        d.text(56, y0 + 76, "db", size=10, color=C["soft"], family=MONO)
        d.text(56, y0 + 110, "api", size=10, color=C["soft"], family=MONO)
        bar(0, 7, y0 + 58, "container running · Postgres still initialising", "store")
        bar(7, 10, y0 + 58, "ready ✓", "backend")
        if not good:
            bar(1, 3.4, y0 + 92, "connect ✗ refused", "security")
            bar(3.4, 7, y0 + 92, "crashed / restart loop", "optional")
        else:
            bar(1, 7, y0 + 92, "waiting until db is healthy", "optional")
            bar(7, 10, y0 + 92, "starts · connects ✓", "focal")
            for t in (2, 4, 6):
                d.raw(f'<circle cx="{X(t)}" cy="{y0 + 54}" r="3" fill="{C["accent"]}"/>', "over")
            d.text(X(2), y0 + 18, "healthcheck: pg_isready every 2 s", size=9, color=C["accent"], family=MONO)
    d.raw(f'<line x1="{X(0)}" y1="352" x2="{X(10)}" y2="352" stroke="{C["rules"]}" stroke-width="1"/>', "over")
    for t in range(0, 11, 2):
        d.text(X(t), 368, f"{t}s", size=9, color=C["soft"], anchor="middle", family=MONO)
    d.text(40, 400, "Container running ≠ application ready. Kubernetes solves the same problem with readiness probes.",
           size=11, color=C["ink"], italic=True)
    return d


def k8s_objects():
    d = D("6b-k8s-objects", "Core Kubernetes objects and how they connect",
          "A Deployment creates a ReplicaSet that keeps three Pods running; a Service selects the Pods by label and load-balances client traffic; a ConfigMap feeds configuration.",
          w=960, h=480, eyebrow="Architecture")
    cl = d.node(40, 168, 112, 64, "Client", "other service", kind="input")
    sv = d.node(216, 152, 168, 96, "Service", "ClusterIP · stable DNS", tag="NETWORK", kind="focal",
                lines=["selector: app=catalog"], sub_size=9.5)
    pods = [d.node(464, 64 + i * 104, 136, 64, "Pod", f"app=catalog · 10.1.0.{i + 4}", sub_size=8.5) for i in range(3)]
    dep = d.node(704, 64, 216, 64, "Deployment", "replicas: 3 · image: v2", tag="DESIRED")
    rs = d.node(704, 168, 216, 64, "ReplicaSet", "keeps exactly 3 Pods")
    cm = d.node(448, 384, 168, 56, "ConfigMap / Secret", "env vars · files", kind="store")
    d.arrow([(cl.r, 200), (sv.x, 200)], kind="accent")
    d.label_h(cl.r, sv.x, 200, "HTTP")
    for i, p in enumerate(pods):
        y0 = 176 + i * 24
        d.arrow([(sv.r, y0), (424, y0), (424, p.cy), (p.x, p.cy)], kind="accent", dashed=True)
    d.arrow([(812, dep.b), (812, rs.y)])
    d.label_v(812, dep.b, rs.y, "CREATES")
    for i, p in enumerate(pods):
        y0 = 184 + i * 16
        if i == 1:
            d.arrow([(rs.x, 200), (656, 200), (656, p.cy), (p.r, p.cy)])
        elif i == 0:
            d.arrow([(rs.x, 184), (640, 184), (640, p.cy), (p.r, p.cy)])
        else:
            d.arrow([(rs.x, 216), (640, 216), (640, p.cy), (p.r, p.cy)])
    d.arrow([(532, cm.y), (532, pods[2].b)], dashed=True)
    d.label_v(532, pods[2].b, cm.y, "INJECTS")
    d.text(704, 280, "Pods are ephemeral: IPs change,", size=11, color=C["muted"], italic=True)
    d.text(704, 298, "so clients use the Service, never", size=11, color=C["muted"], italic=True)
    d.text(704, 316, "a Pod IP.", size=11, color=C["muted"], italic=True)
    d.legend([("focal", "Stable entry point"), ("accent-dashed", "Label selector (load balanced)"),
              ("muted", "Owns / manages")], y=448)
    return d


def reconcile():
    d = D("6c-reconcile-loop", "Declarative control loop: observe, diff, act",
          "Controllers repeatedly compare desired state stored in etcd with actual state and act to close the gap.",
          w=960, h=440, eyebrow="Loop")
    hub = d.node(368, 176, 224, 88, "Controller", "runs forever", tag="HUB", kind="focal",
                 lines=["actual → desired"])
    s1 = d.node(336, 40, 288, 64, "1 · Desired state", "replicas: 3 (YAML in etcd)")
    s2 = d.node(688, 176, 232, 88, "2 · Observe actual", "2 Pods running", lines=["one Pod crashed"])
    s3 = d.node(336, 336, 288, 64, "3 · Diff", "3 − 2 = 1 missing")
    s4 = d.node(40, 176, 232, 88, "4 · Act", "create 1 Pod", lines=["via the API server"])
    d.arrow([(s1.r, 72), (804, 72), (804, s2.y)], kind="accent")
    d.arrow([(804, s2.b), (804, 368), (s3.r, 368)], kind="accent")
    d.arrow([(s3.x, 368), (156, 368), (156, s4.b)], kind="accent")
    d.arrow([(156, s4.y), (156, 72), (s1.x, 72)], kind="accent")
    d.label_h(s1.r, 804, 72, "COMPARE")
    d.label_h(s3.r, 804, 368, "CALCULATE GAP")
    d.label_h(156, s3.x, 368, "FIX")
    d.label_h(156, s1.x, 72, "REPEAT")
    d.text(40, 424, "Imperative = run commands once (docker run). Declarative = state the goal; the loop gives self-healing and drift correction.",
           size=11, color=C["muted"], italic=True)
    return d


def self_heal():
    d = D("6d-self-healing-sequence", "Self-healing after a Pod or node failure",
          "Sequence of messages between kubelet, API server, ReplicaSet controller and scheduler when a Pod is lost and replaced.",
          w=960, h=520, eyebrow="Sequence")
    lx = {"kubelet": 120, "api": 360, "rs": 600, "sch": 840}
    heads = [("kubelet", "kubelet", "on each node"), ("api", "API server", "+ etcd"),
             ("rs", "ReplicaSet ctrl", "controller-manager"), ("sch", "Scheduler", "kube-scheduler")]
    for k, n, s in heads:
        x = lx[k]
        d.raw(f'<line x1="{x}" y1="96" x2="{x}" y2="452" stroke="{C["rules"]}" stroke-width="1" stroke-dasharray="4,4"/>', "zones")
        d.node(x - 84, 40, 168, 56, n, s, kind="focal" if k == "rs" else "backend", sub_size=9)
    d.node(40, 116, 160, 36, "Pod crashes / node dies", kind="security", name_size=10.5)
    msgs = [(180, "kubelet", "api", "1 POD FAILED", None),
            (224, "rs", "api", "2 SEE 2 ≠ 3", None),
            (268, "rs", "api", "3 CREATE POD", None),
            (312, "sch", "api", "4 BIND NODE-B", 730),
            (356, "api", "kubelet", "5 START POD", None),
            (400, "kubelet", "api", "6 READY ✓", None)]
    for y, a, b, lab, lxp in msgs:
        x1, x2 = lx[a], lx[b]
        dirn = 1 if x2 > x1 else -1
        d.arrow([(x1, y), (x2 - dirn * 2, y)], kind="accent" if lab.startswith("3") else "muted")
        d.label(lxp or (x1 + x2) / 2, y - 14, lab)
    d.node(40, 440, 880, 36, None, kind="plain", lines=["Pod passes its readiness probe → added to the Service endpoints → traffic flows again. No human involved."],
           line_size=11, line_color=C["ink"])
    d.text(40, 504, "Liveness failure is handled locally: kubelet just restarts the container (restartPolicy). Steps 2–5 replace a Pod that is gone.",
           size=11, color=C["muted"], italic=True)
    return d


def probes():
    d = D("6e-probes", "Readiness vs liveness probes",
          "The kubelet runs two probes: a failed readiness probe removes the Pod from Service traffic, a failed liveness probe restarts the container.",
          w=960, h=420, eyebrow="Flowchart")
    pod = d.node(360, 40, 240, 64, "Pod running", "kubelet probes every few seconds", sub_size=9)
    rd = d.node(120, 152, 240, 64, "Readiness probe", "/actuator/health/readiness", tag="TRAFFIC?", sub_size=9)
    lv = d.node(600, 152, 240, 64, "Liveness probe", "/actuator/health/liveness", tag="ALIVE?", sub_size=9)
    o1 = d.node(40, 272, 200, 72, "In Service endpoints", "receives traffic", kind="backend", name_size=12)
    o2 = d.node(256, 272, 200, 72, "Removed from endpoints", "NOT restarted", kind="store", name_size=12)
    o3 = d.node(504, 272, 200, 72, "Nothing happens", "keeps running", kind="backend", name_size=12)
    o4 = d.node(720, 272, 200, 72, "Container restarted", "by kubelet", kind="focal", name_size=12)
    d.arrow([(440, pod.b), (440, 128), (240, 128), (240, rd.y)])
    d.arrow([(520, pod.b), (520, 128), (720, 128), (720, lv.y)])
    for (sx, tx, lab, ox) in [(200, o1.cx, "PASS", None), (280, o2.cx, "FAIL", None),
                              (680, o3.cx, "PASS", None), (760, o4.cx, "FAIL", None)]:
        d.arrow([(sx, 216), (sx, 244), (tx, 244), (tx, 272)], kind="accent" if lab == "FAIL" and sx == 760 else "muted")
        d.label((sx + tx) / 2, 230, lab)
    d.text(40, 380, "Lab lesson: Spring Boot needs ~20–30 s to start. Without readiness, rolling updates sent traffic to booting Pods (502/503).",
           size=11, color=C["ink"])
    d.text(40, 400, "Startup probe: holds the other two back until a slow app has booted.", size=11, color=C["muted"])
    return d


def rolling():
    d = D("6f-rolling-update", "Rolling update with maxSurge 1, maxUnavailable 0",
          "Five snapshots of a Deployment replacing v1 Pods with v2 Pods one at a time while three ready Pods always serve traffic.",
          w=960, h=360, eyebrow="Steps")
    snaps = [("t0", ["v1", "v1", "v1"]), ("t1", ["v1", "v1", "v1", "v2…"]), ("t2", ["v1", "v1", "v2", "v2…"]),
             ("t3", ["v1", "v2", "v2", "v2…"]), ("t4", ["v2", "v2", "v2"])]
    for i, (t, pods) in enumerate(snaps):
        x = 40 + i * 180
        d.zone(x, 48, 160, 232, t)
        for j, p in enumerate(pods):
            kind = "backend" if p == "v1" else ("optional" if p.endswith("…") else "focal")
            sub = "ready" if not p.endswith("…") else "starting · not ready"
            d.node(x + 16, 68 + j * 50, 128, 42, f"Pod {p.rstrip('…')}", sub, kind=kind, name_size=11.5, sub_size=8.5)
        if i < 4:
            d.arrow([(x + 160, 164), (x + 180, 164)])
    d.text(40, 304, "Only READY Pods get traffic, so capacity never drops below 3. Bad release? kubectl rollout undo → previous ReplicaSet.",
           size=11, color=C["ink"])
    d.legend([("backend", "v1 ready"), ("focal", "v2 ready"), ("optional", "v2 starting (no traffic)")], y=320)
    return d


if __name__ == "__main__":
    for fn in [ns_cgroups, docker_arch, layers, storage, compose_health, k8s_objects, reconcile, self_heal, probes, rolling]:
        print(fn().save(OUT))
