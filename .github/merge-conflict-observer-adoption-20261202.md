# Source-only merge-conflict observer adoption

## Scope and source

This caller applies to `edithatogo/ee_trd` on `main`, starting from commit
`c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78` (tree `e34dfc471e5e125a6c80ea5fbbaca4817026e7bb`).
This is the repositories-with-other-open-PRs rollout cohort; that retained census
classification is not a fresh assertion that every current PR is conflict-free.

This source-only infrastructure addition leaves the clinical evidence, health-economic calculations, strategy/parameter files, scientific outputs and current package/security owner lanes unchanged. It does not run treatment analyses, fetch evidence, revise scientific assumptions or publish a result.

Both the reusable workflow reference and `standards_revision` select
`edithatogo/repository-standards@815472862ddc38564816363f1d7d98a9a83306dd`.
The selected `.github/workflows/reusable-merge-conflict-reconcile.yml` has Git blob
`8f05c4e0f48445c1c45da0027a9f3541a2dd49f2` and SHA-256
`6d88a693cd681cbe03b426679deb68c1b780948c87e8467931eca636a46c90a4`.

The caller grants only `contents: read` and `pull-requests: read`, with no local
checkout or steps and no inherited secrets. The shared job checks out its fixed
central source with credential persistence disabled. It may acquire bounded
public Git objects and construct at most two isolated proposals per invocation;
its actual job timeout is 12 minutes. Repository/PR writes, merges, model
execution and automatic acceptance are not authorized.

PR events, pushes to the actual default branch, eligible workflow wake-ups,
daily checks and manual invocation request reconciliation. The self-loop guard
excludes the three central reconciliation workflow names. Serial GitHub
concurrency may coalesce pending events; it does not guarantee an independent
run for every event.

## Ownership and qualification

The complete current open-PR file lists were checked: #11 (`d101464fa60c`), #10 (`513eaf3b753e`), #8 (`b6dd2ea72c0f`), #7 (`6f2682936292`), #6 (`b8df47c9cae5`), #5 (`f7093790c2f1`), #4 (`016db470f357`).
Neither new path overlaps those PRs. No existing workflow, native source,
shared governance file, setting or test gate is changed.

The proposed caller passed actionlint 1.7.12 and Zizmor 1.31.1 with
`--offline --persona pedantic`. Exact canonical source/caller checks and 16
negative controls rejected altered source refs/inputs, write permissions,
inherited secrets, caller execution, unbounded timeouts, weakened serialization
or event guards, wrong branches, duplicate YAML keys and unsafe shared checkout
settings. The actual shared source bytes and 12-minute bound were verified.
The exact two-file additive diff and whitespace are checked before handoff.

The existing Python 3.10/3.11 Ubuntu/macOS tests, formatting, type, security and packaging workflows were read and remain unchanged. They were not executed locally for this two-path workflow addition. Issue #12 records separate package-quality debt blocking FAIR PR #11; that historical issue is an owner follow-up, not a fresh full-suite result, and this observer does not resolve or waive it. The nextgen_v3 path-filtered parity lane is not changed. Applicable exact-head native checks must pass before integration; no scientific or publication qualification is claimed.

## Integration

- [x] Prepare the reviewable caller and source qualification evidence.
- [ ] Recheck the current base, path ownership and applicable checks on the published PR.
- [ ] Integrate through the normal repository process after required checks pass.
- [ ] Observe a receiving-default-branch run before reporting deployment complete.

Rollback removes this new caller. No installation on a user computer or upstream
fork is implied. Existing application, data, release and security owners retain
their authority.

## Applicable source context

[README.md](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/README.md)

[CONTRIBUTING.md](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/CONTRIBUTING.md)

[pyproject.toml](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/pyproject.toml)

[.github/copilot-instructions.md](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/.github/copilot-instructions.md)

[.github/pull_request_template.md](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/.github/pull_request_template.md)

[.github/workflows/ci.yml](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/.github/workflows/ci.yml)

[.github/workflows/test.yml](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/.github/workflows/test.yml)

[.github/workflows/parity-check.yml](https://github.com/edithatogo/ee_trd/blob/c4eab2c6b2a1a1aa82ada1a88380cde43c65cd78/.github/workflows/parity-check.yml)


## Inbox continuation — 20 December 2026

This branch now incorporates main `680953e3124af5df989e33151c820f487940e581`.
It preserves the newer read-only observer at central revision
`3723466f0686592669a08f1d5f0df8f0b5e0cfa0`, its narrower completed-workflow
triggers, the added FAIR/privacy/offline-security workflows and main's new
Gitleaks and whitespace hooks. The older adoption description above is historical.

Actionlint 1.7.12 reproduced an invalid job-level `cache-mode` key in the current
main observer. Removing that key makes the exact caller pass; the central
workflow reference, input, authority and triggers are unchanged.

The existing Excel reader and round-trip test require OpenPyXL. Declare
`openpyxl>=3.1.5` in canonical package metadata and development requirements.
Six existing test modules now import the installed `trd_cea` package consistently
rather than mixing that namespace with `src.trd_cea`. No test is removed or
skipped by this change, and no economic calculation changes.

Before the workspace disconnected, the Python 3.12.16 environment passed 38
unit cases; the two documentation-module cases could not import its missing
Sphinx dependency. Sphinx is already declared in repository requirements and
was not yet installed in that isolated validation environment. The broader
suite still exposes older API/test-contract failures; type, formatting and
security baseline work in issue #12 remains open. These partial local results
are not a passing complete suite or Python 3.10 qualification.

The broader formatting experiment and unfinished security/type repairs are
excluded from this bounded source update. Actual final-head hosted tests,
packaging, type, lint and security gates remain required before integration.


## Python formatting and test-contract continuation

The subsequent source update applies pinned Black 26.10.1 to 225 Python files.
All 230 inspected Python files passed Black's normalized AST equivalence check
against the current PR source before the two explicit test-contract repairs.
No production calculation changed. The formatting is a separate commit.

The two reviewed test modules now use the existing callable engine APIs and
`compute_nmb`, and construct `DCEAResult` with its required fields. The DCEA
fixture explicitly does not run a scientific model; its real CSV export is
checked with full-frame equality. Every existing assertion and test count is
retained, with the misleading pipeline test name narrowed to result export.

Actual CPython 3.10.22 validation: 77 tests passed; the separately built wheel
and source archive passed Twine, all four distribution-contract tests passed,
and packaged sources compile. The 17 tests in the two edited modules also pass
after the naming refinement. All 219 production Python files pass Black's
check. Notebook formatting was not executed in this local tool environment.

Issue #12 remains open. The unchanged scientific/source baseline produces
1,278 mypy findings across 157 production files, while the scripts/tests type
check has 168 findings across nine files. Bandit reports six high and four
medium findings in the existing source. Those gates are not disabled, waived,
or declared passing; full hosted qualification remains necessary before merge.
