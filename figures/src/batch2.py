"""Sections 1-3: foundations, cloud native, configuration."""
from dd import D, C, MONO, SANS, KIND
import pathlib

OUT = pathlib.Path(__file__).resolve().parent.parent / "html"


def timeline():
    d = D("1a-cloud-timeline", "From mainframes to cloud native",
          "Timeline of computing eras from 1960s mainframes through AWS in 2006 to Docker, Kubernetes and the CNCF.",
          w=960, h=320, eyebrow="Timeline")
    ev = [("1960s", "Mainframes", "time-sharing"), ("1980s", "Personal PCs", "local apps"),
          ("1990s", "Client–server", "fat clients"), ("2000s", "Web + VMs", "hypervisors"),
          ("2006", "AWS EC2 · S3", "on-demand cloud"), ("2013", "Docker", "app containers"),
          ("2014", "Kubernetes", "orchestration"), ("2015", "CNCF · OCI", "open standards")]
    y = 160
    d.raw(f'<line x1="56" y1="{y}" x2="904" y2="{y}" stroke="{C["rules"]}" stroke-width="2"/>', "arrows")
    d.raw(f'<line x1="650" y1="{y}" x2="904" y2="{y}" stroke="{C["accent"]}" stroke-width="2"/>', "arrows")
    for i, (yr, a, b) in enumerate(ev):
        x = 80 + i * 114
        focal = yr == "2006"
        col = C["accent"] if focal else C["ink"]
        up = i % 2 == 0
        d.raw(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - 28 if up else y + 28}" stroke="{C["rules"]}" stroke-width="1"/>', "arrows")
        d.raw(f'<circle cx="{x}" cy="{y}" r="6" fill="{C["accent"] if focal else C["paper"]}" stroke="{col}" stroke-width="1.6"/>', "over")
        ty = y - 84 if up else y + 48
        d.text(x, ty, yr, size=11, color=col, anchor="middle", weight=600, family=MONO)
        d.text(x, ty + 18, a, size=12, color=C["ink"], anchor="middle", weight=600)
        d.text(x, ty + 34, b, size=10.5, color=C["muted"], anchor="middle")
    d.eyebrow_txt(650, 290, "cloud native era", color=C["accent"])
    d.eyebrow_txt(56, 290, "from owning machines → renting capacity → declaring desired state")
    return d


def service_models():
    d = D("1b-service-models", "Who manages what: on-premises vs IaaS vs PaaS vs SaaS",
          "Responsibility grid of nine stack layers across four service models, showing the provider taking over more layers from left to right.",
          w=960, h=520, eyebrow="Responsibility grid")
    layers = ["Applications", "Data", "Runtime", "Middleware", "Operating system", "Virtualisation",
              "Servers", "Storage", "Networking"]
    cols = [("On-premises", "your data centre", 9), ("IaaS", "EC2 · VMs", 4),
            ("PaaS", "Beanstalk · App Runner", 7), ("SaaS", "Gmail · Salesforce", 9)]
    x0, cw, gap = 160, 176, 16
    for c, (name, ex, prov) in enumerate(cols):
        x = x0 + c * (cw + gap)
        d.text(x + cw / 2, 56, name, size=14, color=C["ink"], anchor="middle", weight=600)
        d.text(x + cw / 2, 74, ex, size=9.5, color=C["soft"], anchor="middle", family=MONO)
        provider_n = 0 if c == 0 else prov
        for r, lay in enumerate(layers):
            y = 92 + r * 36
            mine = r < 9 - provider_n
            d.node(x, y, cw, 30, lay, kind="backend" if mine else "store", name_size=11)
        if 0 < provider_n < 9:
            by = 92 + (9 - provider_n) * 36 - 3
            d.raw(f'<line x1="{x - 6}" y1="{by}" x2="{x + cw + 6}" y2="{by}" stroke="{C["accent"]}" stroke-width="2.5"/>', "over")
    d.eyebrow_txt(40, 104, "you", color=C["ink"])
    d.eyebrow_txt(40, 116, "manage", color=C["ink"])
    d.eyebrow_txt(40, 400, "provider", color=C["soft"])
    d.eyebrow_txt(40, 412, "manages", color=C["soft"])
    d.text(40, 444, "Left → right: less to operate, less control, faster to start. Even in SaaS you still own your data and who can access it.",
           size=11, color=C["muted"], italic=True)
    d.legend([("backend", "You manage"), ("store", "Cloud provider manages"), ("accent", "Responsibility line")], y=460)
    return d


