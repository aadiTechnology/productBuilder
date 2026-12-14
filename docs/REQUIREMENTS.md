# LifecycleAI – Requirements (approved prototype baseline)

Status: prototype approved. Reference build: `app/index.html` (copy of `docs/index.html` plus the Development stage). Automated checks: `tests/run_tests.py` (22 cases, all pass). Walkthrough: `video/full-guide.mp4`. Feature/role summary: `FEATURES.md`.

Use this file as the source of truth for the production build. Where the prototype only simulates something, the **Production note** says what must become real.

## 1. Purpose and scope

LifecycleAI takes a product from idea to tested build in one controlled flow: define product and scope, get Product Owner approval, let AI agents produce the requirement package, plan sprints, generate test cases, develop, run automation, fix defects and complete the sprint.

In scope: the flow above for BA / Tester and Product Owner. Out of scope for this baseline: real authentication, billing, notifications, real code generation, real test execution, integrations with Jira, Git or CI.

## 2. Roles

| Role | Responsibilities | Cannot |
|---|---|---|
| BA / Tester | Create and edit products, releases, modules, requirements; submit and resubmit; run requirement agent; plan and start sprints; generate and manage test cases; develop, run automation, fix defects; complete sprints; raise requirement changes | Approve own work |
| Product Owner (PO) | Review submitted product scope and module packages; approve or request changes with feedback | Edit BA data; open Sprint, Test Cases, Development |
| AI agents | Requirement, Test Case, Development, Automation, Requirement Change, Sprint suggestion | Publish anything without a human confirmation |

Each product has exactly one PO (chosen by the BA). A PO sees only the products they own and only after submission (never Drafts).

## 3. Status model

| Object | Statuses and transitions |
|---|---|
| Product | Draft → Pending PO Approval → Approved, or → Changes Requested → Resubmitted → Approved. Editable only in Draft and Changes Requested |
| Module | Not Started → In Progress → Pending Approval → Approved, or → Changes Requested → Resubmitted → Approved. Editable only when the product is Approved and the module is Not Started, In Progress or Changes Requested |
| Sprint | Planned → In Progress → Completed (no editing once Completed) |
| Build | none → running → done (Build 1, 2, …; a fix build raises the number) |
| Test case | Not Executed → Pass, Fail or Blocked |
| Requirement change | Processing → Ready for Review → Published, or Discarded |

## 4. Functional requirements

Priority: M = must, S = should. "Test" points to `tests/run_tests.py`.

### 4.1 Access and shell
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-01 | Left menu with Dashboard, My Work, Products, Approvals; BA also sees Sprint & Test Cases and Development | M | TC01 |
| FR-02 | User can switch between BA and PO identities; menus and data change with the role | M | TC08 |
| FR-03 | A role opening a screen it may not use is redirected to the Dashboard with a message | M | TC08, TC22 |
| FR-04 | Data persists between visits; "Reset demo data" restores the sample (prototype only) | S | TC15 |

### 4.2 Dashboard and My Work
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-05 | BA cards: products, awaiting PO approval, returned for changes, modules approved, open sprints, test cases. PO cards: my products, pending my approval, approved scopes, approved modules, awaiting BA | M | TC01 |
| FR-06 | Pending approvals list, recent activity (latest 6), product progress bars | M | TC01 |
| FR-07 | My Work lists only items needing the current user's action (rework, submit, awaiting review, retest failed cases for BA; approvals for PO) | M | TC08 |

### 4.3 Product, release, scope (BA)
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-08 | Create/edit product with name (≤100), description (≤500), PO; all required; name unique | M | TC02, TC03 |
| FR-09 | Product list with search and status filter; delete only Draft products (with confirmation) | M | – |
| FR-10 | Release: name (≤80), version (≤20), description, start, target, priority, status; target ≥ start; name and version unique per product | M | TC03, TC04 |
| FR-11 | A release with modules cannot be deleted | M | – |
| FR-12 | Module: name (≤80, unique per product), one or more requirements (≤250 chars each, no blanks, no duplicates), belongs to one release | M | TC03 |
| FR-13 | Requirement ids are generated (REQ-001 …) and never reused | M | – |
| FR-14 | Submit product requires at least one release and one module and saved details; confirmation dialog; editing locks | M | TC05 |

