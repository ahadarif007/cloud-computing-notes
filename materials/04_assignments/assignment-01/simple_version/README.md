# Cloud Container Technologies: A State-of-the-Art Review

**Simple 10-minute presentation plan. Deck: [Cloud_Container_Technologies_Simple.pptx](Cloud_Container_Technologies_Simple.pptx). Its slide text and speaker notes are generated from this file.**

**Paper:** C. Pahl, A. Brogi, J. Soldani and P. Jamshidi, "Cloud Container Technologies: A State-of-the-Art Review," *IEEE Transactions on Cloud Computing*, vol. 7, no. 3, pp. 677-692, Jul.-Sep. 2019. doi: [10.1109/TCC.2017.2702586](https://doi.org/10.1109/TCC.2017.2702586)

**Style:** same page structure as the main deck: green left rail on every page with the page number in it, pale title band, bold numbered titles and the same title page. Content stays simple: bullet points on white, with a table or figure only where it helps. No icons, logo or animation. One set of font sizes throughout: titles 26 pt, bullets 20 pt, sub-bullets, tables and references 17 pt, source lines 11 pt.

**Timing target:** a recorded rehearsal of 10:15-10:30, because the brief asks for 10-15 minutes. If it runs short, slow down and pause on slides 7, 8 and 11. Don't add content.

**Page numbers** in this plan are the journal's own (677-692).

## Run sheet

| # | Slide | Assignment section | Time | Ends at |
|---|---|---|---:|---:|
| 1 | Title | Introduction | 0:20 | 0:20 |
| 2 | Outline | Introduction | 0:15 | 0:35 |
| 3 | 1. Background and Context | Introduction: context | 1:00 | 1:35 |
| 4 | 2. Research Problem and Motivation | Problem & motivation | 0:45 | 2:20 |
| 5 | 3. Method: Systematic Mapping Study | Approach | 1:00 | 3:20 |
| 6 | 4. Classification Framework | Approach: key concepts | 0:50 | 4:10 |
| 7 | 5. Findings: Growth and Maturity | Findings | 1:00 | 5:10 |
| 8 | 6. Findings: Where Research Concentrated | Findings | 1:00 | 6:10 |
| 9 | 7. The Authors' Conclusions | Findings | 0:30 | 6:40 |
| 10 | 8. Critical Analysis: Strengths | Critical analysis | 0:30 | 7:10 |
| 11 | 9. Critical Analysis: Limitations | Critical analysis | 1:05 | 8:15 |
| 12 | 10. Relevance to Cloud Native Today | Critical analysis: relevance | 1:05 | 9:20 |
| 13 | 11. Future Work and Conclusion | Critical analysis: future work | 0:40 | 10:00 |
| 14 | References and Questions | Q&A | n/a | |

## How this covers the assessment criteria

| Criterion | Weight | Where it is addressed |
|---|---:|---|
| Content understanding | 30% | Slides 3-9: concepts, method, framework, results and the authors' conclusions |
| Technical communication | 20% | Slide 3 explains namespaces, cgroups, images and clusters in plain terms; slide 7 explains why experiments and evaluation research are counted separately |
| Engagement and Q&A | 20% | Q&A preparation below; slide 12 places the paper in the wider field |
| Presentation quality | 10% | One topic per slide, in the suggested order; three figures; timed to 10 minutes |
| Critical analysis | 20% | Slides 10-13 take about 3:20, about a third of the talk |

**Academic integrity:** the paper is cited on the title, references and data slides, and every figure is credited. Rewrite the scripts in your own words and keep only the critique you can defend, since your brief requires your own wording and analysis.

---

## Slide 1: Title (0:20)

**On slide**
- Cloud Container Technologies: A State-of-the-Art Review
- Claus Pahl, Antonio Brogi, Jacopo Soldani, Pooyan Jamshidi
- *IEEE Transactions on Cloud Computing*, vol. 7, no. 3, pp. 677-692, 2019
- Presented by Abdul Ahad

**Say**
> Hello, I'm Abdul Ahad. Today I'm presenting "Cloud Container Technologies: A State-of-the-Art Review" by Pahl, Brogi, Soldani and Jamshidi, from IEEE Transactions on Cloud Computing. It went online in 2017 and appeared in the 2019 volume.

---

## Slide 2: Outline (0:15)

**On slide**
- Background and context
- Research problem and motivation
- Method and classification framework
- Key findings
- Critical analysis: strengths, limitations, relevance
- Future work and conclusion

**Say**
> I'll start with the background and the problem. Then I'll cover the authors' method and their findings, give my critical analysis, and finish with what remains open.

---

## Slide 3: 1. Background and Context (1:00)

**On slide**
- Container: an isolated process sharing the host kernel
  - Namespaces limit what it can see; cgroups limit what it can use
- Image: read-only layers, with one writable layer on top
- Cluster: containers spread across many host nodes
- Orchestration: "constructing and continuously managing" those clusters (p. 678)
  - Covers availability, scaling and networking
- This is the foundation of cloud native platforms such as Kubernetes

**Figure:** Fig. 1, credited "Source: Pahl et al., Fig. 1, p. 678".

![Fig. 1: Container cluster architectures](../figures/fig01_cluster_architecture.png)

**Say**
> A container is an isolated process that shares the host's kernel. Namespaces limit what it can see, and cgroups limit what it can use. Because it shares the kernel, it's light. There's no hardware emulation, so overhead is low, but fewer operating systems are supported. The paper cites one study reporting about one twenty-ninth of a VM's RAM use.
>
> The image is made of read-only layers, with one writable layer on top. That's the right side of this figure. Real applications need many containers across many hosts, as on the left. Managing them is orchestration, which the authors define as constructing and continuously managing these clusters. This matters because it's the foundation of cloud native platforms like Kubernetes.

---

## Slide 4: 2. Research Problem and Motivation (0:45)

**On slide**
- Research was spread across several communities, using different terms
- Six related reviews existed, but mostly compared technologies
- No systematic map of the research itself, so maturity and gaps were hard to judge

| Research question | Asks |
|---|---|
| RQ1 Application | Why and how are containers used? |
| RQ2 Distribution | Where and when is the work published? |
| RQ3 Maturity | How mature is the field? |
| RQ4 Trends | What are the concerns and future agenda? |

*Source: Pahl et al., pp. 679-680, 691.*

**Say**
> By 2016, container research was growing quickly, but it was spread across the cloud, software engineering, distributed systems and operating systems communities, and they use different terms for the same ideas. The authors found six related reviews, and five of them are technology reviews. The sixth, S17, is organised around research coverage, but none covers the literature systematically. So it was hard to judge how mature the field was or where the gaps were. So the authors ask these four questions.

---

## Slide 5: 3. Method: Systematic Mapping Study (1:00)

**On slide**
- Mapping study: shows the structure of a broad, emerging field
- Searched 8 databases, plus Google Scholar for initial selection
- Period: 2007 (LXC) to the end of 2016
- Kept: peer-reviewed work where containers are a real contribution
- Removed: blogs, abstracts and passing mentions
- No filter on study type, to avoid biasing the map
- Keywords became a classification scheme, validated by 5 external experts
- Result: **46 studies**

*Source: Pahl et al., pp. 679-684.*

**Say**
> The authors chose a systematic mapping study. It describes the size and structure of a broad, emerging field, rather than answering one narrow question. They searched eight databases, and Google Scholar played the key role in initial selection, because indexing lagged. The period runs from 2007, when LXC emerged, to the end of 2016. They kept peer-reviewed work where containers are a real contribution, and removed blogs, abstracts and passing mentions. They deliberately didn't filter by study type. Keywords from the abstracts became a classification scheme, which five external experts validated. The final set is 46 studies. Remember the peer-reviewed filter, because I'll come back to it.

---

## Slide 6: 4. Classification Framework (0:50)

**On slide**
- Technology stack: virtualisation basics, containers, clusters
- Architecture: stage, concerns, cloud service model
- Management: construction, execution, quality
- Tools: technologies and container types
- Example, Borg [S21]: deployment, flexibility, PaaS and SaaS, solution, experiment

**Figure:** Fig. 3, large enough to read, credited "Source: Pahl et al., Fig. 3, p. 682". Check it on a projector before the talk.

![Fig. 3: Categories of cloud container orchestration concerns](../figures/fig03_concern_categories.png)

**Say**
> The paper's central analytical contribution is this framework. At the centre is the technology stack, from virtualisation basics up to cluster management. Around it are architecture, management services, and tools. The stack separates construction from management, for both containers and clusters, which mirrors the authors' definition of orchestration. Here's a real example from the paper's Table 4. Google's Borg paper is tagged at the deployment stage, with a flexibility concern, on PaaS and SaaS, as a solution tested by experiment. Each study was tagged like this on the dimensions that applied. Counting those tags produces the results.

---

## Slide 7: 5. Findings: Growth and Maturity (1:00)

**On slide**
- Growth: 23 of 46 studies are from 2015
- Venues: 74% at conferences or workshops
- 67% of contribution tags are solution proposals
- Only 12% are evaluation or validation research
- 25 studies report an experiment; 19 of them are also solution proposals
- No mathematical proofs

**Figure:** Fig. 4, credited "Source: Pahl et al., Fig. 4, p. 686".

![Fig. 4: Study distribution by year](../figures/fig04_by_year.png)

*Percentages are shares of tags, because a study can carry more than one. The 25 and 19 are my counts from Table 4.*

**Say**
> These results describe the literature, not system performance. Research grew fast: half the studies, 23 of 46, are from 2015. The authors say the drop in 2016 probably reflects incomplete indexing. Three quarters of the work appeared at conferences and workshops, which fits a fast-moving field.
>
> But validation lagged. 67 percent of contribution tags are solution proposals, and only 12 percent are evaluation or validation. Yet 25 studies report an experiment. That isn't a contradiction. Contribution type is what a study contributes, and evaluation method is how it's tested. 19 of those 25 are also solution proposals, so experiments mostly tested proposed systems. No study offers a mathematical proof. The authors' verdict is a field still in a formative stage.

---

## Slide 8: 6. Findings: Where Research Concentrated (1:00)

**On slide**

| Area | More studied | Less studied |
|---|---|---|
| Lifecycle stage | Deployment: 43 studies | DevOps: 3 studies |
| Container type | Containers: 25 studies | Cluster managers: 9 studies |
| Technology | Docker: 40% of tags | Kubernetes: 9% of tags |
| Quality terms | Performance: 23 studies | Security: 7; compliance: 1 |
| Quality category | Monitorable: about 80% of tags | Non-monitorable or testable: about 20% |

- Studies can carry several tags, so these counts don't add up to one 100% total
- Main motivation: easier deployment at scale
- Delivery model tags: IaaS 52%, PaaS 43%, SaaS 5%

*Source: Pahl et al., pp. 688-689, Figs. 9, 14, 15 and 19, Table 4. Each term is counted at most once per study (p. 687, note 2).*

**Say**
> This table shows how concentrated the research was. 43 of the 46 studies are tagged deployment, which matches the main motivation, but only 3 are tagged DevOps. 25 studies are about containers, against 9 for cluster managers. Docker takes 40 percent of technology tags, and Kubernetes just 9, and the authors note that cluster work really began in mid-2015. For quality, performance appears in 23 studies, security in 7 and compliance in 1. About 80 percent of quality tags are monitorable. The authors link that to the many experimental systems studies. I'd add that it may also favour what's easier to measure. Many studies also compare containers with VMs, which helps explain why IaaS is the largest delivery model.

---

## Slide 9: 7. The Authors' Conclusions (0:30)

**On slide**
- "Demonstrated" (their word, p. 691): resource efficiency and flexibility
- Lacking: proven technology, such as failure management
- Direction: container middleware, DevOps integration, edge computing

**Say**
> The authors draw three conclusions. They say resource efficiency and flexibility have been demonstrated. They say proven technology is still lacking, for example in failure management. And they expect the field to move towards container middleware, DevOps integration and edge computing. They also call for more evaluation, and for looking beyond monitorable qualities. So can a mapping study support those judgements?

---

## Slide 10: 8. Critical Analysis: Strengths (0:30)

**On slide**
- Search string, databases and criteria are documented
- Framework was validated by 5 external experts
- Extracted data was published online
- Threats to validity are discussed step by step
- Reusable: a new study can be classified with the same framework

**Say**
> The paper does several things well. The search string, databases and criteria are documented. Five external experts validated the framework. The extracted data was published online, and threats to validity are discussed openly, including how hard industry sources are to retrieve systematically. Most usefully, the framework is reusable, because you could classify a new study with it today.

---

## Slide 11: 9. Critical Analysis: Limitations (1:05)

**On slide**
- Limited selection traceability
  - No counts between the initial search and the final 46; no inter-rater measure
- Peer-reviewed-only selection in an industry-led field
  - Kubernetes at 9% shows academic attention, not adoption
- Frequency doesn't establish evidence strength
  - Counts can't show consensus, rigour or effectiveness; evaluation scale isn't recorded
- Some numbers don't reconcile
  - Quality split: 56/8/6 in the text, 78/12/9 in the table (p. 688)

*My own analysis. Evidence: Pahl et al., pp. 680, 682, 688, 690.*

**Say**
> I identify three main limitations. First, selection is hard to trace. The paper goes from "a high number of irrelevant studies" to 46, with no numbers in between and no inter-rater measure, and Google Scholar's results change over time. So a second team couldn't check it.
>
> Second, selection is peer-reviewed only, yet the authors themselves say innovation emerges from industrial practice. They add some blogs to the discussion, but those sit outside the protocol. So Kubernetes at 9 percent shows academic attention, not adoption.
>
> Third, frequency doesn't establish evidence strength. The paper says higher counts indicate stronger concern "and/or stronger consensus", but counts can't show that. Evaluation scale isn't recorded either, so the maturity judgement is plausible, but the data doesn't directly test it. Some counts also don't reconcile, as shown here.

---

## Slide 12: 10. Relevance to Cloud Native Today (1:05)

**On slide**

| What the paper said | What happened next | What it means today |
|---|---|---|
| Kubernetes and Mesos may drive cluster research | Kubernetes: first CNCF graduated project, 2018. Mesos: retired, 2025 | Right about orchestration |
| Docker is becoming the reference tool | Kubernetes removed its built-in Docker support, 2022. Docker-built images still work | Docker is less central |
| Isolation of containers vs. VMs is not settled | 2019 runc bug: root in a container could gain root on the host. AWS built tiny VMs (Firecracker) | Still an open question |
| Security mainly means keeping containers isolated | Trust in images and dependencies (the software supply chain) became a major concern | The paper missed this |

*My own analysis. Sources: CNCF 2018; Apache Attic 2025; Kubernetes 2022; CVE Program 2019; AWS 2018.*

**Say**
> Looking back from 2026, this is my own analysis, in four points.
>
> First, orchestration. The authors expected Kubernetes and Mesos could drive cluster research. Kubernetes became the Cloud Native Computing Foundation's first graduated project in 2018, and Mesos was retired in 2025. That shows which project lasted, not how much research followed.
>
> Second, Docker. In 2022 Kubernetes removed its built-in Docker support, but Docker-built images still work. So Docker matters, but it's less central.
>
> Third, isolation. A 2019 runc bug let an attacker with root in a container gain root on the host, and AWS built Firecracker, a very small VM, for stronger isolation. So this is still open.
>
> Fourth, the paper never mentions the software supply chain: whether we can trust the images and dependencies we pull in. That's now a major concern.

---

## Slide 13: 11. Future Work and Conclusion (0:40)

**On slide**
- How has the map changed since 2016?
  - Multivocal review: peer-reviewed plus assessed industry evidence
- How strong is the evidence?
  - Record evaluation scale and independence
- How do we measure portability, resilience and supply chain integrity directly?
- **Conclusion: a useful map of what researchers studied, not proof of what works**

**Say**
> Three questions remain open. How has the map changed since 2016? A multivocal literature review could answer that, by combining peer-reviewed studies with carefully assessed industry evidence. How strong is the evidence? An update should record evaluation scale and independence. And how do we directly measure portability, resilience and supply chain integrity? My conclusion is that this paper is a useful map of what researchers studied, not proof of what works in practice. Thank you.

---

## Slide 14: References and Questions (shown during Q&A)

**On slide**

1. C. Pahl, A. Brogi, J. Soldani and P. Jamshidi, "Cloud Container Technologies: A State-of-the-Art Review," *IEEE Trans. Cloud Comput.*, vol. 7, no. 3, pp. 677-692, 2019. doi: 10.1109/TCC.2017.2702586
2. CNCF, ["Kubernetes as First Graduated Project,"](https://www.cncf.io/announcements/2018/03/06/cloud-native-computing-foundation-announces-kubernetes-first-graduated-project/) 2018
3. Apache Attic, ["Apache Mesos,"](https://attic.apache.org/projects/mesos.html) retired 2025
4. Kubernetes, ["Upcoming Changes in Kubernetes 1.24,"](https://v1-34.docs.kubernetes.io/blog/2022/04/07/upcoming-changes-in-kubernetes-1-24/) 2022
5. CVE Program, ["CVE-2019-5736,"](https://www.cve.org/CVERecord?id=CVE-2019-5736) 2019
6. AWS, ["Firecracker,"](https://aws.amazon.com/blogs/opensource/firecracker-open-source-secure-fast-microvm-serverless/) 2018

Questions?

---

# Q&A preparation (not presented)

**Why a mapping study and not a systematic literature review?**
The authors wanted to describe the structure of a broad, emerging field, not answer one narrow effectiveness question (p. 679). The trade-off is that a map shows what was studied, not whether the results are true.

**How can experiments be 52% if evaluation research is only 12%?**
They're separate classifications. Contribution type asks what a study contributes, and evaluation method asks how it was tested. In Table 4, 25 of 46 studies report an experiment, and 19 of those are also solution proposals.

**Did those 19 studies test their own solutions?**
Probably, but the paper doesn't record who ran each evaluation, so I can't claim that as a finding.

**Why is it 12% if 7 of the 46 studies are evaluation or validation?**
Fig. 7 reports shares of tags, not studies, and some studies carry two tags. Table 4 has 52 tags, and 7 of them are evaluation or validation, which is 13.5%. So Fig. 7 and Table 4 appear to differ by about one tag.

**Are containers as secure as VMs?**
They provide different isolation boundaries. Containers normally share a host kernel, while VMs add a hypervisor and separate guest kernels, which generally gives a stronger boundary for hostile multi-tenant workloads. Actual security depends on configuration, privileges and the threat model.

**Why stress PaaS when IaaS is the largest category, at 52%?**
The authors want to understand PaaS as container-based middleware, but many studies compare containers with VMs, which is an infrastructure question (p. 689).

**Which limitation matters most, and what would you change?**
The peer-reviewed-only scope, because the authors themselves say innovation comes from industry. I'd run a multivocal review with quality criteria for grey literature, and record study scale.

**Is the field still immature today?**
It depends which maturity you mean. Adoption and operations have clearly matured, while security is still evolving. Research evidence is the open one, and only a new mapping study could show whether it has changed.

More answers and the full list of inconsistencies in the paper are in [the main README](../README.md).
