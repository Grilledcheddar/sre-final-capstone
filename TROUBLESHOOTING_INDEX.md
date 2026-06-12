# Troubleshooting Index

This index covers common problems encountered by learners working through the OpsBridge Lab capstone. Find your problem by category, then follow the diagnosis and fix steps. If your problem is not covered here, check the module-specific README in the relevant `modules/` directory.

All service identifiers, hostnames, and user accounts referenced here are synthetic (SYN-SVC-001 through SYN-SVC-008, opsbridge.example.test, api.opsbridge.example.test, user_alpha, user_beta, sre_oncall, platform_lead, security_reviewer). No real credentials or production data appear anywhere in this capstone.

---

## Format

Each entry follows this structure:

| Field | Content |
|---|---|
| **Problem** | Short name for the problem |
| **Symptom** | What you observe that indicates this problem |
| **Likely Cause** | The most common reason this problem occurs |
| **Fix** | Steps to resolve it |
| **Prevention** | How to avoid it next time |

The category tables below use the compact table format for quick scanning.

---

## Category 1: Setup Problems

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Python version mismatch | `SyntaxError` or `ModuleNotFoundError` on first run of any helper tool | Python 2.x is active instead of Python 3.9+ | Run `python --version`; if result is 2.x, use `python3` explicitly throughout or install Python 3.9+ | Pin Python version in `.python-version` or note version requirement in your workspace setup doc |
| Missing dependencies | `ImportError: No module named 'yaml'` or similar when invoking `tools/capstoneops.py` | `requirements.txt` not installed in the active environment | Run `pip install -r requirements.txt` from repo root; if using a venv, activate it first | Run the install step immediately after cloning before opening any module |
| Virtual environment not activated | Scripts run but import wrong packages; validator reports unexpected import failures | Shell is using system Python rather than the venv | Activate with `source venv/bin/activate` (Linux/macOS) or `venv\Scripts\activate` (Windows) | Add venv activation to your shell profile or use `direnv`; confirm with `which python` |
| Repository cloned incompletely | Missing directories such as `labs/`, `tools/`, or `tests/` | Shallow clone or interrupted download cut off some tree objects | Run `git fetch --unshallow` or reclone without `--depth`; verify with `ls` at repo root | Always perform a full clone with no depth flag; check directory count immediately after cloning |
| Wrong working directory | Helper commands fail with `FileNotFoundError: data/services.json not found` | Shell CWD is a subdirectory rather than the repo root | Run `pwd` (Linux/macOS) or `cd` (Windows) to confirm location; `cd` to repo root before any command | Open terminal windows pinned to the repo root; check `pwd` at the start of each session |
| `.env` file missing | `KeyError` or `os.environ` error at tool startup | Learner skipped the env setup step in Module 00 | Copy `.env.example` to `.env` and fill in the synthetic values documented in `SETUP.md` | Read `SETUP.md` front to back before running any tool or test |
| Permission denied on tool scripts | `PermissionError: [Errno 13] Permission denied` when running `tools/validate_capstone.py` | Script lacks execute bit (Unix) or ACL issue (Windows) | On Unix: `chmod +x tools/validate_capstone.py`; or invoke as `python tools/validate_capstone.py` on all platforms | Set executable bit after cloning on Unix; always prefer `python <script>` invocation for portability |
| Git identity not configured | `git commit` fails or commits show anonymous author | `user.name` and `user.email` not set in Git config | Run `git config user.name "Your Name"` and `git config user.email "you@example.com"` in the repo directory | Configure Git identity once globally after installing Git; verify with `git config user.name` |

---

