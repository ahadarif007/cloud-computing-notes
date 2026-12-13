"""Sample-exam answer figures (SAMPLE_EXAM_QA.md)."""
from dd import D, C, MONO, SANS, KIND
import pathlib, math

OUT = pathlib.Path(__file__).resolve().parent.parent / "html"


def failure_scale():
    d = D("qa-1c-failure-at-scale", "Why scale changes everything: failure becomes constant",
          "Bar chart of the probability that at least one server fails on a given day, for fleets of 10 to 100,000 servers with a 30-year MTBF.",
          w=960, h=440, eyebrow="Bar chart")
    ns = [10, 100, 1_000, 10_000, 100_000]
    p = 1 / (30 * 365)
    x0, y0, H = 160, 340, 256
    d.raw(f'<line x1="{x0 - 16}" y1="{y0}" x2="900" y2="{y0}" stroke="{C["rules"]}" stroke-width="1"/>', "zones")
    for pct in (0, 25, 50, 75, 100):
        y = y0 - H * pct / 100
        d.raw(f'<line x1="{x0 - 16}" y1="{y}" x2="900" y2="{y}" stroke="{C["rule"]}" stroke-width="0.8"/>', "zones")
        d.text(x0 - 24, y + 3, f"{pct}%", size=9, color=C["soft"], anchor="end", family=MONO)
    for i, n in enumerate(ns):
        prob = 1 - (1 - p) ** n
        exp = n * p
        bx = x0 + 24 + i * 144
        bh = max(2, H * prob)
        foc = n == 10_000
        d.raw(f'<rect x="{bx}" y="{y0 - bh:.1f}" width="88" height="{bh:.1f}" rx="2" fill="{C["accent"] if foc else C["rules"]}"/>', "nodes")
        lab = f"{prob * 100:.2f}%" if prob < 0.01 else f"{prob * 100:.0f}%"
        d.text(bx + 44, y0 - bh - 8, lab, size=12, color=C["accent"] if foc else C["ink"], anchor="middle", weight=600)
        d.text(bx + 44, y0 + 18, f"{n:,} servers", size=10.5, color=C["ink"], anchor="middle", weight=600)
        d.text(bx + 44, y0 + 34, f"≈ {exp:.2g} failures / day", size=9, color=C["soft"], anchor="middle", family=MONO)
    d.eyebrow_txt(40, 44, "p(at least one server fails today) · MTBF 30 years per server")
    d.text(40, 420, "Hundreds of users: failure is rare. Millions of users: something is always broken, so resilience, elasticity and observability must be designed in.",
           size=11, color=C["muted"], italic=True)
    return d


def config_sprawl():
    d = D("qa-2c-config-sprawl", "Config sprawl: local files vs centralised config",
          "Grid of services times environments each holding its own config file with drift, compared with one Git repo served by a Config Server.",
          w=960, h=420, eyebrow="Architecture delta")
    d.zone(40, 48, 424, 296, "Local files · services × environments")
    d.zone(504, 48, 416, 296, "Centralised", kind="focal", label_color=C["accent"])
    envs = ["dev", "test", "stage", "prod"]
    for j, e_ in enumerate(envs):
        d.text(152 + j * 76 + 32, 84, e_, size=9.5, color=C["soft"], anchor="middle", family=MONO)
    drift = {(1, 3), (3, 1), (4, 2)}
    for i, s in enumerate("ABCDE"):
        y = 96 + i * 44
        d.text(72, y + 21, f"svc {s}", size=11, color=C["ink"], weight=600)
        for j in range(4):
            x = 152 + j * 76
            kind = "security" if (i, j) in drift else "plain"
            d.node(x, y, 64, 32, "drift" if (i, j) in drift else ".yml", kind=kind, name_size=10)
    d.text(56, 328, "5 services × 4 envs = 20 copies · edit N places", size=10.5, color=C["muted"])
    g = d.node(528, 96, 168, 64, "Git config-repo", "{app}-{profile}.yml", kind="store", sub_size=9)
    cs = d.node(528, 232, 168, 72, "Config Server", "one source of truth", kind="focal", sub_size=9)
    sv = d.node(752, 120, 144, 160, "Services A … N", tag="CLIENTS", lines=["fetch at startup", "refresh at runtime", "same values for", "every instance"])
    d.arrow([(612, g.b), (612, cs.y)])
    d.label_v(612, g.b, cs.y, "PULL")
    d.arrow([(cs.r, 268), (724, 268), (724, 200), (sv.x, 200)], kind="accent")
    d.label(724 - 48, 254, "HTTP")
    d.text(40, 380, "Centralised config gives consistency, change-once, Git audit + rollback, PR review, secure secrets and runtime refresh.",
           size=11, color=C["ink"])
    d.text(40, 400, "Price: the Config Server is critical → run replicas, cache on clients, timeouts + retry with backoff.",
           size=11, color=C["muted"], italic=True)
    return d