def resilience():
    d = D("2a-failure-scopes", "Designing for failure: single AZ vs multi-AZ vs multi-region",
          "Three deployments of increasing redundancy and the largest failure each one survives.",
          w=960, h=400, eyebrow="Nested scopes")
    panels = [(40, "Single AZ", "e.g. IMDb (2015)", "survives: one server", [[1, 0, 0]]),
              (348, "Multi-AZ", "e.g. Nest (2015)", "survives: a data-centre (AZ) outage", [[1, 1, 1]]),
              (656, "Multi-region", "e.g. Netflix (2015)", "survives: a whole region outage", [[1, 1, 1], [1, 1, 1]])]
    for i, (x, name, ex, surv, regions) in enumerate(panels):
        focal = i == 2
        d.zone(x, 40, 264, 300, name, kind="focal" if focal else "plain",
               label_color=C["accent"] if focal else None)
        d.text(x + 132, 66, ex, size=10, color=C["soft"], anchor="middle", family=MONO)
        if len(regions) == 1:
            rys, rh, azh = [84], 188, 140
        else:
            rys, rh, azh = [84, 180], 88, 56
        for ri, ry in enumerate(rys):
            d.raw(f'<rect x="{x + 16}" y="{ry}" width="232" height="{rh}" rx="6" fill="none" stroke="{C["rules"]}" stroke-width="1" stroke-dasharray="4,3"/>', "zones")
            d.text(x + 24, ry + 14, f"REGION {'AB'[ri]}", size=7.5, color=C["soft"], family=MONO, track=0.12, layer="zones")
            for a, has in enumerate(regions[ri]):
                ax = x + 28 + a * 72
                ay = ry + 22
                d.node(ax, ay, 64, azh - 2 if len(regions) == 1 else azh, None, kind="plain")
                d.text(ax + 32, ay + 14, f"AZ {'abc'[a]}", size=8, color=C["soft"], anchor="middle", family=MONO)
                if has:
                    ch = 22
                    cy = ay + (azh / 2) - 2
                    d.raw(f'<rect x="{ax + 10}" y="{cy}" width="44" height="{ch}" rx="3" fill="{C["white"]}" stroke="{C["ink"]}" stroke-width="1"/>'
                          f'<text x="{ax + 32}" y="{cy + 15}" fill="{C["ink"]}" font-size="10" font-weight="600" font-family="{SANS}" text-anchor="middle">app</text>', "over")
        d.text(x + 132, 312, surv, size=11, color=C["accent"] if focal else C["ink"], anchor="middle", weight=600)
    d.text(40, 372, "At scale failure is normal (10,000 servers ≈ one failure a day). In the 2015 US-East-1 outage, only the multi-region design stayed up.",
           size=11, color=C["muted"], italic=True)
    return d


def three_ps():
    d = D("2b-three-ps", "Cloud native = platforms + practices → properties",
          "Platforms and practices combine to give the five cloud native properties.",
          w=960, h=360, eyebrow="Concept map")
    pl = d.node(40, 72, 256, 216, "Platforms", "where it runs", tag="P1", align="left",
                lines=["dynamic cloud environments", "containers · Kubernetes", "serverless · managed services",
                       "public / private / hybrid"])
    pr = d.node(352, 72, 256, 216, "Properties", "what you get", tag="P2", kind="focal",
                lines=["Scalable", "Loosely coupled", "Resilient", "Observable", "Manageable"],
                line_size=12.5, line_color=C["ink"])
    pc = d.node(664, 72, 256, 216, "Practices", "how you work", tag="P3", align="left",
                lines=["microservices · declarative APIs", "automation · CI/CD", "DevOps culture",
                       "immutable infrastructure"])
    d.arrow([(pl.r, 180), (pr.x, 180)], kind="accent")
    d.label_h(pl.r, pr.x, 180, "RUN ON")
    d.arrow([(pc.x, 180), (pr.r, 180)], kind="accent")
    d.label_h(pr.r, pc.x, 180, "APPLY")
    d.text(40, 324, "CNCF: scalable apps in dynamic environments, loosely coupled systems that are resilient, manageable and observable,",
           size=11, color=C["muted"], italic=True)
    d.text(40, 342, "changed frequently and predictably with minimal toil thanks to robust automation.",
           size=11, color=C["muted"], italic=True)
    return d


