from dd import D, C, MONO, SANS

OUT = __import__("pathlib").Path(__file__).resolve().parent.parent / "html"
OUT.mkdir(exist_ok=True)
built = []


def course_map():
    d = D("00-course-map", "How the course fits together",
          "Concept map linking cloud foundations to cloud native principles, then build, run and operate topics, with importance stars.",
          w=960, h=420, eyebrow="Overview")
    cols = [(40, "1 · Why"), (270, "2 · Build"), (500, "3 · Run"), (730, "4 · Operate + ship")]
    for x, t in cols:
        d.eyebrow_txt(x, 52, t)
    W, H = 190, 104
    r1, r2 = 72, 220
    f = d.node(40, r1, W, H, "Cloud foundations", "§1", lines=["NIST · IaaS/PaaS/SaaS", "deployment models", "★ context"], kind="store")
    cn = d.node(40, r2, W, H, "Cloud native", "§2", lines=["5 properties · 3 Ps", "design for failure", "★★★ core"], kind="focal")
    cf = d.node(270, r1, W, H, "Configuration", "§3", lines=["15-factor · profiles", "Config Server", "★★ important"])
    ct = d.node(270, r2, W, H, "Containers + Docker", "§4 – §5", lines=["VM vs container · layers", "networks · volumes", "★★★ core"])
    k8 = d.node(500, r1, W, H, "Kubernetes", "§6", lines=["control plane · objects", "self-healing · probes", "★★★ core"], kind="focal")
    aw = d.node(500, r2, W, H, "AWS architectures", "§9", lines=["SQS/SNS · Lambda", "microservices · ECS", "★★ important"])
    ob = d.node(730, r1, W, H, "Observability", "§7", lines=["metrics · logs · traces", "LGTM · RED", "★★★ core"])
    ci = d.node(730, r2, W, H, "CI/CD + GitOps", "§8", lines=["pipeline · registry", "Argo CD pull model", "★★★ core"])
    d.arrow([(135, f.b), (135, cn.y)])
    d.arrow([(cn.r, 268), (ct.x, 268)], kind="accent")
    d.arrow([(cn.r, 244), (250, 244), (250, 124), (cf.x, 124)])
    d.arrow([(ct.r, 244), (480, 244), (480, 124), (k8.x, 124)], kind="accent")
    d.arrow([(ct.r, 292), (aw.x, 292)])
    d.arrow([(k8.r, 124), (ob.x, 124)])
    d.arrow([(k8.r, 148), (710, 148), (710, 268), (ci.x, 268)])
    d.text(40, 360, "Read left to right: why cloud native exists → how apps are packaged → where they run → how they are watched and shipped.",
           size=11, color=C["muted"], italic=True)
    d.legend([("focal", "Highest-weight topic"), ("backend", "Core topic"), ("store", "Context"),
              ("accent", "Main learning path")], y=376)
    return d


def vm_vs_container():
    d = D("4a-vm-vs-container", "Virtual machines vs containers",
          "Side-by-side layer stacks: each VM carries a guest OS and kernel on a hypervisor, while containers share one host kernel.",
          w=960, h=480, eyebrow="Layer stack")
    for (zx, lab, cap) in [(40, "Virtual machines", "virtualise the HARDWARE"),
                           (500, "Containers", "virtualise the OPERATING SYSTEM")]:
        d.zone(zx, 40, 420, 384, lab)
        d.text(zx + 210, 68, cap, size=11, color=C["muted"], anchor="middle", family=MONO, track=0.04)
    # VM stack
    xs = [56, 190, 324]
    for i, x in enumerate(xs):
        d.zone(x - 4, 88, 128, 176, "VM" if i == 0 else None, kind="optional", fill="none")
        d.node(x, 96, 120, 40, f"App {'ABC'[i]}", kind="backend")
        d.node(x, 144, 120, 40, "Bins / libs", kind="plain", name_size=11)
        d.node(x, 192, 120, 64, "Guest OS", "own kernel · GBs", kind="store")
    d.node(56, 272, 388, 40, "Hypervisor", "Type 1: ESXi, KVM, Xen · Type 2: VirtualBox", kind="input")
    d.node(56, 320, 388, 40, "Physical hardware", "CPU · RAM · disk · NIC", kind="external")
    # container stack
    xs = [516, 650, 784]
    for i, x in enumerate(xs):
        d.zone(x - 4, 88, 128, 104, "Container" if i == 0 else None, kind="optional", fill="none")
        d.node(x, 96, 120, 40, f"App {'ABC'[i]}", kind="backend")
        d.node(x, 144, 120, 40, "Bins / libs", kind="plain", name_size=11)
    d.node(516, 204, 388, 48, "Container runtime", "dockerd → containerd → runc", kind="input")
    d.node(516, 260, 388, 52, "ONE shared host kernel", "namespaces isolate · cgroups limit", kind="focal")
    d.node(516, 320, 388, 40, "Physical hardware", "CPU · RAM · disk · NIC", kind="external")
    for zx, a, b in [(40, "GBs per instance · boots in minutes", "strong isolation · any guest OS"),
                     (500, "MBs per instance · starts in milliseconds", "weaker isolation · same kernel family")]:
        d.text(zx + 210, 388, a, size=11, color=C["ink"], anchor="middle", weight=600)
        d.text(zx + 210, 406, b, size=10.5, color=C["muted"], anchor="middle")
    d.legend([("focal", "Key difference"), ("store", "Per-VM OS"), ("input", "Virtualisation layer"),
              ("external", "Hardware")], y=436)
    return d