## Category 2: Evidence Quality Problems

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Evidence is a blank template | Validator reports "empty or template content detected" for a required artifact | Learner submitted the template file without filling in any sections | Open the artifact, replace every placeholder field with completed analysis, re-run validation | Read template instructions before opening the file; treat every bracketed field as a required deliverable |
| Placeholder text remains | Validator flags "prohibited pattern: TODO" or "TBD" in a submitted file | Draft markers left in during writing and not removed before commit | Search the file for TODO, TBD, and lorem ipsum strings; replace each with completed analysis | Run `grep -rn "TODO" labs/evidence/` before every commit; treat any unfilled marker as a blocker |
| Evidence is too brief | Validator passes but peer review marks depth as insufficient | Each section answered in one sentence rather than with observation, interpretation, and recommendation | Expand each finding to include the data point observed, what it means, and what should be done about it; aim for 2–4 sentences per finding | Self-check against the rubric in `VALIDATION_GUIDE.md` before submitting; each finding needs a what, a why, and a so-what |
| Evidence contradicts the provided data | Reviewer notes that conclusions do not match what the synthetic data actually shows | Learner wrote from memory of the module description instead of from the data files | Re-run the relevant helper command, re-read the data output, and revise every conclusion to match what the data shows | Keep the data output open alongside your evidence file while writing; cross-check every claim before moving to the next section |
| Missing required sections | Validator reports "missing required section: ## Contributing Factors" | Learner deleted a section from the template or used a different heading text | Re-open the original template, identify deleted or renamed sections, restore them with the exact heading text shown in the validator error | Never delete or rename template sections; mark sections "N/A — not applicable" with a one-sentence explanation if they genuinely do not apply |
| Evidence references wrong service IDs | Reviewer notes identifiers such as SYN-SVC-010 which do not exist | Learner typed service IDs from memory rather than copying from the reference architecture | Replace all invalid IDs by running `python tools/capstoneops.py list-services` and copy-pasting the correct identifiers | Keep a reference card of all SYN-SVC-001 through SYN-SVC-008 identifiers visible while writing; never type IDs from memory |
| SLO targets lack justification | SLO spec states "99.9%" with no explanation of why that value was chosen | Round number selected without grounding in historical attainment or user impact | For each SLO target add a "Rationale" subsection citing historical attainment from metric data, user impact at the boundary, and cost of tightening further | Run `python tools/capstoneops.py show-slo --service <id>` before writing any SLO target; ground every number in the data |
| Postmortem assigns blame | Postmortem contains phrases like "the engineer failed to" or "user error" | Draft written quickly without applying the blameless principle | For each blaming statement ask "what system condition made this action the most likely response?"; rewrite as that system condition | Review the blameless postmortem section in `STYLE_GUIDE.md` before writing; search for "failed," "should have," and "neglect" after drafting |

---

## Category 3: Tool Errors

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Invalid service ID error | `ValueError: Unknown service identifier: SYN-SVC-009` | Invented or mistyped service ID; valid range is SYN-SVC-001 through SYN-SVC-008 | Run `python tools/capstoneops.py list-services` and use only identifiers from that output | Copy-paste service IDs from `list-services` or `REFERENCE_ARCHITECTURE.md`; never type them from memory |
| Invalid time window format | `ValueError: Window must be specified in integer hours, maximum 168` | Time window passed in unsupported format (e.g., `720h`, `30d`) | Run `python tools/capstoneops.py <command> --help` and use the supported integer-hours format within the documented maximum | Read `--help` output before using any command for the first time |
| Missing required argument | `error: the following arguments are required: --service, --window` | Command run without all required flags | Add the missing flags shown in the error; run `--help` to see the full argument list | Check `--help` before running any new command; build commands incrementally |
| Validator exits with no output | Script returns exit code 2 with no error message | Validator received an unrecognized flag | Run `python tools/validate_capstone.py --help` to list valid flags; correct the invocation | Always check `--help` before passing flags you have not used before |
| Helper returns empty output | Command runs successfully but prints nothing | Evidence file is missing or at the wrong path | Confirm the evidence file exists: `ls labs/evidence/`; create it at the expected path if missing | Create all evidence file stubs at the correct paths before running helpers |
| JSON parse error in tool output | `json.JSONDecodeError` when running any tool | A file in `data/` was accidentally hand-edited and now has invalid JSON | Run `python -m json.tool <file>` to locate the syntax error; restore the file with `git checkout -- data/<file>` | Never hand-edit files in `data/`; they are read-only reference data; always restore with git if accidentally modified |
| Test runner hangs indefinitely | `python -m unittest discover -s tests` starts but never returns | A test is blocking on a network call or waiting for stdin | Press `Ctrl+C` to interrupt; check which test was running; report as a bug if the test is in the capstone suite | Run tests with `python -m pytest --timeout=30` to enforce a per-test time limit |
| Unicode decode error | `UnicodeDecodeError` when validator reads an evidence file | File saved with a non-UTF-8 encoding (common with Windows Notepad on older versions) | Re-save the file as UTF-8 in your editor (File > Save As > Encoding: UTF-8) | Configure your editor to always default to UTF-8 for new files; verify encoding in editor status bar |

---

