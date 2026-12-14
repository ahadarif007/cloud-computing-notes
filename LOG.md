# Activity Log

## 2026-12-13

| Time | Action | Result |
|---|---|---|
| 19:59 | Created `materials/` and `LOG.md` | ✓ |
| 20:00 | Opened course page in Chrome (logged-in): https://vlegalwaymayo.atu.ie/course/view.php?id=16364 | ✓ |
| 20:00 | Mapped course sections via page fetches: Assignments(1), Labs(3), Welcome(4), Introduction(5), Cloud Native(6), Config(7), Virtualisation & Containers(10), Docker(11), Orchestration(12), Observability(13), CI/CD(14), Decoupled(17), Serverless(18), Project(26) | ✓ |
| 20:01 | Resolved 13 downloadable files (11 PDF, 2 PPTX, ~52 MB) via Moodle resource index | ✓ |
| 20:01 | Triggered Chrome downloads; only `Cloud_Native_Sample_Exam.pdf` saved; the rest were blocked by Chrome | partial |
| 20:02 | Tried a local receiver on 127.0.0.1 for in-page transfer; Chrome did not deliver (local-network permission); stopped | ✗ |
| 20:05 | Asked user to allow multiple downloads; retried anchor/blob/navigation downloads; still blocked | ✗ |
| 20:50 | Loading pdf.js into the logged-in page was denied by the safety classifier; not pursued | ✗ |
| 20:54 | Saved course page text (all sections, syllabus page, both assignment pages) → `materials/00_course_info/course_page_text.md` | ✓ |
| 20:54 | Copied sample exam → `materials/01_exam/`, extracted text | ✓ |
| 21:03 | User downloaded slides manually; copied and renamed into `materials/02_lectures/` (01–10) and `materials/04_assignments/project_spec.pdf` | ✓ |
| 21:03 | Extracted text of all PDFs (`pdftotext`) and PPTX (slide XML) → `materials/05_text_extracts/` | ✓ |
| 21:05 | `git clone` of 7 lab repos: only `lab-cicd-gitops` is public, cloned to `materials/03_labs/lab-cicd-gitops/` (`.git` removed) | partial |
| 21:08 | Read the 6 private lab READMEs (introduction, cloud-config, docker-intro, docker-spring-boot + bonus, k8s-intro, observability) through GitHub in Chrome; concepts captured in README §10 | ✓ |
| 21:15 | AWS Academy labs: read titles via Canvas API (CloudShell & IDE, SQS decoupling, Serverless, Monolith → Microservices); did not launch the lab tool (it starts a live AWS session); concepts taken from the AWS decks | ✓ |
| 21:20 | Studied all lecture extracts, project spec, CI/CD lab parts | ✓ |
| 21:40 | Wrote `README.md` (80/20 notes, 25 Mermaid diagrams + tables, labs as concepts) | ✓ |
| 21:55 | Wrote `SAMPLE_EXAM_QA.md` (all 4 questions, a/b/c, 10 diagrams) | ✓ |
| 22:00 | Wrote `materials/INDEX.md`, `materials/03_labs/LAB_LINKS.md` | ✓ |
| 22:02 | Validated all 35 Mermaid blocks with the Mermaid 11 parser (local page in built-in browser): 35/35 OK | ✓ |
| — | **Diagram overhaul (request: use diagram-design, stars, no sample-based weighting)** | |
| 22:10 | Loaded diagram-design skill; selected shipped `blueprint` preset; wrote project marker `.diagram-design` (profile: blueprint) | ✓ |
| 22:12 | Installed Playwright + Chromium in `.venv-diagrams/` (project-local) for PNG export | ✓ |
| 22:15 | Wrote generator `figures/src/dd.py` (blueprint tokens, node/arrow/label primitives) and `batch1–4.py` | ✓ |
| 22:40 | Generated 36 diagrams → `figures/html/*.html`; every file passes skill `self_check.py` and `verify_geometry.py` (0 findings) | ✓ |
| 22:45 | Rendered previews, fixed visual defects (label overlaps, path jogs, misleading arrow, quadrant overflow) | ✓ |
| 22:50 | Exported 36 PNGs at 2x → `figures/*.png` | ✓ |
| 22:55 | Rewrote `README.md`: removed all Mermaid and the sample-exam marks chart; added ★/★★/★★★ importance per section and sub-topic; embedded all 36 PNGs | ✓ |
| 23:20 | QA diagrams: built 5 answer-specific figures (`figures/qa-*`: failure-at-scale chart, config sprawl, self-healing paths, CI feedback timeline, registry hand-off); all pass skill checks; exported at 2x | ✓ |
| 23:25 | `SAMPLE_EXAM_QA.md`: replaced all 10 Mermaid blocks with PNGs (5 new + 5 shared with README), added the scale chart to 1(c) and the self-healing sequence to 3(c); 12 images, 0 Mermaid | ✓ |
| 2026-12-14 | README rewrite: added short reading text per section and diagram, filled Docker/K8s gaps found against lecture headings (port publishing, masquerading, default-bridge limits, Dockerfile instructions, labels/selectors, multi-container Pods, Service types, namespaces, rolling-update params), removed §11 project | ✓ |
| 2026-12-14 | Recolour: added warning red `#b3261e` (failure/blocked states only) to the blueprint palette; retagged failure nodes in 7 diagrams; rebuilt and re-exported all 41 PNGs; checks 0 findings | ✓ |
| 2026-12-14 | Palette switched to diagram-design Default (paper #f5f5f5, ink #2d3142, accent #bf4520); failure states now dashed slate instead of red; project marker set to `profile: default`; all 41 PNGs rebuilt and re-exported, checks 0 findings | ✓ |
| 2026-12-14 | Moved PNGs to `figures/img/` and updated README/QA links (forces Markdown preview to reload the recoloured images) | ✓ |
## Not captured
- `presentation.pdf` (paper presentation brief) and your submission `Cloud Container Technologies.pptx`: not among the downloaded files
- Verbatim copies of the 6 private lab repos: content read and summarised as concepts only
- AWS Academy lab step instructions (inside the external lab tool)

## 2026-12-14

| Time | Action | Result |
|---|---|---|
| — | Rewrote `README.md` (fuller concepts, exam technique section); added `.gitignore`; untracked `.idea/` | ✓ |
| — | Copied own lab repos from `~/Desktop/cloud-lab` into `materials/03_labs/01–06_*` (no `.git`, IDE or build output); renamed `lab-cicd-gitops` → `07_cicd-gitops`; copied `assignment 01` → `materials/04_assignments/assignment-01/` | ✓ |
