<a href="https://github.com/TechNaom"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/brand/logo-dark.svg">
  <img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/brand/logo-light.svg" alt="TechNaom AI R&amp;D Lab" height="44">
</picture></a>

# LLM Evaluation for Everyone

Free, interactive course on the discipline of measuring whether an LLM
system's *outputs* are actually good: metric validity, golden-set and
eval-dataset construction, human evaluation and inter-annotator
agreement, LLM-as-judge design and bias mitigation, statistical rigor
(sample size, confidence intervals, significance testing) for comparing
prompts and models, evaluation methodology per task type (classification,
generation/RAG, multi-turn, agents/tool-use), and evaluation
infrastructure — closing with a capstone that designs a complete
evaluation system.

<img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/icons/link.svg" width="16" height="16" align="center" alt=""> **Repo:** <https://github.com/TechNaom/llm-evaluation-for-everyone>
<img src="https://raw.githubusercontent.com/TechNaom/TechNaom/main/assets/icons/link.svg" width="16" height="16" align="center" alt=""> **Live UI:** <https://technaom.github.io/llm-evaluation-for-everyone/>
*(GitHub Pages not yet enabled)*

This course follows the same philosophy as the rest of the TechNaom
"for Everyone" ecosystem:

- Plain-language first, without hiding the real engineering.
- One chapter at a time, validated before scaling.
- No signup required to *read or run* the course. Hands-on chapters
  that need a real model run against a local, open-source model via
  [Ollama](https://ollama.com) by default — no API key, no account, no
  per-run cost — with a documented option to point the same code at a
  hosted provider instead.
- Browser-first learning pages.
- Every practice is tied to a real evaluation failure mode it prevents,
  never taught as abstract "best practice."
- Hands-on code tested for real before being written into a lesson.
- Interview-ready explanations.
- Strong architecture and trade-off thinking.

All examples, scenarios, exercises, projects, and thought-process
journals in this course are original.

## What this is

`LLM Evaluation for Everyone` sits in a specific, deliberately narrow
gap in the TechNaom ecosystem: `ai-engineering-for-everyone` Module 3
already teaches enough evaluation discipline (a golden set, an
LLM-as-judge, a regression gate) to ship one pipeline safely, as one
layer of a six-layer production stack. This course assumes that
discipline as a given and goes deep on what a three-chapter module has
no room for: metric validity theory, golden-set sampling methodology,
inter-annotator agreement statistics, a developed judge-bias taxonomy
and mitigation playbook, statistical significance testing, task-type-
specific evaluation methodology, and evaluation as reusable
infrastructure rather than a one-off harness. It is also not
`context-engineering-for-everyone` Chapter 12 (which evaluates the
*context* handed to the model, before the model runs) — this course
evaluates the *output* the model produced. Full reasoning and a verified
cross-course overlap check live in
[`docs/discovery-notes.md`](docs/discovery-notes.md).

## Model/API versions

Hands-on chapters that need a real model use the plain **`openai`**
Python package (`pip install openai`) pointed, by default, at
**Ollama**'s local OpenAI-compatible endpoint — zero cost, zero API
key. A documented option points the exact same code at a hosted
provider (OpenAI, Anthropic, Gemini — all expose OpenAI-compatible
endpoints). See `PROJECT_STATE.md` for the full policy, including this
session's live Ollama reachability check.

## Who this is for

- **`ai-engineering-for-everyone` graduates** whose one golden-set-plus-
  judge harness doesn't scale to multiple features, or who can't tell
  if a score delta is real or sampling noise.
- **Data scientists moving into LLM-specific evaluation** — comfortable
  with classical ML evaluation, new to open-ended generation with no
  single correct answer.
- **ML/product engineers comparing two prompts or two models** who need
  a defensible answer to "is B actually better than A."
- **Team leads building an evaluation practice**, not just a personal
  script — rater guidelines, agreement statistics, judge governance,
  and eval-dataset versioning a team can maintain.

## How to use this course

**Just want to learn?** Nothing to install, no sign-up.

1. Open the [course website](https://technaom.github.io/llm-evaluation-for-everyone/) and click **Start Chapter 1**.
2. In each chapter, read the lesson, take the quiz, then do the exercise, the practice and, where there is one, the project.
3. Finish with the interview questions, and say your answers out loud.
4. See all 13 chapters in the [roadmap](https://technaom.github.io/llm-evaluation-for-everyone/docs/curriculum/index.html).

**Want to run the code too?**

1. Install [Python](https://www.python.org/downloads/) 3.10 or newer. On Windows, tick **Add Python to PATH**.
2. On this page, click **Code**, then **Download ZIP**, and extract it.
3. Open a terminal in the extracted folder and run:

```bash
cd chapters/chapter-01-why-evaluation-is-its-own-discipline/exercises
python solution.py
```

On Mac or Linux, type `python3` in place of `python`. Every chapter works the same way: write your answer in `starter.py`, then compare it with `solution.py`.
The exercise solutions run with plain Python, so there is nothing more to install.

## Learning path

See [`docs/curriculum/CURRICULUM_MAP.md`](docs/curriculum/CURRICULUM_MAP.md)
for the full module/chapter roadmap, learning outcomes, and project
ladder.

## Repository structure

```text
llm-evaluation-for-everyone/
  chapters/            per-chapter lessons, quizzes, labs, interview prep
  docs/curriculum/      curriculum map (source of truth) + styled roadmap
  docs/discovery-notes.md   positioning/scope decisions and reasoning
  templates/            reusable chapter/quiz/lab/project templates
  assessments/          quizzes, written exams, interview questions
  quality-audits/       per-chapter quality gate checklists
  assets/                shared site styling, sidebar, progress, quiz engine
  PROJECT_STATE.md       current build status (read this first)
  AI_HANDOFF.md          for any AI coding assistant picking this up cold
```

## Current status

**Chapter 1 of 13 is live** — "Why Evaluation Is Its Own Discipline,"
the reference chapter the rest of the course's structure and depth will
be built to match. Module 1 (The Evaluation Mental Model) is started;
Modules 2-6 and Chapters 2-13 are scaffolded (`.gitkeep`'d directories)
and planned per the curriculum map, not yet built. See
`PROJECT_STATE.md` for the full, current status and the next
recommended session's task.

## Projects

Four project levels, from guided to architecture-challenge — see the
curriculum map's Projects section. Chapter 1 ships the course's first,
real L1 Guided project.

## Capstone

Design and defend a complete LLM evaluation system for a realistic
multi-task product — eval datasets per task type, a human evaluation
process, an LLM-judge design with bias mitigation, a statistical
comparison methodology, task-type-appropriate metrics, and an
evaluation-infrastructure plan — matching the same rigor as
`ai-engineering-for-everyone`'s and `context-engineering-for-everyone`'s
own capstones.

## Contributing

Solo-maintained; not open to external PRs. See `CONTRIBUTING.md` if
you're forking this for your own use.

## License

Code is licensed under [MIT](LICENSE). Educational content (lessons,
diagrams, exercises, interview questions) is licensed under
[CC BY 4.0](LICENSE-CONTENT).