## Category 4: Validation Failures

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Missing required field | Validator prints "missing required field: risk_score" | A required table column or key was omitted from an evidence file | Locate the field name from the error, find the corresponding section in your file, and add the field with a completed value | Review each template's "Required Outputs" section before writing; check every column header against the template |
| Invalid date format | Validator prints "invalid date format in field: target_date — expected YYYY-MM-DD" | Date written as "June 2026" or "June 11" instead of `2026-06-11` | Rewrite all dates as `YYYY-MM-DD` throughout the affected file | Use ISO 8601 for all dates in the capstone; set up an editor snippet if helpful |
| Risk score calculation wrong | Validator flags "risk_score does not equal likelihood × impact" | Arithmetic error in risk register or likelihood/impact values edited after score was set | Recalculate: `risk_score = likelihood × impact`; update the cell to match | Recalculate the score whenever you change likelihood or impact; add a comment noting the formula |
| SLO percentage out of range | Validator prints "SLO target 101% is not a valid percentage" | Typo in the SLO target field | Review all SLO percentage fields; ensure values are between 0.000 and 100.000 | Double-check all numeric fields before committing; read each value aloud |
| Referenced artifact file missing | Validator prints "referenced file not found: labs/evidence/module-07/postmortem.md" | Evidence packet table references a file that was not created | Create the missing file with completed content at the exact path shown in the error | Finish all artifact files before updating the evidence packet index |
| Duplicate risk IDs | Validator prints "duplicate risk_id: SYN-RISK-001" | Same risk ID used for two rows in the risk register | Assign unique sequential IDs to each risk row; renumber from top to bottom | Assign IDs as you add rows; never copy-paste a row without immediately updating the ID field |
| Timestamp format wrong | Validator prints "non-ISO-8601 timestamp: 'March 14 02:07'" in incident timeline | Timestamps written in human-readable format | Replace with ISO 8601: `2024-03-14T02:07:00Z`; include date, T, time, and timezone designator | Copy the timestamp format from the example in `STYLE_GUIDE.md`; check every timeline entry before finalizing |
| Cross-artifact inconsistency | Validator prints "inconsistency: incident-timeline.md declares P1 but postmortem.md declares P2 for SYN-INC-001" | Severity classification changed in one artifact without updating the other | Decide on the correct classification; apply it consistently in both files; verify reasoning matches | When making a classification decision note it immediately in working notes and propagate to all related artifacts |

---

## Category 5: Module Confusion

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Unclear what evidence to produce | Module instructions have been read but it is not clear what file to create | Module task description was read without cross-referencing the expected artifact in the README | Cross-reference the module number with the Module Roadmap in `README.md`; read the corresponding artifact format in `STYLE_GUIDE.md` | Before starting each module identify the expected artifact from the Module Roadmap table; have `STYLE_GUIDE.md` open before writing |
| Wrong template used | Evidence has correct content but wrong structure; validator flags it | Learner used a generic template instead of the module-specific one in `labs/templates/` | Recreate the evidence file using the correct template; copy completed content into the right structure | Check the "template to use" field at the top of each lab guide before creating any file |
| Modules completed out of order | A later module references an artifact from an earlier module that does not exist yet | Dependencies between modules not understood; modules worked in arbitrary order | Complete modules in order 01 through 08; return to the skipped module and complete it before continuing | Work through modules in strict sequence; use the Module Readiness Checklist in `CHECKLIST.md` to track genuine completion |
| Evidence in wrong module folder | Validator cannot find artifact at expected path | Artifact saved in `module-03/` instead of the correct `module-04/` | Move the file to the correct directory using `mv` or your file manager | Check the expected path at the top of the lab guide before creating each file |
| Assumed a module was optional | Validator reports overall completion below 100% | Module labeled "enrichment" was misread as optional when it has a required artifact | Re-read the syllabus; treat every artifact listed in `FINAL_EVIDENCE_PACKET_TEMPLATE.md` as required | Review the full evidence packet list at the start of the capstone to understand the full scope before starting |
| SLI and SLO terms confused | Evidence uses the terms interchangeably; reviewer cannot determine what was measured vs. targeted | Conceptual distinction between measured ratio (SLI) and reliability target (SLO) was not internalized | Review definitions in `GLOSSARY.md`: SLI is a measured ratio, SLO is a target applied to that SLI | Add a personal glossary entry for each SRE term when first encountered; test your definition by explaining it without looking |
| Module scope misunderstood | Learner produces a full architecture review when only a service inventory was required | Lab guide objectives not read carefully before starting; scope crept during writing | Re-read the module's objectives and deliverables list; trim to only what the module requires | Read the "objectives" and "deliverables" sections of the lab guide before writing any analysis |

---

