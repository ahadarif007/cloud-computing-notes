# Cloud Container Technologies: A State-of-the-Art Review

**10-minute presentation plan, version 4 (template look, data-backed slides)**

**Deck:** [Cloud_Container_Technologies_Presentation.pptx](Cloud_Container_Technologies_Presentation.pptx). Its titles and speaker notes are generated from this file.

**Paper:** C. Pahl, A. Brogi, J. Soldani and P. Jamshidi, "Cloud Container Technologies: A State-of-the-Art Review," *IEEE Transactions on Cloud Computing*, vol. 7, no. 3, pp. 677-692, Jul.-Sep. 2019. Published online May 2017. doi: [10.1109/TCC.2017.2702586](https://doi.org/10.1109/TCC.2017.2702586)

**How to read this plan:** each slide lists its main data and a script. Page numbers are the journal's own (677-692).

**Timing target:** a recorded rehearsal of 10:15-10:30. The brief asks for 10-15 minutes, and people speed up under pressure, so finishing early is the bigger risk. Scripts are about 1,170 words: 9 minutes of speech at 130 words per minute, plus at least a minute of pauses, slide changes and pointing at data.

**If a rehearsal runs short, don't add content.** Slow down on the slide 6 classification explanation, pause after the main finding on slides 6, 7 and 9, and point at the data. Slide 9 is the most likely to overrun.

## Run sheet

| # | Slide title | Assignment section | Time | Ends at |
|---|---|---|---:|---:|
| 1 | Title | Introduction | 0:20 | 0:20 |
| 2 | 1. Containers Became an Orchestration Problem | Introduction: context | 0:55 | 1:15 |
| 3 | 2. No Systematic Map of the Research Existed | Problem & motivation | 0:40 | 1:55 |
| 4 | 3. Method: A Systematic Map of 46 Studies | Approach | 0:55 | 2:50 |
| 5 | 4. Framework: Four Concern Areas and What Was Counted | Approach | 0:50 | 3:40 |
| 6 | 5. Results: Research Grew Rapidly, but Validation Lagged | Findings (RQ2, RQ3) | 1:10 | 4:50 |
| 7 | 6. Results: Attention Was Highly Concentrated | Findings (RQ1) | 1:10 | 6:00 |
| 8 | 7. Results: What the Authors Conclude | Findings (RQ4) | 0:40 | 6:40 |
| 9 | 8. Critique: Documented Method, Limited Evidence Base | Critical analysis | 1:30 | 8:10 |
| 10 | 9. Relevance: What Aged Well and What Was Missed | Relevance | 1:10 | 9:20 |
| 11 | 10. Open Questions and Takeaway | Future work & close | 0:40 | 10:00 |
| 12 | References | Q&A | n/a | |
| 13-15 | Backup slides | Q&A only | n/a | |

---

## Slide 1: Title (0:20)

**On slide:** paper title, presenter, full citation, DOI.

**Say**
> Hello, I'm Abdul Ahad. I'm presenting "Cloud Container Technologies: A State-of-the-Art Review" by Pahl, Brogi, Soldani and Jamshidi, published online in 2017 in IEEE Transactions on Cloud Computing. It proposes no new system. It maps the research.

---

## Slide 2: 1. Containers Became an Orchestration Problem (0:55)

**On slide:** Fig. 1; what a container, image and cluster are; RAM 29.4 times smaller than a VM in one study [S1]; the authors' definition of orchestration.

**Say**
> A container packages part of an application with its binaries and libraries. On the right of this figure, namespaces and cgroups isolate it on a shared kernel, and the image is read-only layers with one writable layer on top. There's no hardware emulation, so overhead is low. One reviewed study reports about one twenty-ninth of a VM's RAM.
>
> On the left, that becomes a cluster. Services scale a group of containers across hosts, volumes keep data, and links connect containers. The authors define orchestration as constructing and continuously managing these clusters, including availability, scaling and networking. That's the foundation of cloud native computing.

---

## Slide 3: 2. No Systematic Map of the Research Existed (0:40)

**On slide:** table of the six related reviews and what each covers (p. 679); the communities involved; four research questions with their sub-questions (Table 1).

**Say**
> By 2016 this research was spread across cloud, software engineering, distributed systems and operating systems communities, which use different terms for the same concepts. The authors found six related reviews, shown here. Five are technology reviews, and only S17 is organised around research coverage. None covers the literature systematically, so maturity and gaps couldn't be judged from them. The authors therefore ask four questions: how containers are applied, where the work is published, how mature it is, and what the agenda is.

---

## Slide 4: 3. Method: A Systematic Map of 46 Studies (0:55)

**On slide:** approach, eight named databases plus Google Scholar, 2007-2016 window, inclusion and exclusion rules, 5 experts at 3 organisations in 3 countries, search string, classification dimensions.

**Say**
> The authors chose a systematic mapping study, which describes the structure of a broad, emerging field rather than answering one narrow question. They searched eight databases, and Google Scholar played the key role in initial selection, because indexing lagged. The window starts in 2007, with LXC, and runs to the end of 2016. They kept peer-reviewed work where containers are a real contribution, and excluded blogs, abstracts and papers that only mention containers in passing. They deliberately didn't filter by study type. Keywords from abstracts became a classification scheme, which five external experts validated. That left 46 studies. Keep the peer-reviewed filter in mind, because I'll return to it.

---

## Slide 5: 4. Framework: Four Concern Areas and What Was Counted (0:50)

**On slide:** the framework redrawn from Figs. 3 and 19 so every label is readable, with the count for each term, and the Borg study as a worked example.

**Say**
> This is the paper's central analytical contribution, redrawn from Figures 3 and 19 with the counts added. The middle is the technology stack, from virtualisation basics up to cluster management. Around it are architecture, management services and tools. Each number is how many studies carry that term. You can already see the pattern: the container layers have 33 each, but cluster construction has only 9. A real example: Google's Borg paper is tagged at the deployment stage, with a flexibility concern, on PaaS and SaaS, as a solution tested by experiment. Counting these tags produces all the results.

---

## Slide 6: 5. Results: Research Grew Rapidly, but Validation Lagged (1:10)

**On slide:** studies per year (1, 0, 0, 1, 2, 1, 1, 7, 23, 10); contribution and evaluation-method tags; publication format and community; 19 of 25 experiments sit in solution proposals, and 9 of 46 list no evaluation method (my counts from Table 4).

**Say**
> These results describe the literature, not system performance. The mapping results show fast growth: one study in 2007, then 23 of the 46 in 2015, after Docker appeared. The authors say the 2016 drop probably reflects incomplete indexing. Almost half the work is in cloud and big data venues, and 74 percent is at conferences or workshops.
>
> Validation lags: 67 percent of contribution tags are solution proposals, and only 12 percent are evaluation or validation. I say tags because a study can carry more than one.
>
> Yet experiments are common: 25 studies report one. That isn't a contradiction. Contribution type is what a study contributes, and evaluation method is how it's tested. 19 of those 25 are also solution proposals, so experiments mostly tested proposed systems. The table doesn't record who ran them, so this map can't measure independent validation.

---

## Slide 7: 6. Results: Attention Was Highly Concentrated (1:10)

**On slide:** lifecycle (deployment 43, requirements and design 17, migration 5, DevOps 3); motivation tags; container type (25, 9, 1); technology tags; 12 quality terms split by category; delivery model; isolation (14 studies); the consumer, provider and internal split (p. 689).

**Say**
> Attention was highly concentrated, in three ways. These are counts of studies, not shares of one distribution, because a study can carry several tags.
>
> First, the lifecycle. 43 of 46 studies are tagged deployment, which matches the top motivation. Only 3 are tagged DevOps. Looking back, that's striking.
>
> Second, scale. 25 studies are tagged as containers, against 9 for cluster managers. Docker takes 40 percent of technology tags, and Kubernetes just 9. The authors note that cluster work really began in mid-2015.
>
> Third, quality. Performance is tagged in 23 studies, resource use in 13, security in 7 and compliance in 1. About 80 percent of quality tags are monitorable. The authors attribute that to the many experimental systems studies. I'd add that it may also favour what's easier to observe and quantify.

---

## Slide 8: 7. Results: What the Authors Conclude (0:40)

**On slide:** what the authors say was demonstrated, what is lacking and where the field is heading, each with its evidence; their three stated needs (p. 690).

**Say**
> The authors draw three conclusions. They say better resource efficiency and flexibility have been demonstrated. They say proven technology is still lacking: for example failure management, where finding root causes needs better monitoring and log analysis. And they expect the field to move towards container middleware, with DevOps integration, edge computing and serverless next. They also name three needs: evaluate more, connect runtime work to development, and look beyond monitorable qualities. So can a mapping study support those judgements?

---

## Slide 9: 8. Critique: Documented Method, Limited Evidence Base (1:30)

**On slide:** strengths; three limitations, each with its evidence and consequence; four consistency checks I ran on the paper's numbers.

**Say**
> The paper's strengths are real. The authors document the process, search string and criteria, five external experts validated the framework, the extracted data was published, and threats to validity are discussed openly.
>
> I identify three limitations. First, limited selection traceability. The paper goes from "a high number of irrelevant studies" to 46 with no numbers in between. There's no inter-rater measure, and Google Scholar's results change over time, so a second team couldn't check the funnel.
>
> Second, peer-reviewed-only selection. The authors themselves say innovation emerges from industrial practice, and their blogs sit outside the protocol. So Kubernetes at 9 percent shows academic attention, not adoption.
>
> Third, frequency doesn't establish evidence strength. The paper says higher counts indicate stronger concern "and/or stronger consensus", but counts can't show consensus, rigour or effectiveness. Scale isn't recorded either, so the maturity judgement is plausible, but the extracted data doesn't directly test it. Some counts also don't reconcile, such as 56, 8 and 6 on page 688, against 78, 12 and 9 in the table beside it.

---

## Slide 10: 9. Relevance: What Aged Well and What Was Missed (1:10)

**On slide:** four rows: the paper's 2017 position with its data, the later development with dates, and an assessment. Rows cover Kubernetes and Mesos, Docker, isolation and security.

**Say**
> Looking back from 2026, and separating my analysis from the authors' claims, the framework remains recognisable, but four things stand out.
>
> First, the cluster shift. The authors expected Kubernetes and Mesos could do for cluster research what Docker did for containers. Kubernetes became the CNCF's first graduated project in 2018, and Mesos was retired in 2025. That shows which projects lasted, not how much research followed.
>
> Second, Docker's role narrowed: Kubernetes removed dockershim in 2022, though Docker-built images kept working.
>
> Third, isolation. The paper leaves the container and VM question open. Then a 2019 runc flaw let an attacker with root in a container overwrite the host's runc binary, and AWS introduced Firecracker to combine hardware-virtualisation boundaries with container-like agility.
>
> Fourth, an omission. Security in the paper means mainly runtime isolation. It never mentions the software supply chain.

---

## Slide 11: 10. Open Questions and Takeaway (0:40)

**On slide:** three open questions, each tied to a number from the paper; the authors' agenda; what an update should add; the takeaway.

**Say**
> Three questions remain open. How has the map changed since 2016? A multivocal literature review could answer that, combining peer-reviewed studies with carefully assessed industry evidence. How strong is the evidence? An update should record evaluation scale and independence, not just topics. And technically, how do we directly measure portability, resilience and supply chain integrity?
>
> My takeaway is simple. This paper is a useful map of what researchers studied, not proof of what works in practice. Thank you.

---

## Slide 12: References (shown during Q&A)

**Primary source**

C. Pahl, A. Brogi, J. Soldani and P. Jamshidi, "Cloud Container Technologies: A State-of-the-Art Review," *IEEE Trans. Cloud Comput.*, vol. 7, no. 3, pp. 677-692, 2019. doi: 10.1109/TCC.2017.2702586

**Later developments (not from the paper)**

- CNCF, ["Kubernetes as First Graduated Project,"](https://www.cncf.io/announcements/2018/03/06/cloud-native-computing-foundation-announces-kubernetes-first-graduated-project/) 2018
- Apache Attic, ["Apache Mesos,"](https://attic.apache.org/projects/mesos.html) retired 2025
- AWS, ["Firecracker,"](https://aws.amazon.com/blogs/opensource/firecracker-open-source-secure-fast-microvm-serverless/) 2018
- CVE Program, ["CVE-2019-5736,"](https://www.cve.org/CVERecord?id=CVE-2019-5736) 2019
- Kubernetes, ["Upcoming Changes in Kubernetes 1.24,"](https://v1-34.docs.kubernetes.io/blog/2022/04/07/upcoming-changes-in-kubernetes-1-24/) 2022
- CNCF, ["CNCF Archives the rkt Project,"](https://www.cncf.io/blog/2019/08/16/cncf-archives-the-rkt-project/) 2019

---

# Backup: not presented

## Backup slides (in the deck, shown only if asked)

- **Slide 13, term counts:** the paper's raw tables from pp. 687-688.
- **Slide 14, other retrospective points:** failure management, governance, and serverless and unikernels.
- **Slide 15, denominators:** the published percentage beside the Table 4 count for each key number.

## Q&A preparation

**How can experiments be 52% if evaluation research is only 12%?**
They're separate classifications. Contribution type asks what a study contributes; evaluation method asks how it was tested. S1, for example, is a solution proposal tested by experiment. In Table 4, 25 of 46 studies report an experiment, and 19 of those are also solution proposals.

**Why is it 12% if 7 of the 46 studies are evaluation or validation? That's 15%.**
Different denominators. Fig. 7 reports shares of contribution tags, not studies, and some studies carry two tags. Table 4 has 52 tags across the 46 studies, and 7 of them are evaluation or validation. That's 13.5%, slightly above the figure's 12%, because Fig. 7 and Table 4 appear to differ by one tag. The slide uses the published figure.

**Did those 19 studies test their own solutions?**
Probably, but the paper doesn't record who ran each evaluation, so I can't claim that as a finding. That's why slide 11 suggests recording independence in any update.

**Isn't "demonstrated" too strong, given your critique?**
It's the authors' own word (p. 691), so I report it as theirs. My critique is that the map's extracted data doesn't directly test that kind of claim. The support comes from individual primary studies, which the map counts but doesn't weigh.

**Why a mapping study and not a systematic literature review?**
The authors wanted to describe the size, structure and themes of a broad, emerging field, not answer one narrow effectiveness question (p. 679). The trade-off is that a map shows what was studied, not whether the results are true.

**What do PICO and the search string do here?**
PICO (Population, Intervention, Comparison, Outcome) structures the search. The authors only used the Population part in the string, and left out product names and outcome terms to avoid an incomplete search (p. 680).

**Are containers as secure as VMs?**
They provide different isolation boundaries. Containers normally share a host kernel, so a kernel-level compromise can affect several workloads. VMs add a hypervisor and separate guest kernels, which generally gives a stronger boundary for hostile multi-tenant workloads. Actual security depends on configuration, privileges, runtime controls and the threat model. CVE-2019-5736 shows that the runtime and host boundary can fail, not that containers are insecure in general.

**What's the difference between monitorable, non-monitorable and testable qualities?**
The paper lists examples without defining the terms (Table 3, p. 683), so this is my interpretation. Monitorable means observed during operation, like performance. Testable means assessed through planned tests, like scalability. Non-monitorable means inferred from several measurements or design evidence, like portability. The paper puts resilience in that last group, which is debatable, since fault injection can test it.

**What was the point about Google's Borg?**
[S21] reports that Borg has no first-class way to manage a multi-job service as one unit (p. 691). Kubernetes introduced higher-level declarative objects, but managing a complete multi-component application usually still needs extra tooling, such as Helm, Operators or GitOps controllers.

**Why does the paper stress PaaS when IaaS is the largest category?**
The authors want to understand PaaS as container-based middleware, but many studies compare containers with VMs, which is an infrastructure question (p. 689). My reading is that the framing reflects where the authors thought the field was going.

**Is the field still immature today?**
It depends which maturity you mean. Adoption and operations have clearly matured, while security is still evolving. Research evidence is the open one, and only a new mapping study could show whether it has changed.

**Which limitation matters most, and what would you change?**
The peer-reviewed-only scope, because the authors themselves say innovation comes from industry. I'd run a multivocal literature review with explicit quality criteria for grey literature, and I'd record study scale so the maturity claim could be tested.

**Does the lead author reviewing their own work matter?**
Three of the 46 studies are by Pahl (S6, S9, S44). That's normal in a small field, but the paper doesn't describe any safeguard, such as having someone else classify those studies.

## Inconsistencies found in the paper

Each was checked against the PDF. The first four rows matter most; slide 9 shows four checks at a glance.

| Issue | Evidence | Where used |
|---|---|---|
| Evaluation claim vs. data | p. 691 says "no large-scale empirical evaluations"; Fig. 8 shows 52% controlled experiments. Scale isn't recorded, so the map can't test it | Slide 9 |
| Isolation | p. 687 reports both "same level of isolation" and higher risk than VMs, unresolved | Slide 10 |
| Use cases vs. solutions | p. 691 says "higher number of use cases than technology solutions"; Fig. 7 shows 67% solution proposals. The authors may define these differently | Backup |
| Quality counts | p. 688 gives 56/8/6; the table on that page sums to 78/12/9. Both come to about 80% monitorable | Slide 9 |
| Figure vs. Table 4 | Solution tags: 67% in Fig. 7, 34 of 52 (65%) in Table 4. Deployment: 43 on p. 689, 42 in Table 4. Fig. 8 also doesn't quite match Table 4 | Backup |
| Review papers | p. 679 names six reviews, including S4. Table 4 labels S4 a solution, and lists seven pure reviews (S3, S5, S6, S9, S17, S19, S39) plus two mixed | Slide 9 |
| Studies with no evaluation | Table 4 lists no method for 9 of 46: S5, S6, S7, S9, S17, S26, S27, S29, S39 (5 are reviews) | Backup |
| Fig. 13 total | Labels add up to 95%, not 100% | Slide 9 |
| SLA terms | 35 in Fig. 19, 36 on p. 689 | Slide 5 footnote |
| Table 4 labelling | Last column is headed "Contribution type" but contains evaluation methods. S31 and S44 have no stack or management marks | Backup |
| Books | Named as a publication format (p. 684), but Fig. 6 has no book category | Backup |

## How the feedback was handled

### Round 3 (your request)

| Request | What changed |
|---|---|
| Copy the look of `sepsis/presentationShort` | Same teal rail, title band, panels, line icons, pink takeaway band, colours, Arial and numbered titles, rebuilt from the template's exact geometry |
| No ATU logo | No logo or ATU wording anywhere in the deck |
| Page number on every page | Field on every layout, including the title slide |
| No animation | No transitions or animations in the file |
| Slide 5 diagram unreadable | Redrawn as editable shapes with a count beside every term, adapted from Figs. 3 and 19 |
| Slides felt like empty words | Reread the paper; every results slide now carries the paper's actual tables and counts. Scripts rewritten to speak to them |

### Round 2

**Adopted**

| Feedback | Change made |
|---|---|
| Slide 7 counts vs. B1 percentages | Added the "not one 100% distribution" line and script sentence. B1 now shows the link directly: 43 of 68 stage tags is 63% |
| 12% vs. 7 of 46 | New Q&A answer |
| Slide 6 strip, Slide 5 callout, "every study gets tags" | Reworded |
| Slide 9 labels and strengths wording | Now parallel, and strengths no longer overstate the protocol |
| Slide 10 assessment, colours, opening | Reworded; project survival is no longer presented as research impact |
| Conclusion-led headlines | Adopted, with the changes below |
| Rehearsal target and advice | 10:15-10:30, and pause rather than add content |
| Visual guidance | Added to slides 2, 5, 6, 7 and 10 |

**Changed or rejected, with reasons**

| Feedback | Decision | Reason |
|---|---|---|
| "Independent validation lagged"; "independent validation remained limited" | **Rejected** | The same feedback correctly says the table doesn't record evaluator independence, so these claims overreach too. The headline says "validation lagged", and the script says independence can't be measured |
| Change "demonstrated" to "supported" (listed as essential); "the authors saw promise" | **Rejected** | The paper says "What has been demonstrated" (p. 691). Softening would misreport the authors. The stronger approach is to attribute the word to them, then question it on slide 9 |
| "Mature operational evidence remains limited" | **Changed** | The paper says proven *technologies* are lacking, which isn't the same as evidence. Kept the paper's meaning |
| "Made the field measurable" | **Changed** | Conflicts with the slide 9 point about frequency, so it now says "comparable", the paper's own aim |
| "The method is transparent" | **Changed** | Sits awkwardly beside "limited traceability", so it now says "documented" |
| Slide 7 headline omits scale | **Changed** | Added "single containers", so the headline covers all three rows |
| "Peer-reviewed-only evidence base" | **Changed** | "Selection" is more exact, since the authors do discuss some blogs outside the protocol |
| "Malicious container" overwrote the runc binary | **Refined** | The CVE record requires root inside the container, so the script says that |
| NVD as the runc source | **Changed** | Cited the official CVE record instead. The NVD page wouldn't load for checking, but the CVE record did |

### Round 1

**Adopted**

| Feedback | Change made |
|---|---|
| Too dense; merge slides | 12 speaking slides are now 11. Old slides 7 and 8 merged; authors' conclusions cut to a 25-second transition |
| One message per slide | Every slide now has a headline conclusion and at most three prominent numbers |
| Separate findings from interpretation | Scripts now signal "the mapping results show", "my interpretation", "looking back from 2026" |
| Soften overstated claims | "Selection can't be replicated", "research went where measurement was easy", "the VM came back" and "self-healing is standard" all reworded |
| Clarify denominators | Tags and studies are now distinguished on slides and in scripts |
| Slide 1 chronology, slide 3 "nobody", "technical contribution", "29.4 times smaller" | All fixed |
| Three retrospective rows, three limitations, three open questions | Done; the rest moved to backup slides |
| Q&A answers on security, quality categories, Borg, maturity | Rewritten along the suggested lines |
| Reference layout, on-slide credits, multivocal review | Added |

**Changed or rejected, with reasons**

| Feedback | Decision | Reason |
|---|---|---|
| Rehearse to 8:45-9:15 | **Rejected** | The brief says 10-15 minutes, so this would be under the minimum. Target is 10:00-10:45 |
| "23 mentions" isn't 23 studies | **Rejected** | Note 2 on p. 687 says at most one occurrence per study, so these are counts of studies. That also allows clearer numbers: 43 vs. 3 of 46 instead of 63% vs. 4% |
| Show performance vs. security and compliance under "measurable qualities" | **Changed** | Table 3 classes security and compliance as monitorable too, so the contrast wouldn't support the headline. Slide 7 uses the 80% monitorable share instead |
| Hypothetical Kubernetes scheduling example | **Changed** | Used a real row from Table 4 (S21, Borg), which can be checked |
| Add a sentence reconciling 52% and 12% | **Extended** | Table 4 shows 19 of the 25 studies with an experiment are solution proposals, which explains the gap and adds an original finding |
| Keep "reliable map" | **Changed** | "Reliable" conflicts with slide 9's critique of reproducibility, so it now says "useful map" |
| "Cluster orchestration would dominate" | **Changed** | The paper only says "a similar impact may be expected" (p. 692), so the row states that |
| Three methodological open questions | **Changed** | Kept one technical question, so future work isn't only about the review method |
| Recreate Fig. 3 | **Deferred** | It has large labels and few terms. Test it on a projector first |
| Rename RQ4 "Future direction"; reword the orchestration definition | **Rejected** | Kept the paper's own terms |
| Merge authors' conclusions with open questions | **Rejected** | The conclusions must come before the critique. The feedback's own final structure also keeps them apart |
| Replace "Kubernetes dropped Docker" | **Not needed** | The draft never said this, though the wording is careful on B2 anyway |

**One caveat on slide 10:** the paper's Kubernetes and Mesos point was about research impact, while the CNCF and Apache evidence is about industry adoption. If asked, say so directly: the evidence shows which technology lasted, not how much research followed it.
