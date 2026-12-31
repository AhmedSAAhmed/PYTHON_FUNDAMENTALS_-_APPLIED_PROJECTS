# Ahmed Salama | Python Fundamentals & Applied Projects

The homepage opens a continuous textbook reader. Use the left outline for the preface, 19 chapters and two applied projects. The right outline follows each section as you scroll. On a small screen, open these outlines from the toolbar. Choose Copy to copy an example or Try it to edit and run it. The function index explains 127 call names and links to their examples. Dashboard opens the original eight guided sessions and two standard-library Python projects. New visitors start in light mode. Existing theme preferences are preserved. The [portfolio](https://www.ahmedsalama.co/) is a separate site. No account is required for the course. Use fictional practice data. All browser quizzes and project rubrics are self-assessments. Browser-delivered solutions and checks are inspectable.

## Local setup

Use Node 24 LTS, Python 3.11 and a current Chromium browser. From this folder in PowerShell run the following commands. A Python environment in the parent keeps dependencies out of Git.

```powershell
python -m venv ../course-env
../course-env/Scripts/Activate.ps1
python -m pip install -r requirements.txt
npm.cmd ci
npm.cmd run dev
```

Open the local URL printed by Vite. Ctrl+K or Command+K opens search. Input answers go in the editor settings one per line. Python runs on demand in a new worker inside a sandboxed frame. Stop discards the runtime. The time limit is 30 seconds including startup. Files in memory are temporary. Download code for local file work. Use the same browser and origin to resume. Export a progress backup from Progress before clearing storage or switching origins.

## Rebuild and verify

The course ships generated content. After editing lesson inputs, seed labs or project modules, regenerate from this directory. The scripts overwrite generated course outputs.

```powershell
python generate.py
python reader.py
python supplement.py
python pack.py
node notices.mjs
python validate.py
python kernels.py
python tests/harness.py
python compare.py
npm.cmd run lint
npm.cmd test
npm.cmd run build
npm.cmd run preview -- --host 127.0.0.1 --port 4180
```

Use the [nested preview](http://127.0.0.1:4180/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/). From another terminal run `npx.cmd playwright test`. On Windows the tests use installed Microsoft Edge. On Linux first run `npx playwright install --with-deps chromium`. Test the two local solutions independently with `python -m unittest` and `python main.py` inside each of projects/tracker and projects/manager. Work in disposable copies when entering records.

## Exam preparation and supplement

`supplement.py` builds the supplementary lessons, the 200-question bank, 178 practice exercises, 16 structured questions, three mock papers, 78 notebooks and [the syllabus coverage table](docs/university-syllabus-coverage.md). Edit the text files in `supplement/` and run it again. It executes every example and stops when a stated result is wrong. The generated files are in `src/exam/*.json`, `notebooks/supplementary`, `notebooks/go-further`, `notebooks/toolkit` and `notebooks/exam-preparation`.

`src/exam/harness.py` traces and marks student programs. The website and the build use the same file. Exam answers and results are stored in the browser under a separate key and are included in the progress export. Run `supplement.py` last. It rebuilds the 19 chapter notebooks and their blank versions from the book text, `supplement/chapters.md` and `supplement/chapters.txt`. To check part of the notebook collection, pass a pattern, for example `python kernels.py "supplementary/**/*.ipynb"`.

Mock scores are practice scores. Answers are delivered with the website, so do not use these papers for a graded exam.

## Publication by Ahmed

1. Review [verification notes](docs/implementation-status.md), [coverage](docs/curriculum-map.md) and the diff. Keep private notes, personal files and confidential assessment keys outside version control. Check `git status --short` and `git remote -v`. The target is AhmedSAAhmed/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS. Confirm it is still empty before the first push.
2. In GitHub choose Settings → Pages → Build and deployment → Source → GitHub Actions. If GitHub requires a first commit to expose Pages settings, push the reviewed commit first, enable Actions and rerun the workflow. Public access to notebooks is needed for the Colab links.
3. From the course folder run `git add .`, review `git diff --cached --stat`, then run `git commit -m "Add Ahmed Salama Python course"` and `git push -u origin main`. Do not force push. The workflow checks pull requests and only deploys from main on push or manual dispatch.
4. Wait for both jobs in Actions. The expected [Pages URL](https://ahmedsaahmed.github.io/PYTHON_FUNDAMENTALS_-_APPLIED_PROJECTS/) is unverified. Refresh #/sessions/01, run a budget edit and download a ZIP. Open each Ahmed lab from the notebook index while signed out of GitHub and check its Colab link. Until accessible, use the local download and upload it into Colab.

## Future subdomain

Test locally with `$env:SITE_URL='https://python.ahmedsalama.co/'`, then `npx.cmd vite build --outDir dist-root` and `npx.cmd vite preview --outDir dist-root --port 4181 --host 127.0.0.1`. Set `$env:TEST_URL='http://127.0.0.1:4181/'` in the test terminal. Remove these overrides for normal project builds. Hash routes share a single index and canonical URL.

For the eventual move, export progress first. Verify ownership in GitHub, select the Pages custom domain, then point only the python CNAME to ahmedsaahmed.github.io without a path. Leave www and apex unchanged. Set SITE_URL in the workflow for build and preview, and TEST_URL for the browser checks to http://127.0.0.1:4180/. Redeploy, verify HTTPS and import the backup. GitHub notebook links stay unchanged. See [GitHub domain guidance](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site), [Pages workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages) and [Vite static deployment](https://vite.dev/guide/static-deploy.html).

## Sources

The companion heading index and outbound links identify Allen B. Downey, [Think Python, 3rd edition](https://allendowney.github.io/ThinkPython/). The author’s text is CC BY-NC-SA 4.0. Read original links point to that site. No book prose, exercise bodies, diagrams or author notebooks are bundled. The lab originals are the supplied Ahmed Salama starters. See also [Python control flow](https://docs.python.org/3/tutorial/controlflow.html), [Python debugging in VS Code](https://code.visualstudio.com/docs/python/debugging), [dependency notices](public/notices.txt) and the two font licenses under public.