## Category 6: Git Problems

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Secrets file committed | `git log -p` reveals a real API key or password in history | `.gitignore` was not set up before the first commit; a real value was placed in a synthetic field | Remove with `git rm --cached .env`; add to `.gitignore`; create a new commit; rotate any real credentials immediately | Set up `.gitignore` as the first action after cloning; never use real credentials anywhere in the capstone |
| All evidence in a single commit | `git log --oneline` shows one commit titled "complete capstone" with all 18 evidence files | Evidence was written all at once and committed at the end rather than incrementally | Document your actual process in `interview-defense-notes.md`; for future work commit after each module | Commit after each module is complete; message pattern: `module-04: complete security review evidence` |
| Committed to main instead of a branch | Evidence commits appear on the `main` branch | Working branch not created before making commits | Create branch now: `git checkout -b capstone-evidence`; evidence carries along if not yet pushed | Create and checkout a working branch before any evidence commit |
| Detached HEAD state | `git status` shows `HEAD detached at <hash>` | Checked out a commit directly instead of a branch | Run `git switch main` or `git checkout main` to return to a named branch | Always work on a named branch; never check out a raw commit hash for evidence work |
| Merge conflict markers in evidence file | Evidence file contains `<<<<<<< HEAD` markers; validator fails to parse it | Two edits merged without resolving conflicts | Open the file, resolve each conflict marker, remove all `<<<<`, `====`, `>>>>` lines, re-commit | Commit evidence files promptly after each module to minimize conflict surface area |
| Evidence files not tracked by Git | `git status` shows evidence files under "Untracked files" even after `git add` | A `.gitignore` rule is excluding the file or directory | Run `git check-ignore -v labs/evidence/module-04/security-review.md`; fix the offending gitignore rule | After creating each evidence file run `git status` immediately to confirm it appears as untracked before proceeding |
| Large binary accidentally committed | Push rejected or repo size grew unexpectedly | Evidence includes screenshots or PDFs committed without using Git LFS | Remove with `git rm --cached <file>`; add the extension to `.gitignore`; use Git LFS if binaries are truly needed | Never commit binary files unless explicitly instructed; if screenshots are required use Git LFS |

---

## Category 7: Data Interpretation Errors

| Problem | Symptom | Likely Cause | Fix | Prevention |
|---|---|---|---|---|
| Confusing p50 with p95 latency | Evidence states "p95 latency is 120ms" but data shows p95 = 420ms and p50 = 120ms | Misreading percentile column labels in the metrics output | Re-read column headers carefully; p95 means 95% of requests completed within that duration | Label the exact percentile cited every time you quote a latency figure; do not abbreviate |
| Treating error rate as error count | Evidence says "error rate is 47" when data shows 47 errors per 1,000 requests (4.7%) | Unit confusion between a ratio and an absolute count | Re-read the units in the data file; express rates as percentages with a denominator; express counts as integers with units | Note the unit next to every metric value you quote; never strip units from a number |
| Inverting the availability calculation | Evidence says "availability is 0.5%" when data shows 99.5% | Division mistake: computing downtime/total instead of (total - downtime)/total | Recompute: availability = (total_minutes - downtime_minutes) / total_minutes × 100 | Write out the formula before plugging in numbers; sanity-check that the result is in the expected range (near 100%) |
| Misidentifying upstream vs. downstream | Dependency map shows arrows in the wrong direction | Confusion about which service calls which | An upstream service is one this service depends on; a downstream service depends on this one; redraw arrows | Add a legend to every dependency diagram: "arrow direction = calls / depends on" |
| Alert threshold treated as SLO breach | Evidence concludes an SLO breach when data only shows a burn rate warning | Alert thresholds and SLO targets conflated; a warning does not mean the budget is exhausted | Distinguish: a warning fires at 50% burn rate; a breach occurs when error budget reaches 0%; re-read the alert definitions | Document alert thresholds and SLO targets separately in each evidence file and cross-reference them explicitly |
| Wrong time window for error budget | Evidence calculates error budget over 7 days when the SLO window is 30 days | Time window not noted at the top of the data file | Re-read the SLO definition for the rolling window period; recalculate over the correct period | Always state the time window alongside every error budget calculation; confirm the window before computing |
| Confusing service downtime with pod restarts | Evidence reports "opsbridge-api (SYN-SVC-002) was down for 12 minutes" when only one pod restarted | Pod restart event read as a full service outage without checking replica availability | Check whether other replicas were serving traffic during the restart; if yes, service was degraded, not down | Distinguish pod-level events from service-level availability in every incident analysis; record replica count at time of event |
| Correlation treated as causation in root cause | Postmortem states "the deployment at 01:52Z caused the outage" based only on sequence | Post-hoc reasoning: A happened before B therefore A caused B | For each causal claim identify the mechanism: what did the deployment change that created the failure condition? If unknown, downgrade to "potential contributing factor" | When writing a root cause always state the mechanism, not just the sequence; "X changed Y which caused Z" is causation; "X happened before Z" is only correlation |