def k8s_arch():
    d = D("6a-k8s-architecture", "Kubernetes cluster architecture",
          "Control plane components around the API server, with etcd as the store and worker nodes running kubelet, kube-proxy and Pods.",
          w=960, h=476, eyebrow="Architecture")
    d.zone(200, 40, 400, 336, "Control plane")
    d.zone(640, 40, 280, 336, "Worker nodes")
    kc = d.node(40, 168, 128, 64, "kubectl", "CI · Argo CD", tag="CLIENT", kind="input")
    api = d.node(232, 168, 168, 64, "kube-apiserver", "REST · authN/authZ", tag="HUB", kind="focal")
    sch = d.node(232, 64, 168, 56, "kube-scheduler", "picks a node for new Pods")
    cm = d.node(232, 280, 168, 56, "controller-manager", "reconcile loops")
    et = d.node(440, 64, 136, 56, "etcd", "cluster state (key-value)", kind="store", sub_size=9)
    n1 = d.node(656, 64, 248, 136, "Worker node 1", tag="NODE", align="left",
                lines=["kubelet: starts Pods, runs probes", "kube-proxy: Service routing", "containerd: runs containers"])
    n2 = d.node(656, 240, 248, 136, "Worker node 2", tag="NODE", align="left",
                lines=["kubelet: starts Pods, runs probes", "kube-proxy: Service routing", "containerd: runs containers"])
    d.arrow([(kc.r, 200), (api.x, 200)], kind="accent")
    d.label_h(kc.r, api.x, 200, "REST")
    d.arrow([(316, sch.b), (316, api.y)])
    d.label_v(316, sch.b, api.y, "WATCH + BIND")
    d.arrow([(316, cm.y), (316, api.b)])
    d.label_v(316, api.b, cm.y, "WATCH + FIX")
    d.arrow([(api.r, 184), (508, 184), (508, et.b)])
    d.label_v(508, 184, et.b, "READ / WRITE")
    d.arrow([(api.r, 200), (624, 200), (624, 132), (n1.x, 132)])
    d.arrow([(api.r, 216), (612, 216), (612, 308), (n2.x, 308)])
    d.label(506, 230, "PODSPECS/STATUS")
    d.text(40, 404, "Everything talks through the API server · only the API server talks to etcd · controllers keep actual = desired.",
           size=11, color=C["muted"], italic=True)
    d.legend([("focal", "Single entry point"), ("backend", "Component"), ("store", "State store"),
              ("input", "Client")], y=424)
    return d


def docker_three_tier():
    d = D("5a-docker-three-tier-networks", "Least-privilege Docker networks for a three-tier app",
          "Web attaches only to the frontend network, the database only to an internal backend network, and the API to both.",
          w=960, h=440, eyebrow="Architecture")
    inet = d.node(40, 168, 120, 64, "Internet", "users", kind="external")
    web = d.node(272, 168, 136, 64, "web", "nginx · frontend", tag="TIER 1")
    api = d.node(476, 168, 136, 64, "api", "attached to BOTH", tag="TIER 2", kind="focal")
    db = d.node(680, 168, 136, 64, "db", "postgres · no -p", tag="TIER 3", kind="store")
    # network buses
    d.raw(f'<line x1="232" y1="104" x2="652" y2="104" stroke="{C["muted"]}" stroke-width="4" stroke-linecap="round"/>', "arrows")
    d.raw(f'<line x1="452" y1="296" x2="872" y2="296" stroke="{C["accent"]}" stroke-width="4" stroke-dasharray="10,6" stroke-linecap="round"/>', "arrows")
    d.eyebrow_txt(232, 88, "frontend-net · user-defined bridge", color=C["muted"])
    d.eyebrow_txt(872, 320, "backend-net · internal: true (no internet)", color=C["accent"], anchor="end")
    for x, y1, y2 in [(web.cx, 104, web.y), (api.cx, 104, api.y), (api.cx, api.b, 296), (db.cx, db.b, 296)]:
        d.raw(f'<line x1="{x:g}" y1="{y1}" x2="{x:g}" y2="{y2}" stroke="{C["muted"]}" stroke-width="1.2"/>', "arrows")
        d.raw(f'<circle cx="{x:g}" cy="{104 if y1 == 104 else 296}" r="3.5" fill="{C["paper"]}" stroke="{C["muted"]}" stroke-width="1.2"/>', "over")
    d.arrow([(inet.r, 200), (web.x, 200)], kind="accent")
    d.label_h(inet.r, web.x, 200, "-p 443:443")
    d.arrow([(web.r, 200), (api.x, 200)], kind="accent")
    d.label_h(web.r, api.x, 200, "HTTP")
    d.arrow([(api.r, 200), (db.x, 200)], kind="accent")
    d.label_h(api.r, db.x, 200, "SQL")
    d.text(40, 352, "Allowed: internet → web (only published port) · web → api · api → db", size=11, color=C["ink"], weight=600)
    d.text(40, 372, "Blocked: web → db (no shared network) · internet → api/db (no published ports, internal network)",
           size=11, color=C["muted"])
    d.legend([("focal", "Multi-homed container"), ("store", "Data tier"),
              ("accent", "Allowed traffic")], y=396)
    return d


for fn in [course_map, vm_vs_container, k8s_arch, docker_three_tier]:
    built.append(fn().save(OUT))
print("\n".join(str(p) for p in built))