def heal_paths():
    d = D("qa-3c-self-healing-paths", "Two self-healing paths in Kubernetes",
          "A container failure is fixed by the kubelet restarting it in place; a lost Pod or node is fixed by the ReplicaSet controller, scheduler and kubelet creating a replacement.",
          w=960, h=400, eyebrow="Flowchart")
    d.zone(24, 48, 912, 128, "Container-level failure · fixed locally on the node")
    d.zone(24, 216, 912, 128, "Pod / node lost · fixed by the control plane", kind="focal", label_color=C["accent"])
    row1 = [("Container fails", ["process exits or", "liveness probe fails"], "security"),
            ("kubelet restarts", ["same Pod, same node", "per restartPolicy"], "backend"),
            ("Backs off", ["CrashLoopBackOff", "if it keeps failing"], "store")]
    row2 = [("Pod or node lost", ["Pod deleted/evicted", "or node NotReady"], "security"),
            ("ReplicaSet ctrl", ["sees 2 ≠ 3", "creates a Pod"], "focal"),
            ("Scheduler", ["binds Pod to a", "healthy node"], "backend"),
            ("kubelet", ["pulls image,", "starts container"], "backend"),
            ("Readiness ✓", ["added to Service", "endpoints"], "backend")]
    for y, row in [(68, row1), (236, row2)]:
        for i, (n, ls, k) in enumerate(row):
            x = 40 + i * 180
            d.node(x, y, 160, 88, n, lines=ls, kind=k, name_size=12.5)
            if i < len(row) - 1:
                d.arrow([(x + 160, y + 44), (x + 180, y + 44)], kind="accent" if y == 236 else "muted")
    d.text(40, 376, "Every step reads and writes through the API server (state in etcd): desired replicas: 3, controllers loop until actual = desired.",
           size=11, color=C["muted"], italic=True)
    return d