def properties():
    d = D("2c-five-properties", "The five cloud native properties and how to achieve them",
          "Each cloud native property mapped to its meaning, the patterns that deliver it, and where it appears in the course.",
          w=960, h=480, eyebrow="Property map")
    rows = [("Scalable", "more load → add instances", ["stateless services · load balancer", "auto-scaling (horizontal)"], ["K8s replicas · HPA", "SQS as a buffer"]),
            ("Loosely coupled", "change parts independently", ["microservices · API contracts", "async messaging · DB per service"], ["SNS fan-out", "microservices on ECS"]),
            ("Resilient", "keep serving through failure", ["redundancy across AZs", "retries + timeouts · circuit breaker"], ["probes · ReplicaSet", "multi-AZ"]),
            ("Observable", "infer internal state from outputs", ["metrics · structured logs", "distributed traces"], ["Prometheus · Loki", "Tempo · Grafana"]),
            ("Manageable", "change behaviour without code", ["external config · feature flags", "declarative IaC · GitOps"], ["Config Server", "Argo CD"])]
    for x, t in [(40, "Property · meaning"), (340, "Patterns that deliver it"), (720, "In this course")]:
        d.eyebrow_txt(x, 52, t)
    for i, (p, m, pat, ex) in enumerate(rows):
        y = 64 + i * 80
        a = d.node(40, y, 240, 64, p, m, sub_size=9.5)
        b = d.node(340, y, 320, 64, None, lines=pat, kind="plain", line_size=11, line_color=C["ink"])
        c = d.node(720, y, 200, 64, None, lines=ex, kind="store", line_size=11)
        d.arrow([(a.r, y + 32), (b.x, y + 32)])
        d.arrow([(b.r, y + 32), (c.x, y + 32)], kind="soft")
    d.text(40, 470, "Exam pattern: name the property → explain it in one line → give the mechanism → give a concrete example.",
           size=11, color=C["accent"], italic=True)
    return d


def build_release_run():
    d = D("3a-build-release-run", "Build once, configure per environment",
          "One immutable image is combined with each environment's config to make separate dev, test and prod releases.",
          w=960, h=420, eyebrow="Data flow")
    code = d.node(40, 160, 120, 64, "Source code", "commit a1b2c3", kind="input")
    bld = d.node(232, 152, 156, 80, "Build", "image :a1b2c3", tag="ONCE", kind="focal")
    rels = []
    for i, env in enumerate(["dev", "test", "prod"]):
        rels.append(d.node(464, 72 + i * 88, 196, 64, f"Release · {env}", f"image + {env} config"))
    cfg = d.node(744, 144, 176, 96, "Config", tag="PER ENV", kind="store", align="left",
                 lines=["dev: DB=localhost", "test: DB=test-db", "prod: DB=prod-db"])
    d.arrow([(code.r, 192), (bld.x, 192)])
    d.label_h(code.r, bld.x, 192, "BUILD")
    d.arrow([(bld.r, 176), (424, 176), (424, 104), (464, 104)], kind="accent")
    d.arrow([(bld.r, 192), (464, 192)], kind="accent")
    d.arrow([(bld.r, 208), (424, 208), (424, 280), (464, 280)], kind="accent")
    d.arrow([(cfg.x, 168), (704, 168), (704, 104), (660, 104)])
    d.arrow([(cfg.x, 192), (660, 192)])
    d.arrow([(cfg.x, 216), (704, 216), (704, 280), (660, 280)])
    d.text(40, 348, "Build = code → immutable artifact · Release = artifact + environment config · Run = start the release.",
           size=11, color=C["ink"], weight=600)
    d.text(40, 368, "The same image goes everywhere (dev/prod parity). Changing config never needs a rebuild (15-factor III and V).",
           size=11, color=C["muted"])
    d.legend([("focal", "Immutable artifact"), ("store", "External config"), ("accent", "Same image reused")], y=380)
    return d