### 4.4 Approval (PO)
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-15 | Approvals screen with tabs Pending, Changes Requested, Approved, All and counts | M | TC08 |
| FR-16 | PO reviews product + releases + scope, or a module package (details, PRD, HTML, video) and approves with confirmation | M | TC06 |
| FR-17 | Request Changes requires feedback of at least 5 characters; BA sees it as a banner and edits and resubmits | M | TC07, TC08 |
| FR-18 | Every decision is stored in an approval history (who, when, status, note); modules keep numbered versions | M | TC06 |

### 4.5 Module requirement package (BA)
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-19 | Per requirement: one or more descriptions (≤2000), attachments (≤5 MB each), comment (≤1000); unsaved changes are flagged; every requirement needs at least one description | M | TC09 |
| FR-20 | Saving starts the Requirement agent: processing → PRD → HTML prototype → video guide with step progress; BA can regenerate any output with comments | M | TC09 |
| FR-21 | Package readiness checklist; Submit Module enabled only when requirements are complete, PRD, HTML and video exist and nothing is unsaved | M | TC09 |
| FR-22 | Module is available only after its product scope is approved | M | – |

### 4.6 Sprint planning and test cases (BA)
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-23 | Sprint planning unlocks after at least one module is approved | M | – |
| FR-24 | Sprint: product, release, approved modules, requirements, name (≤80, unique), goal (≤500), start, end ≥ start; a requirement belongs to at most one sprint; a requirement that has test cases cannot be removed | M | TC19 |
| FR-25 | "Suggest with Agent" fills name, goal and duration from the approved PRD/HTML (1, 2 or 3 weeks by size) | S | TC19 |
| FR-26 | Start sprint (Planned → In Progress) with confirmation | M | TC19 |
| FR-27 | Test Case agent generates 16 case types per requirement (positive, negative, boundary, validation, permission, workflow, exception, responsive UI, integration and more), skipping titles that already exist | M | TC10, TC21 |
| FR-28 | Cases shown as an Excel-style sheet; filter by sprint, module, result; search by id, title, requirement | M | TC10 |
| FR-29 | Add or edit a manual case (title, steps, expected result required; unique title per requirement; Fail/Blocked needs an actual result) | M | TC13 |
| FR-30 | Download the sheet as .xlsx with the columns: id, product, release, module, sprint, requirement, scenario, title, preconditions, data, steps, expected, priority, type, actual, result | M | TC12 |

### 4.7 Development and automation testing (BA)
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-31 | Development screen with sprint picker and three steps: develop, run automation, review and complete | M | TC11 |
| FR-32 | Develop is allowed only for a sprint In Progress. The Development agent reads PRD/HTML, generates code, builds with unit checks, deploys to the test environment, then shows "Build n ready" | M | TC20 |
| FR-33 | Run Automation is enabled only when a build is ready and cases remain to run; it runs only cases that have not passed and records Pass, Fail or Blocked with an actual result | M | TC11, TC20 |
| FR-34 | The screen shows counts by result, percent passed, and a Defects list (case, requirement, result, observed) | M | TC17 |
| FR-35 | "Fix defects and rebuild" is offered when Fail or Blocked cases exist; it creates the next build and resets those cases to Not Executed | M | TC17 |
| FR-36 | Complete Sprint is allowed only when a build exists and every test case of the sprint is Pass; otherwise it is disabled and the reason is shown | M | TC17, TC20, TC21 |
| FR-37 | Sprint list shows the build ("Build n", "Building…", "Not built") | S | – |

### 4.8 Requirement change
| ID | Requirement | Pri | Test |
|---|---|---|---|
| FR-38 | BA can add or modify a requirement of an approved module; the Change agent analyses impact on requirements, PRD, HTML, video and test cases and skips what is not affected | M | TC14 |
| FR-39 | BA sees old versus new, retired and new test cases, and a traceability line before confirming; nothing is published until Confirm & Publish | M | – |
| FR-40 | Publishing creates the next module version, retires outdated cases, adds new ones, resets manual cases to Not Executed and sends the module to the PO for reapproval with the change shown | M | – |