def ci_feedback():
    d = D("qa-4a-ci-feedback", "Without CI vs with CI: integration and feedback",
          "Timeline comparing weeks of isolated branch work ending in merge hell and late bugs with small daily commits that are built and tested within minutes.",
          w=960, h=400, eyebrow="Timeline")
    x0, wk = 208, 136
    X = lambda t: x0 + t * wk

    def bar(t1, t2, y, text, kind, h=32):
        fill, stroke, dash, _ = KIND[kind]
        dd = f' stroke-dasharray="{dash}"' if dash else ""
        d.raw(f'<rect x="{X(t1):g}" y="{y}" width="{X(t2) - X(t1):g}" height="{h}" rx="4" fill="{C["paper"]}"/>'
              f'<rect x="{X(t1):g}" y="{y}" width="{X(t2) - X(t1):g}" height="{h}" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1"{dd}/>'
              f'<text x="{(X(t1) + X(t2)) / 2:g}" y="{y + h / 2 + 4}" fill="{C["ink"]}" font-size="10.5" font-family="{SANS}" text-anchor="middle">{text}</text>', "nodes")

    d.zone(40, 48, 880, 128, None)
    d.text(56, 80, "Without CI", size=13, color=C["ink"], weight=600)
    d.text(56, 98, "integrate late", size=10, color=C["muted"], family=MONO)
    bar(0, 2.8, 72, "feature branch · weeks without integrating", "optional")
    bar(2.8, 3.6, 72, "merge hell", "security")
    bar(3.6, 4.2, 72, "manual build", "store")
    bar(4.3, 5.0, 72, "bug in prod", "security")
    d.arrow([(X(0), 132), (X(4.3), 132)], kind="soft", dashed=True)
    d.label((X(0) + X(4.3)) / 2, 146, "FEEDBACK: WEEKS")

    d.zone(40, 208, 880, 128, None, kind="focal")
    d.text(56, 240, "With CI", size=13, color=C["accent"], weight=600)
    d.text(56, 258, "integrate daily", size=10, color=C["muted"], family=MONO)
    d.raw(f'<line x1="{X(0)}" y1="248" x2="{X(5)}" y2="248" stroke="{C["muted"]}" stroke-width="2"/>', "arrows")
    for i in range(13):
        t = 0.1 + i * 0.38
        cx = X(t)
        bad = i == 5
        d.raw(f'<rect x="{cx - 10:.1f}" y="238" width="20" height="20" rx="3" fill="{C["accent"] if bad else C["white"]}" stroke="{C["accent"] if bad else C["ink"]}" stroke-width="1"/>'
              f'<text x="{cx:.1f}" y="252" fill="{C["white"] if bad else C["ink"]}" font-size="11" font-family="{SANS}" text-anchor="middle">{"✗" if bad else "✓"}</text>', "nodes")
    d.text(X(0.1 + 5 * 0.38), 280, "red build fixed in minutes", size=10, color=C["accent"], anchor="middle")
    d.text(X(0), 312, "each push: build + test + scan automatically · main always green · small diffs = cheap debugging",
           size=10.5, color=C["ink"])
    for t in range(6):
        d.text(X(t), 360, f"week {t}", size=9, color=C["soft"], anchor="middle", family=MONO)
    d.text(40, 392, "CI attacks three problems: integration (merge hell), slow feedback, and unreliable manual builds.",
           size=11, color=C["muted"], italic=True)
    return d


def registry_flow():
    d = D("qa-4b-registry-flow", "The registry as hand-off: build once, promote the same image",
          "Commit, CI and docker build push a SHA-tagged image to a registry, and dev, staging and prod all pull that same immutable image.",
          w=960, h=480, eyebrow="Data flow")
    s1 = d.node(40, 72, 208, 72, "1 · git push", "commit 3f2a9c1", kind="input")
    s2 = d.node(40, 192, 208, 72, "2 · CI commit stage", "build · test · scan", sub_size=9.5)
    s3 = d.node(40, 312, 208, 72, "3 · docker build + tag", "app:3f2a9c1", sub_size=9.5)
    rg = d.node(336, 160, 264, 200, "Container registry", "GHCR · ECR · Docker Hub", tag="HAND-OFF", kind="focal",
                align="left", sub_size=9.5,
                lines=["app:3f2a9c1  ← commit SHA", "app:v1.4.0   ← release", "app:latest   ✗ avoid in prod",
                       "access control · scanning", "layer cache · rollback"])
    envs = [d.node(712, 100 + i * 128, 208, 64, e_, "app:3f2a9c1", kind="backend") for i, e_ in enumerate(["dev", "staging", "prod"])]
    d.arrow([(144, s1.b), (144, s2.y)])
    d.arrow([(144, s2.b), (144, s3.y)])
    d.label_v(144, s2.b, s3.y, "ON PASS")
    d.arrow([(s3.r, 348), (292, 348), (292, 320), (rg.x, 320)], kind="accent")
    d.label(292 - 4, 362, "PUSH")
    d.arrow([(rg.r, 216), (656, 216), (656, 132), (envs[0].x, 132)])
    d.arrow([(rg.r, 260), (envs[1].x, 260)])
    d.arrow([(rg.r, 304), (656, 304), (656, 388), (envs[2].x, 388)])
    d.label(656, 246, "PULL")
    d.text(40, 432, "Same digest in every environment (build, release, run · dev/prod parity). Rollback = redeploy the previous tag.",
           size=11, color=C["ink"])
    d.text(40, 452, "Deploy step: push model runs kubectl apply; GitOps commits the new tag and Argo CD syncs.",
           size=11, color=C["muted"], italic=True)
    return d


if __name__ == "__main__":
    for fn in [failure_scale, config_sprawl, heal_paths, ci_feedback, registry_flow]:
        print(fn().save(OUT))
