# Changelog

## 1.3.0

- **The evals check what they claim.** The three plan cases sent the same prompt, so they are
  now one case, `plan-on-fixture`, that holds every grader. Graders look for findings only
  inside the plan's "Apply set" section (a numbered row elsewhere used to count), the apply-set
  table has a `Symbol` column so the function names they look for appear there, and new
  graders check that the apply set is not empty, that `codebase-reviewer` and `ui-guardian`
  are dispatched, and that the plan names the `unittest` verification command. Negative
  graders no longer pass on an empty plan.
- **The fixture's traps now reach the gates.** `export_ndjson` (the dynamically referenced
  function) and the near-duplicate render pair were small enough that the 3-line minimum
  discarded any finding about them before the audit or the UI guard saw it. Both are larger
  now, the render pair differs visibly (badge, order, element), and tests pin both. `main.py`
  says the fixture is an application.
- **The eval run can count lines.** `plan-on-fixture` allows `Bash(git:*)`, `Bash(wc:*)` and
  `Bash(diff:*)`, granted with `--allow-tools`. The README says that Phase 6 (apply) is not
  covered by the evals.
- **Safer undo.** Phase 6 saves a copy of each file before a finding's first edit and undoes a
  regressing finding by restoring those copies. It never uses `git checkout`, `restore`,
  `reset` or `stash` on a touched file, which would discard the user's uncommitted work.
- **Prompt-injection guard.** Every agent treats file contents as data, not instructions.
  `entropy-analyzer` and `codebase-reviewer` no longer have `WebFetch`.
- **Clearer gate rules.** A skipped UI phase (no UI surface) counts as `CLEARED`;
  `CAUTION` + `FLAGGED` findings go to Excluded; cross-cutting (`X-`) findings get their own
  auditor batch; a file's unused imports may be grouped into one finding to clear the 3-line
  minimum; Phase 0 says how to tell an application from a library.
- **CI** runs the fixture's tests, pins the Claude Code CLI version and pins every action to a
  commit SHA. `scripts/validate.py` checks the eval layout: `case.yaml` and `prompt.md`
  present, graders with frontmatter, scaffold scripts executable.

## 1.2.0

- **The workflow is now a skill.** `commands/reduce-entropy.md` and the pointer skill
  `skills/entropy-reduction/` are merged into `skills/reduce-entropy/SKILL.md`. Invocation
  is unchanged: `/reduce-entropy` (`/entropy-reducer:reduce-entropy`), or a plain request
  such as "remove the dead code here".
- **End-to-end evals.** `evals/` has a fixture app with seeded entropy and four
  `claude plugin eval` cases: the plan finds the dead function and the duplicate, keeps a
  dynamically referenced function, leaves UI markup alone, and the skill triggers on a
  plain-language request. See the README for how to run them; each run costs model usage.
- **Two workflow fixes the evals exposed.** Every phase's agents now run however small the
  scope is (the orchestrator used to do the analysis itself on a small codebase and present
  an unaudited plan), and when plan mode is unavailable, as in a non-interactive session,
  the workflow stays read-only and gives the plan as its final message.
- `scripts/validate.py` checks the skill instead of the command, and fails if a stale
  command or pointer skill reappears.

## 1.1.0

Reworked the workflow so that what reaches the plan is proven rather than asserted.

- **Evidence is required.** Analyzers must attach the reference search, duplicate diff, or
  edge-case walk-through behind every finding, and must rule out dynamic usage (reflection,
  dependency injection, route tables, templates, config) and library public API before
  calling code dead.
- **The audit is independent.** The safety auditor re-derives the evidence instead of
  trusting it, and rejects findings whose cited lines no longer match the file.
- **The UI guard judges effect, not file type.** Previously any edit in a UI file — or in a
  utility a component imported — was excluded, which vetoed nearly every finding in a
  frontend codebase. It now clears changes that provably cannot reach what a user sees and
  flags the rest.
- **Applying is verified.** The apply phase surfaces a dirty working tree, records a test and
  build baseline before the first edit, applies one finding at a time, and reverts any
  finding that regresses against the baseline. Nothing is committed.
- **Scope is controlled.** Preflight uses `git ls-files`, skips generated, vendored, and
  build output, shards large codebases, and asks before analyzing an oversized scope.
- **Cross-shard duplication** gets its own analyzer pass; finding IDs are prefixed per
  analyzer so they no longer collide.
- **Explicit non-goals:** no code golf, no deleting tests, comments, error handling, or
  logging, no new dependencies.
- New flags: `--plan-only`, `--types`, `--include-caution`.
- Added `scripts/validate.py` and a CI workflow that checks manifests, frontmatter, and
  version consistency.
- README install instructions now use the real marketplace name.
- Agent and skill descriptions are short what-plus-when statements; the multi-line
  example blocks are gone (agents are dispatched by name, so they only cost context).
- The plugin version is declared once, in `plugin.json`.
- `allowed-tools` lists current tool names; CI also runs `claude plugin validate`.

## 1.0.0

Initial release.