## 5. Cross-cutting rules

- Every state-changing action asks for confirmation when it locks, deletes or submits.
- Every action is permission-checked against role and status (not only hidden in the UI).
- Names are compared ignoring case and extra spaces.
- Dates are shown as dd-Mmm-yyyy; times to the minute.
- Activity log keeps the latest 60 events with who, what, product.
- Errors appear next to the field and as a toast; success gives a toast.
- Responsive: menu collapses on narrow screens; tables scroll horizontally.

## 6. Data model (entities and key fields)

| Entity | Key fields |
|---|---|
| User | id, name, role (BA or PO) |
| Product | id, name, description, ownerId, status, feedback, history[] |
| Release | id, productId, name, version, description, start, target, priority (High, Medium, Low), status (Planned, In Progress, Released, On Hold) |
| Module | id, productId, releaseId, name, status, version, versions[], history[], requirements[], prd, html, video, notes, agent state |
| Requirement | id (REQ-nnn), title, details: descriptions[], files[], comment |
| Sprint | id, name, goal, start, end, status, moduleIds[], reqIds[], dev {build, state, step, fix, at} |
| Test case | id (TC-nnnn), sprintId, moduleId, reqId, scenario, title, preconditions, data, steps, expected, priority, type, source (Agent or Manual), result, actual, runs |
| Requirement change | id, moduleId, reqId, type (add or modify), before, after, impact{}, status, version |
| Activity | at, by, text, productId |

Test types: Positive, Negative, Boundary, Validation, Permission, Workflow, Exception, Responsive UI, Integration. Results: Not Executed, Pass, Fail, Blocked.

## 7. Production notes (prototype gaps to close)

| Area | Prototype | Production requirement |
|---|---|---|
| Identity | Role dropdown | Real sign-in (SSO), users, role assignment per product, audit of every decision |
| Storage | Browser local storage | Server database, multi-user, concurrent edit protection, backups |
| Requirement agent | Simulated, template output | Real LLM generation of PRD, HTML prototype and video guide, with versioning and review comments |
| Test Case agent | 16 fixed templates | LLM-written cases from requirement text, same columns, de-duplication |
| Development agent | Timed steps, no code | Real code generation, repository, build pipeline, deployment to a test environment |
| Automation agent | Deterministic pseudo-random results | Real automated tests (UI/API) mapped to test cases, logs and screenshots as evidence |
| Attachments | Name and size only | Upload, scan, store, download |
| Excel | Client-built .xlsx | Server export, optional import of manual cases |
| Notifications | Toasts only | Email or chat alerts to PO on submission and to BA on decision |
| Reporting | Static effort sample | Real effort, cycle time, defect and pass-rate reports per sprint |

## 8. Non-functional requirements

- Performance: screens respond in under 1 s; agent steps show progress, never block the UI.
- Security: server-side authorization for every action; no data exposed to a role that cannot open the screen.
- Accessibility: keyboard operable, labelled controls, status text not colour-only, live regions for agent progress.
- Compatibility: current Chrome, Edge, Firefox, Safari; 375 px mobile to 1440 px desktop.
- Auditability: history of approvals, versions, changes and builds is never deleted.
- Testability: keep the `data-testid` hooks and the automation suite green on every change.

## 9. Acceptance for the production build

1. All **M** requirements in section 4 pass their listed tests plus a test for each row that shows "–".
2. The 22 prototype cases pass unchanged against the production UI.
3. One complete cycle runs end to end with real agents: product, approval, module package, sprint, test cases, build, automation, defect fix, sprint complete.
4. A PO can never act on, or open, a screen reserved for the BA, and vice versa for decisions.

## 10. Open decisions for the next phase

- Who is the Developer role: a person who reviews the agent's build, or only the agent?
- Should the PO approve a sprint completion (release sign-off)?
- Defects as separate tracked items, or only failed test cases?
- Which test framework and environment will the Automation agent target?
