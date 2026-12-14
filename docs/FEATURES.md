# LifecycleAI – Features, roles and responsibilities

Working app: `app/index.html` (copy; `docs/index.html` is untouched). Automation: `tests/run_tests.py` (22/22 pass, see `tests/test-results.md`).

## Lifecycle (7 screens, one workflow)

Dashboard / My Work → **Products** (release + scope) → **Approvals** → **Module workspace** (requirements → agent PRD/HTML/video) → **Sprint & Test Cases** (plan, generate cases) → **Development** (build, automation, fix, complete)

## Roles and responsibilities

| Role | Person (sample) | Responsibilities |
|---|---|---|
| **BA / Tester** | Priya Nair | Creates products, releases and modules; writes detailed requirements; submits for approval and resubmits after feedback; plans and starts sprints; generates test cases; runs the Development agent, automation tests and defect fixes; completes sprints; raises requirement changes |
| **Product Owner** | Anita Sharma, Rahul Verma | Reviews submitted products, scope and module packages (requirements, PRD, prototype, video); approves or requests changes with mandatory feedback. Read-only elsewhere |
| **AI agents** (automated) | – | Requirement agent (PRD, HTML, video), Test Case agent, **Development agent (build and fixes)**, **Automation agent (runs test cases)**, Requirement Change agent, sprint suggestion |

## Features

| # | Screen | Feature | BA / Tester | Product Owner |
|---|---|---|---|---|
| 1 | Dashboard | Role-based summary cards, pending approvals, activity, progress, human vs AI effort | View | View |
| 2 | My Work | Items needing my action | Act | Act |
| 3 | Products | Create / edit / delete (draft) product; search and status filter | ✔ | View |
| 4 | Products | Releases: add / edit / delete with date and duplicate checks | ✔ | View |
| 5 | Products | Scope: modules and requirements per release | ✔ | View |
| 6 | Products | Submit / resubmit product to PO (locks editing) | ✔ | – |
| 7 | Approvals | Approve, or Request Changes (feedback required); tabs and history | View status | ✔ Decide |
| 8 | Module workspace | Detailed requirements, attachments (5 MB), comments | ✔ | View |
| 9 | Module workspace | Requirement agent generates PRD, HTML prototype, video guide; regenerate with comments | ✔ | View |
| 10 | Module workspace | Submit module package; version history | ✔ | Review and decide |
| 11 | Sprint & Test Cases | Create / edit sprint (agent suggests goal and dates); start sprint | ✔ | – |
| 12 | Sprint & Test Cases | Agent generates test cases as Excel-style sheet; add manual case; filter; download .xlsx | ✔ | – |
| 13 | Sprint & Test Cases | Requirement Change agent: impact on PRD, HTML, video, test cases; old vs new review | ✔ | – |
| 14 | **Development (new)** | **Development agent builds the sprint from the approved PRD/HTML and deploys to the test environment (Build n)** | ✔ | – |
| 15 | **Development (new)** | **Automation agent runs the sprint's existing test cases against the build; Pass / Fail / Blocked and % passed** | ✔ | – |
| 16 | **Development (new)** | **Defects list; "Fix defects and rebuild" creates the next build and re-queues failed cases** | ✔ | – |
| 17 | **Development (new)** | **Complete sprint only when a build exists and every test case passes (definition of done)** | ✔ | – |
| 18 | Platform | Role switch, role-based menus, saved in browser storage, Reset demo data | ✔ | ✔ |

## What changed in `app/index.html`

- New **Development** menu and screen (BA only; PO is blocked with a message).
- "Execute test cases" moved from the Test Cases screen to Development (Test Cases now links there), so automation always runs against a build.
- Sprint list shows a **Build** column; completing a sprint is gated as in feature 17.
- Sample Sprint 1 starts with Build 1 and one failing case, to show the fix loop.

The earlier `video/guide.mp4` was made before these changes and is now out of date; no new video was generated, as requested.
