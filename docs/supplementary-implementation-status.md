# Ahmed Salama | Supplementary implementation status

31 December 2026. Local build in the course folder. Nothing was committed, pushed or published.

## Coverage of the 40 syllabus requirements

| | Before | After |
|---|---:|---:|
| Requirements with a lesson, practice, assessment question and notebook | Not mapped | 40 of 40 |
| Dedicated lessons on while, break, continue, nested loops, scope, LEGB, exceptions, files, testing | 0 | 40 |
| Exam questions beyond the original quizzes | 0 | 200 |
| Mock examinations | 0 | 3 |

Before this work, the course already taught variables, strings, conditions, collections, functions, recursion and classes. While loops, scope, exceptions, files and testing appeared briefly in the session texts, single examples and trace viewers. See [the coverage table](university-syllabus-coverage.md) for each requirement.

## Delivered

| Item | Count |
|---|---:|
| Supplementary lessons: loops 8, scope 9, exceptions 11, files 10, testing and tracing 2 | 40 |
| Practice exercises: loops 25, scope 20, exceptions 25, files 20 | 90 |
| Question bank: predict 40, find errors 30, fix 30, complete 30, functions 25, problems 25, objects 10, files and exceptions 10 | 200 |
| Difficulty: foundational 60, intermediate 90, challenging 50 | 200 |
| Mock papers: 60, 90 and 120 minutes, with 50, 75 and 100 marks | 3 |
| Questions in the mock papers, none taken from the bank | 89 |
| Structured questions in the style of university papers, with 50 parts | 16 |
| Exception reference entries with a challenge | 15 |
| Student notebooks and solution notebooks | 22 + 22 |
| Python file downloads | 44 |

Tools: Python Code Tracer, loop execution table, loop comparison, namespace diagram, LEGB search, exception flowchart, file laboratory, readiness dashboard and syllabus checklist. Both projects gained a validation loop, a counter in an enclosing scope and four tests each.

## Checks passed on this computer

- `supplement.py` ran every example, solution and broken program. It stops when a stated result is wrong.
- 92 of 92 notebooks ran in clean Python 3.11 kernels. Recorded results in the new solution notebooks were compared with the real output.
- 9 of 9 unit tests, the tracing and marking tests, the project tests, the content validator and the formatting check.
- 21 of 21 browser tests on the GitHub Pages path and 21 of 21 on the future root domain, with Microsoft Edge. They include the five tests that existed before.
- The model answers for all three mock papers received full marks from the browser marking engine.
- Timer, refresh, flags, automatic submission, printing layout, progress export and import, and all 66 supplementary downloads were tested.

## Decisions

- The level and format were compared with eight published papers. See [the comparison](exam-benchmark.md). The structured questions were added as a result.
- Difficulty of the 200 bank questions was assigned by ranking questions on program size and structure, then cutting at 30%, 45% and 25%. It has not been calibrated with students.
- Common mistakes are written for each question, except in the 60 error questions and the 90 practice exercises. Those use a note based on the type of error or a general reminder.
- "Variables and assignment" and "Debugging" have two bank questions each, the fewest of any topic.
- A readiness level appears after 20 different questions from at least four areas.
- Testing and tracing were added as a short fifth module, because requirements 29 and 30 had no module of their own.

## Remaining limitations

- Colab links, the hosted website and GitHub Actions are unverified until the repository is published.
- Browser tests ran in Edge only, not in Firefox or Safari.
- Written explanations are not marked automatically. The results page gives guidance for marking by hand.
- Answers are included in the website files, so the mock papers are for practice and not for graded exams.
- The tracer stops at 600 steps and does not support threads, async code, network access or installed packages. The full list is on the tracer page.
- The first Python run in a browser downloads about 14 MB and takes a few seconds.
- An instructor has not yet reviewed wording, difficulty and timing.

## Added on 1 January 2027

- Python data types: 3 lessons, 12 exercises, 1 notebook pair.
- Data structures, the next step: 4 lessons on stacks, queues, searching and sorting, and Big-O, 16 exercises, 2 notebook pairs.
- Go further: 10 short lessons from beginner to intermediate, 30 exercises, 10 notebook pairs. The topics were chosen with Fluent Python, 2nd edition, by Luciano Ramalho in mind. The text, examples and exercises are original, and the book is listed as recommended reading.
- The course now has 57 supplementary lessons, 148 practice exercises and 70 supplementary notebooks.
- Your Python toolkit: 10 lessons on installing Python, the command line, IDEs, the standard library, pip, virtual environments, useful packages, setup problems, Git and clean code. 30 exercises, 4 notebook pairs and a printable command sheet. The Windows and Git commands were run on Windows 11, and the package examples in a separate environment. The Mac commands follow the official documentation and were not run on a Mac.
- New totals: 67 supplementary lessons, 178 practice exercises and 78 supplementary notebooks.
- The 19 chapter notebooks were expanded from about 500 to about 1,900 words each (chapter 19 is shorter). They now hold the book text from the website, a plain-language opening, new worked examples and 93 new exercises. Each has a full version with solutions and a blank version with automatic checks. A comparison with the notebooks of Think Python found no shared run of eight words.
- Two older faults were corrected: the doctest example in section 7.7, and the unstable output order of exercise E064.
- The course is published at https://python.ahmedsalama.co/. The site retries interrupted downloads and then shows a reload button. The README is now a short introduction, and the technical notes are in development.md.