def precedence():
    d = D("3b-spring-config-precedence", "Spring Boot property precedence: who wins?",
          "Six property sources stacked by priority, with an example showing the environment variable overriding the files below it.",
          w=960, h=460, eyebrow="Layer stack")
    rows = [("Command-line args", "--atu.greeting=…", "not set", "none"),
            ("JVM system properties", "-Datu.greeting=…", "not set", "none"),
            ("OS environment variables", "ATU_GREETING=…", "Hi from ENV", "win"),
            ("Profile file", "application-prod.yml", "Hi prod", "lose"),
            ("Default file", "application.yml", "Hello", "lose"),
            ("Defaults in code", "@ConfigurationProperties", "Hello world", "lose")]
    d.eyebrow_txt(200, 52, "property source (high → low)")
    d.eyebrow_txt(600, 52, "example: value of atu.greeting")
    for i, (n, s, v, st) in enumerate(rows):
        y = 64 + i * 56
        d.node(200, y, 360, 48, n, s, kind="focal" if st == "win" else "backend")
        if st == "none":
            d.node(600, y, 320, 48, "(not set)", kind="optional", name_size=11)
        elif st == "win":
            d.node(600, y, 320, 48, f'"{v}"', "effective value ✓", kind="focal")
        else:
            d.node(600, y, 320, 48, f'"{v}"', "overridden by ENV", kind="store", name_size=12)
    d.arrow([(140, 384), (140, 72)], kind="accent")
    d.text(124, 84, "WINS", size=9, color=C["accent"], anchor="end", family=MONO, track=0.14, weight=500)
    d.text(124, 380, "LOSES", size=9, color=C["soft"], anchor="end", family=MONO, track=0.14, weight=500)
    d.text(40, 412, "Relaxed binding: ATU_GREETING → atu.greeting. Profiles add on top of the default file (--spring.profiles.active=prod).",
           size=11, color=C["muted"], italic=True)
    d.text(40, 432, "Use env vars for secrets and infrastructure details; use profile files for structured app settings.",
           size=11, color=C["muted"], italic=True)
    return d


def config_server():
    d = D("3c-config-server", "Centralised configuration with Spring Cloud Config Server",
          "Config files live in Git, the Config Server serves them over HTTP per application and profile, and services fetch them at startup or on refresh.",
          w=960, h=480, eyebrow="Architecture")
    ops = d.node(40, 72, 136, 64, "Dev / Ops", "edits YAML", kind="input")
    git = d.node(256, 72, 184, 64, "Git config-repo", "catalog-service-prod.yml", kind="store", sub_size=9)
    srv = d.node(256, 216, 184, 88, "Config Server", "GET /{app}/{profile}", tag=":8888", kind="focal", sub_size=9.5)
    svcs = [d.node(584, 160 + i * 72, 200, 56, n, s) for i, (n, s) in
            enumerate([("catalog-service", "@RefreshScope"), ("order-service", "spring.config.import"),
                       ("payment-service", "fail-fast + retry")])]
    d.arrow([(ops.r, 104), (git.x, 104)])
    d.label_h(ops.r, git.x, 104, "COMMIT + PR")
    d.arrow([(348, git.b), (348, srv.y)])
    d.label_v(348, git.b, srv.y, "CLONE / PULL")
    d.arrow([(srv.r, 238), (504, 238), (504, 188), (584, 188)], kind="accent")
    d.arrow([(srv.r, 260), (584, 260)], kind="accent")
    d.arrow([(srv.r, 282), (504, 282), (504, 332), (584, 332)], kind="accent")
    d.label(546, 246, "HTTP GET")
    d.arrow([(108, ops.b), (108, 396), (684, 396), (684, 360)], dashed=True)
    d.label_h(108, 684, 396, "POST /REFRESH")
    d.text(40, 436, "Benefits: one edit reaches every service · Git history = audit + rollback · PR review · secrets handled in one place.",
           size=11, color=C["ink"])
    d.text(40, 456, "Risk: single point of failure → run several instances, client retry with backoff, optional: fallback, fail-fast.",
           size=11, color=C["muted"])
    return d


if __name__ == "__main__":
    for fn in [timeline, service_models, resilience, three_ps, properties, build_release_run, precedence, config_server]:
        print(fn().save(OUT))
