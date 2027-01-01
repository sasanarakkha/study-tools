# Project Workflow

## Guiding Principles

1. **The Plan is the Source of Truth:** All work must be tracked in `plan.md`
2. **Keep the Project Tech Notes Up to Date:** Changes to tools, constraints, resources, or working assumptions must be documented in `tech.md` *before* implementation
3. **Write Tests:** Write tests for new functionality where appropriate
4. **Non-Interactive & CI-Aware:** Prefer non-interactive commands
5. **Review the Work Before Calling It Done:** Implementation is not complete until it has been reviewed

## GitHub Issue Continuity

If a thread is tied to a GitHub issue, preserve that issue number prominently from start to finish.

1. Include the issue number in the thread title or description.
2. Include a dedicated issue reference near the top of the thread `spec.md`.
3. Include the same issue reference near the top of the thread `plan.md`.
4. Do not drop or rewrite the issue reference during implementation, review, or finalize.

## Task Workflow

Work through tasks in this order:

### Standard Flow (Finite Threads)

1. **Select Task:** Choose the next available task from `plan.md` in sequential order

2. **Mark In Progress:** Edit `plan.md` and change the task from `[ ]` to `[~]`

3. **Implement:** Write the code to complete the task. Follow the project's coding standards and conventions.

4. **Test:** Run relevant tests to verify the implementation works correctly. If a check fails, try to fix the code up to 2 times, and never weaken the check. Continue only if the failure existed before this thread and is recorded as pre-existing. A failure this thread caused must be fixed before the task is ticked.

5. **Update Plan:**
   - Update `plan.md`: change the task from `[~]` to `[x]`.

**Document Deviations:** If implementation differs from the notes in `tech.md`, update `tech.md` inline with a dated note explaining the change — then continue without stopping.

### Loop Flow (Standing Threads)

1. **Select Thread:** Choose the active loop thread.

2. **Run Cycle (`2-do`):**
   - Read stable `spec.md`, `plan.md`, `learnings.md`, and current `handoff.md`. Read past cycle records only when one is needed.
   - **Report:** Identify the next issue or task.
   - **Analyze:** Propose a fix and validation.
   - **Hard Stop:** Present the analysis and wait for explicit user approval before any source or test edits.
   - Implement only the approved scope.
   - Run the defined validation.
   - Record the cycle in `cycles/NNNN_slug.md`.
   - Update `handoff.md` and curate `learnings.md`.
   - The loop stays open.

3. **Review Cycle (`3-review`):**
   - Review only the latest cycle: its diff and validation evidence.
   - Record the verdict in the cycle file. Do not write a whole-thread `review.md`.
   - The loop stays open for the next cycle.

4. **Finalize Loop (`4-finalize`):**
   - Only run when the user declares the loop complete according to its `spec.md`. Do not archive per cycle.
   - Archive the thread.
   - Promote only workflow-general or repo-general lessons from `learnings.md` to `kamma/lessons.md`.

### Thread Checklist

For finite threads. Use it after all tasks are ticked.

1. **Fix Review Findings:**
   - Apply valid findings from `/kamma:3-review`.
   - Re-run relevant tests and verification.
   - Repeat review if needed until blocking issues are resolved.

2. **Finish the Thread:**
   - After review is clear, run `/kamma:4-finalize`.
   - Mark the thread complete, sync project docs, and archive the completed thread there.
   - If the thread references a GitHub issue, use the preserved issue number to post a summary comment and close the issue during finalize.

### When a Phase Ends

**Trigger:** Executed when a task completes a phase in `plan.md`.

1.  **Announce:** Inform the user that the phase is complete.

2.  **Run Tests:** Execute the most relevant local verification for the affected area.
    -   If verification fails, try to fix the code up to 2 times, and never weaken the check. Continue only if the failure existed before this thread and is recorded as pre-existing in `plan.md`. A failure this thread caused must be fixed before the task is ticked.

3.  **Record Remaining Gaps:** If the phase cannot be fully validated yet because the broader feature is still incomplete, note what was checked and what must wait until end-to-end verification.

4.  **Update Plan:** Record the phase completion in `plan.md`.

### Before You Mark It Done

Before marking any task complete, verify:

- [ ] Implementation works correctly
- [ ] Relevant tests pass, or a failure is recorded as pre-existing
- [ ] Code follows project's style guidelines
- [ ] No linting errors, or a failure is recorded as pre-existing
- [ ] Documentation updated if needed

## Commit Guidelines

Follow the project's commit conventions. If none defined, use:

```
<type>(<scope>): <description>
```

If the thread references a GitHub issue, the suggested commit message must also reference that issue number, for example `fix(parser): handle empty input (closes #123)`.

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `refactor`: Code change that neither fixes a bug nor adds a feature
- `test`: Adding missing tests
- `chore`: Maintenance tasks

## A Task Is Done When

1. All code implemented to specification
2. Relevant tests passing, or a failure recorded as pre-existing
3. Code passes linting, or a failure recorded as pre-existing
4. `plan.md` updated

## Project Rules

These rules and the Kamma section of the global `AGENTS.md` win over the text above.

- **Pali-class edits and audits** follow their own guides, `kamma/edits/guide.md` and `kamma/audit/guide.md`. Where a guide differs from this file, the guide wins.
- **Threads and drafts that change pali-class material**, its notation or the rules of the `edit-all` and `audit` skills follow the rules and decisions of the `edit-all` skill:
  - **Plan:** read `kamma/edits/common.md`, `kamma/edits/guide.md` and the matching sections of `kamma/audit/decisions.md` (`## Many classes` always). If the spec goes against a rule or a decision, ask the owner. Every such plan has a task "record the owner's decisions in `kamma/audit/decisions.md`", with `decisions.py check` as its verify line.
  - **Do:** a decisions file inside the thread is only a worksheet. A message that asks the owner to decide about the texts also shows the rows proposed for `kamma/audit/decisions.md` and says what will not be recorded.
  - **Review:** check the changes against these rules and decisions. The review fails if the plan has no decisions task, or if an owner's answer that counts as a decision has no row.
  - **Finalize, before archiving:** move new general rules to `common.md` or `guide.md`, and the owner's decisions to `kamma/audit/decisions.md` (what counts: `common.md` → Record of decisions). `uv run python kamma/edits/scripts/decisions.py check` must exit 0.
- **Visual sign-off (mandatory):** **Never finalize or archive a thread that changes appearance (CSS, theme, layout, colours) or produces an owner-facing generated file (DOCX, PDF), until the owner has explicitly confirmed the look.** Programmatic checks (contrast ratios, computed styles, screenshots inspected by the agent, paragraph-text comparisons) are evidence, not sign-off. Ask, wait for a yes, then archive.
- **Audit of our own scripts:** at the end of `/kamma:4-finalize`, run `uv run python kamma/improve/scripts/audit_status.py` and tell the owner the result in one line. It blocks nothing.
  - Suggestions wait: `/pipeline-improvement`, on Sonnet (effort medium). Ten or more scripts wait: `/pipeline-improvement audit 5`, on Opus (effort max), in a new session.
