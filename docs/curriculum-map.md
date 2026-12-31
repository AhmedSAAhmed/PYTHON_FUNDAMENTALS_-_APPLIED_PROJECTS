# Ahmed Salama | Curriculum map

The ordered companion snapshot lives in sources.json. The application imports the same chapter hierarchy used by the supplied standalone index, with a separate Vite entry point. The source anchors, chapter, session, cell ID and initial completion state are in public/map.json. Browser progress is a local overlay keyed by reading route. The preface and resource pages use a related session notebook. The 19 chapters use worked and blank lab pairs. All chapters keep separate outbound author links.

| Session | Demo / coding / review | Exercises | Class work | Independent work |
|---|---|---|---|---|
| 01 Foundations | 40 / 65 / 15 | E001–015 | Interpreter, terminal, numeric expressions, comparisons, tip and rate | Savings and boundaries |
| 02 Strings and decisions | 35 / 70 / 15 | E016–030 | Clean and validate guest registration | Grade boundaries |
| 03 Loops and sequences | 45 / 60 / 15 | E031–050 | Retry, trace and summarize scores | Cart |
| 04 Collections and references | 40 / 65 / 15 | E051–065 | Sets, contacts, counting and copying | Enrollment manager |
| 05 Functions and Project 1 | 35 / 75 / 10 | E066–080 | Scope, composition, budget core | Categories and alerts |
| 06 Persistence and exceptions | 40 / 65 / 15 | E081–095 | Paths, CSV, JSON, exceptions and safe writes | Reporting |
| 07 Recursion and objects | 50 / 55 / 15 | E096–110 | Frames, nested totals and model validation | Item and task invariants |
| 08 Debugging and Project 2 | 25 / 80 / 15 | E111–120 | VS Code stepping, CRUD, stock and tasks | Acceptance tests and portfolio |

## Coverage by artifact

- lessons.txt contains the guided tasks, explanatory paragraphs, repairs, homework, demonstrations and queued inputs. src/course.json adds IDs, prerequisites, delivery, difficulty and assessment links. Session notebooks contain the full exercise solutions.
- tasks.txt specifies input cases and expressions. generate.py calculates outputs, builds tests and packages the 120 prompts. bugs.txt contains D01–D30 with repairs. traces.txt feeds Python frame tracing for the 20 visuals.
- The assessment route contains the diagnostic, eight quizzes, midpoint and final. The latter two link 3 and 5 coding tasks and 2 and 3 debugging tasks. Wrong answers identify review topics. Knowledge, practical work and project self-ratings have weights 25%, 25%, 20% and 30%.
- concepts.txt and examples.txt pair the reading concepts with local activities. optional.txt covers all twelve extensions. Reference links preserve repeated labels by unique chapter and section position.
- projects contains the runnable solutions. pack.py produces 19 archives and five printable resources. Public teaching assets contain fictional examples only. The instructor schedule is local and ignored.
- src/main.tsx contains navigation, search, lessons, editor, assessments, downloads, progress, reference index and project demonstrations. src/runner.ts isolates execution. vite.config.ts derives the public path. The workflow and setup instructions are in .github/workflows/pages.yml and README.md.

## Book reader

The main route opens the book. The previous home and session timeline remain at #/dashboard. Start with #/book/00-00 for the preface or #/book/01-00 for Chapter 1. Each chapter is a single scrolling article with a stable address for each heading. The exact companion headings are kept in the same order. A separate #/book/02-comments insertion fills the live heading gap without changing the companion snapshot or notebook IDs. The external source links and author notebooks are accessible from #/book/sources.

The two additional chapters start at #/book/p1-00 and #/book/p2-00. Each follows eight operations from an initial record through persistence and acceptance checks. The full standalone packages stay in the project workspaces. The reader generator combines reader-notes.txt, reader-later.txt, projects/chapters.txt and the ordered map. Run python reader.py to validate the executable samples and rebuild src/reader.json. Keep src/function-notes.json in sync with the call names verified by Vitest. The function index lives at #/book/functions.

## University supplement

The course remains 8 sessions and 16 hours. Essential lessons are used inside the existing demonstration time. Nothing in the supplement extends a session. The minutes shown on each lesson are for independent study.

| Session | Essential instructor-led | Guided in class | Homework, exam preparation or optional |
|---|---|---|---|
| 03 Loops | A.1, A.3, A.4, A.5, A.6 | A.2, A.7, A.8 | L01–L25 |
| 05 Functions | B.1, B.2, B.3, B.4, B.6 | B.7, B.8 | B.5 optional, B.9 exam preparation, S01–S20 |
| 06 Persistence | C.1, C.2, C.3, C.5, C.7, C.8, D.1, D.2, D.3, D.5, D.7, D.8 | C.6, C.9, C.10, C.11, D.4, D.6, D.9 | C.4 and D.10 homework, X01–X25, F01–F20 |
| 08 Debugging | T.1 | | T.2 exam preparation, question bank and mock papers |

Session 6 has more essential topics than one demonstration can hold. Choose C.3, C.8, D.5 and D.7 first and set the others as reading.

Chapters 3, 6, 7, 11 and 13 link to their supplementary lessons after the numbered sections. Source numbering is unchanged.
