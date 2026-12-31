# Ahmed Salama | Local verification

31 December 2026. Local review build on main in the course checkout. The requested GitHub remote had no commits or published main branch when cloned. No push, GitHub settings change, DNS change or public deployment was performed.

## Textbook reader revision

The homepage now uses continuous chapters, a persistent book outline, a section outline and a mobile table of contents. A separate Dashboard keeps the guided materials. The book adds original explanations, a reader-only section for 2.8. Comments, two project chapters with eight worked sections each, 280 locally executed Python examples with output, and a searchable index covering all 127 distinct call names. The index includes methods, constructors and course-defined helpers. Short names that recur in different scopes share an index entry. The original snapshot remains unchanged. The reader does not reproduce the source book verbatim. Source attribution is on a separate page and in the external reference tools.

## Delivered inventory

| Resource | Count |
|---|---:|
| Guided sessions / hours | 8 / 16 |
| Session exercise counts | 15, 15, 20, 15, 15, 15, 15, 10 |
| Coding exercises | 120 |
| Beginner / intermediate / challenging | 60 / 42 / 18 |
| Debugging challenges | 30 |
| Python trace viewers / optional modules | 20 / 12 |
| Reading records / subordinate headings | 22 / 305 |
| Unique local entries / author Colab links | 327 / 38 |
| Worked / blank / session / project notebooks | 19 / 19 / 8 / 2 |
| ZIPs / PDFs | 19 / 5 |
| Diagnostic / eight quizzes / midpoint / final | 15 / 120 / 20 / 30 questions |
| Practical tasks linked from midpoint / final | 3 coding and 2 debugging / 5 coding and 3 debugging |

The question sets use output prediction and reuse examples from the exercise bank. Practical work and project grades are self-reported. No confidential exam bank is delivered. The local instructor schedule is in .private/instructor.md and excluded from Git and dist.

## Local checks passed

- Node 24, TypeScript build, Prettier check, Vitest ordered content test and npm audit with zero reported vulnerabilities after removing the separate design renderer from the course.
- python validate.py verified the snapshot, map, cell links, notebook format and cleared outputs. All 48 notebooks completed in independent Python 3 kernels. The kernel runner emitted Windows permission and local TCP warnings. No results were saved into student notebooks.
- python tests/snippets.py executed the reading code, session demonstrations, starters, solutions, 30 expected failures or incorrect results and repairs, trace sources and optional examples. The trace snapshots use Python frame events at generation time. The browser tests exercise representative code rather than running every sample in WebAssembly.
- ZIP integrity passed for 19 archives. Both CLI solutions passed unit and terminal acceptance tests in temporary extractions. Both intentionally broken packages failed assertions as expected. Starters and milestone entry points ran. Five PDFs were downloaded and checked for PDF signatures. PDF layout has not been visually audited page by page.
- Playwright passed 5 of 5 tests at the nested project URL and 5 of 5 on the future root URL, locally using Edge on Windows. Checked widths 390, 768, 1024, 1366, 1440 and 1920, keyboard focus, reduced motion preference, theme persistence, mobile code editing, queued input, termination, errors, 30-second cutoff and recovery, offline fetch rejection, absence of document and localStorage in the worker, quiz result and retake, draft recovery, export, reset, invalid import and restore. All 24 course downloads and 48 lab downloads were requested. Browser tests are functional checks, not a security audit or assistive technology certification.
- The reader test opened the preface, all 19 chapters and both project chapters, searched for divmod, refreshed a section, exercised both final project examples with the clipboard and worker, and navigated through mobile drawers. Other routes entered include home, curriculum, sessions/01 with refresh, playground, projects and both project workspaces, search, progress, homework, visuals and visuals/20, optional and optional/12, reading/01-02 and reading/19-00, notebooks, debugging/D02, exercises and exercises/E120, glossary, downloads, assessments and all eleven assessment routes. The ordered map validates all reading links. Individual manual walkthroughs of all lessons and reading pages remain a teaching review item.
- Hallmark app review in-thread and rendered sweep recorded zero failures. The two waivers cover wrapped chapter/project titles and spacing in the collapsed editor disclosure. Shared field surfaces retained for brand consistency. Foreground and accent token checks in both themes gave a minimum 6.22:1. Screenshots were inspected at mobile and desktop sizes. The required byline and full lead follow the course brief.
- Both Vite bases were built and served with canonical URLs, sitemap, local fonts and on-demand Python. Vite warns about the main JS bundle size, roughly 1.2 MB before compression. Python assets are fetched separately on first run.

## Release review

Firecrawl retrieved 19 chapter pages. The independent live anchor comparison in live.json matched 21 of 22 pages. The live [chapter 2](https://allendowney.github.io/ThinkPython/chap02.html#comments) includes 2.8. Comments. The supplied snapshot skips that heading. The course preserves the supplied numbering and covers comments in Session 1. Rerun python compare.py before releasing updates.

All 38 original author Colab page addresses responded to HTTP GET with 200. This checks page access only. Ahmed’s GitHub-based lab URLs need public main files before they can be tested. Download and upload is available now. No authenticated Colab session, hosted GitHub Actions run, hosted Pages load or custom-domain test has occurred. The instructor should review difficulty, timing and exercise wording before a live class. Follow [publication steps](../README.md).

## University supplement

The exam preparation area, supplementary lessons and their notebooks were added after the checks above. Their inventory and test results are in [the supplementary status](supplementary-implementation-status.md).
