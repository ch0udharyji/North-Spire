<div align="center">

<a href="https://www.bennett.edu.in/">
  <img src="https://www.bennett.edu.in/wp-content/uploads/2025/01/NAAC-Logo-2025-webp-1.webp" alt="Bennett University Logo" height="58">
</a>

<br><br>

<img src="media/northspire-logo.png" alt="NorthSpire Logo" width="560">

# NorthSpire

**An Intelligent Hackathon Team Formation, Psychometric Assessment, and Skill Analytics System**

![Python](https://img.shields.io/badge/Python-3.15-3776AB?style=for-the-badge&logo=python&logoColor=white)
![CLI](https://img.shields.io/badge/Interface-Interactive_CLI-0F172A?style=for-the-badge)
![Storage](https://img.shields.io/badge/Storage-JSON_Persistence-6C5CE7?style=for-the-badge&logo=json&logoColor=white)
![Algorithm](https://img.shields.io/badge/Engine-Set_Math_%26_Combinatorics-059669?style=for-the-badge)
![Dependencies](https://img.shields.io/badge/External_Dependencies-Zero-0984E3?style=for-the-badge)
![Course](https://img.shields.io/badge/Bennett_University-2026CSAE100-1E3A8A?style=for-the-badge)

[Project Report (.pdf)](doc/NorthSpire%20Project%20Report.pdf) &bull; [Contributor Matrix](contributor.md) &bull; [Automated Test Suite](test_northspire.py)

</div>

Choosing the right hackathon teammates is often harder and more decisive than choosing a problem statement. Manual or random grouping frequently produces teams with duplicated technical skills, missing presentation or design roles, and clashing working styles. **NorthSpire** is a modular Python command-line system that collects structured technical profiles and responses from a 10-question psychometric compatibility quiz, applies Python set operations to detect skill coverage gaps and overlaps, and runs a constraint-aware combinatorial matching algorithm to generate ranked, well-balanced hackathon team recommendations.

> Developed at **Bennett University** — School of Computer Science Engineering and Technology for **Computational Thinking and Programming (`2026CSAE100`)**, Batch / Section **S-33** (Academic Year **2026–27**). Full academic documentation is compiled in [doc/NorthSpire Project Report.pdf](doc/NorthSpire%20Project%20Report.pdf), and detailed role ownership is documented in [contributor.md](contributor.md).

---

## Screenshots & Visual Showcase

### Main Role Selection & Psychometric Compatibility Assessment

<table>
  <tr>
    <td align="center" width="50%">
      <img src="media/main-menu.png" alt="NorthSpire Main Role Selection Menu" width="100%">
      <br><sub><b>Main Menu (<code>main.py</code>):</b> Startup record hydration from JSON, ASCII banner, and role routing for Participants and Organizers</sub>
    </td>
    <td align="center" width="50%">
      <img src="media/participant-quiz.png" alt="Compatibility Quiz Assessment and Profile Summary" width="100%">
      <br><sub><b>Quiz &amp; Profile Summary (<code>quiz.py</code>, <code>profiles.py</code>):</b> 10-question psychometric assessment, trait index bars, and registration confirmation</sub>
    </td>
  </tr>
</table>

### Organizer Skill Analytics & Ranked Team Recommendations

<table>
  <tr>
    <td align="center" width="50%">
      <img src="media/skill-analysis.png" alt="Team Skill and Compatibility Analysis Report" width="100%">
      <br><sub><b>Skill Analytics (<code>analysis.py</code>):</b> Individual strength profiling, collective 15-skill pool, essential role coverage, and pairwise overlap detection</sub>
    </td>
    <td align="center" width="50%">
      <img src="media/team-recommendations.png" alt="Ranked Hackathon Team Arrangement Recommendations" width="100%">
      <br><sub><b>Matching Engine (<code>matching.py</code>):</b> Top ranked multi-team partitions with composite compatibility percentages, lock-rule compliance, and gap checks</sub>
    </td>
  </tr>
</table>

### Automated Verification Suite

<p align="center">
  <img src="media/test-verification.png" alt="NorthSpire Automated Verification Suite Output" width="78%">
  <br><sub><b>Automated Verification (<code>test_northspire.py</code>):</b> End-to-end validation covering normal, boundary, lock-rule conflict, and invalid-input test cases</sub>
</p>

---

## Architecture & User Flow

<p align="center">
  <img src="media/user-flow.png" alt="NorthSpire End-to-End Flowchart" width="84%">
  <br><sub><b>End-to-End Flowchart:</b> JSON data loading, dual-role routing, input validation loops, compatibility scoring, and iterative organizer regeneration</sub>
</p>

<p align="center">
  <img src="media/module-architecture.png" alt="NorthSpire Four-Layer Module Design" width="88%">
  <br><sub><b>Four-Layer Module Architecture:</b> Input modules (<code>profiles.py</code>, <code>quiz.py</code>, <code>organizer.py</code>), JSON storage (<code>storage.py</code>), processing engine (<code>analysis.py</code>, <code>matching.py</code>), and export output</sub>
</p>

---

## How to Use

1. **Verify the installation** by running the automated test suite from the project root:
   ```bash
   python test_northspire.py
   ```
2. **Load realistic demo data** (optional — populates 10 pre-built participant profiles into `participants_data.json`):
   ```bash
   python seed_data.py
   ```
3. **Launch the interactive application**:
   ```bash
   python main.py
   ```
4. **Select a role**:
   - Choose **`[1] Participant`** to complete the 6-step profile registration and 10-question compatibility quiz.
   - Choose **`[2] Organizer`** to inspect the roster, run set-based skill coverage analytics, configure team size and immutable lock rules, compare ranked team suggestions, and export finalized teams to `generated_teams.json`.

---

## Features

### Participant Registration & Input Validation (`profiles.py`, `models.py`)
- Six-step guided CLI onboarding capturing **full name**, **technical skills** (1–5 from 15 `VALID_SKILLS`), **domain interests** (1–3 from 10 `VALID_INTERESTS`), **experience level** (`Beginner` to `Expert`), **preferred roles** (1–3 from 10 `VALID_ROLES`), and **working preference** (`Remote`, `In-Person`, or `Hybrid`).
- Enforces sanitization (`strip()`, `title()`, `isalpha()` checks for names) and bounded numeric input loops so malformed entries never crash the session.
- Schema validation via `validate_participant_data()` verifies every field type, allowed value, and `[0.0, 1.0]` quiz range before acceptance.

### 10-Question Psychometric Compatibility Quiz (`quiz.py`)
- Evaluates five behavioral dimensions with two weighted questions each:
  - `communication` (Communication Style)
  - `problem_solving` (Problem Solving Approach)
  - `leadership` (Leadership Synergy)
  - `work_habits` (Work Habits & Routine)
  - `collaboration` (Collaboration Style)
- Converts responses into normalized floating-point trait scores (`0.0` to `1.0`) and renders visual progress bars and trait tiers (`Strong`, `Balanced`, `Developing`).

### Set-Based Skill Coverage & Gap Analysis (`analysis.py`)
- Uses Python **set union (`|`)**, **set intersection (`&`)**, and **set difference (`-`)** against `ESSENTIAL_ROLES = {"Frontend Developer", "Backend Developer", "UI/UX Designer", "Presenter"}`.
- Identifies each participant's strongest behavioral trait and recommends an optimal technical/team role (`analyse_individual()`).
- Computes collective unique skills, essential role coverage percentage, missing role warnings (`skill_gaps`), and pairwise skill redundancies (`detect_overlaps()`).

### Combinatorial Team Matching & Scoring (`matching.py`)
- Explores up to `250` constraint-checked random partitions (`partition_into_teams()`), deduplicates team arrangements using canonical sorted tuple fingerprints, and ranks the top arrangements (`generate_teams()`).
- Evaluates every candidate team using a weighted composite formula across all pairwise combinations (`itertools.combinations`):
  - **Composite Team Score:** `(0.60 * Avg Pairwise Trait Compatibility) + (0.40 * Skill Balance Score)`
  - **Pairwise Compatibility:** `1.0 - mean(|trait1 - trait2|)`; applies a `-0.15` leadership-clash adjustment when two dominant leaders (`>= 0.8`) are paired and a `+0.10` bonus when members share the same work preference.
  - **Skill Balance Score:** Starts from essential role coverage (`0.0–1.0`), deducts `0.05` per excess overlapping pair beyond team size, and adds `+0.10` when a team spans at least `2` distinct experience levels.

### Organizer Dashboard & Lock Constraints (`organizer.py`)
- View the registered participant table, remove registrants by name, or inspect collective skill gap analytics across the entire participant pool.
- Define custom team sizes (`2` to `min(N, 6)`) and immutable tuple constraints:
  - **Lock Together:** Specified pairs must appear on the same team.
  - **Lock Apart:** Specified pairs must never be placed on the same team.
- Dynamically re-shuffle suggestions or adjust parameters before finalizing and exporting the chosen arrangement.

### Persistent JSON Storage & Error Resilience (`storage.py`, `ui_utils.py`)
- Persists participant records to `participants_data.json` with duplicate-name protection and exports finalized teams to `generated_teams.json`.
- Wraps I/O and user prompts in `try / except` blocks handling `FileNotFoundError`, `json.JSONDecodeError`, `ValueError`, `IndexError`, `IOError`, `PermissionError`, `EOFError`, and `KeyboardInterrupt`.

---

## File Structure

```text
North-Spire/
├── main.py                              # CLI entry point, ASCII banner & role selection loop
├── models.py                            # Domain constants, profile schema & validation rules
├── profiles.py                          # 6-step participant onboarding & input sanitization
├── quiz.py                              # 10-question psychometric quiz & trait visual readout
├── analysis.py                          # Set-based skill coverage, gap & overlap analytics
├── matching.py                          # Lock-rule filtering, partitioning & composite scoring
├── storage.py                           # JSON persistence, roster listing & team export
├── organizer.py                         # Organizer dashboard, lock rule wizard & regeneration
├── ui_utils.py                          # Cross-platform screen clearing, pauses & headers
├── seed_data.py                         # Demo seeder populating 10 diverse participant records
├── test_northspire.py                   # Automated verification suite (5 test scenarios)
├── participants_data.json               # Persistent participant database (JSON)
├── generated_teams.json                 # Exported final hackathon teams (JSON)
├── doc/
│   └── NorthSpire Project Report.pdf    # Completed Bennett University project report
├── media/                               # Project logo, CLI screenshots & architecture diagrams
├── TEMP/                                # Planning guide, reference draft & team task division
├── contributor.md                       # Detailed team roles, task division & file ownership
└── README.md                            # Project overview and technical documentation
```

---

## Verification & Test Summary

Executed after final implementation via `python test_northspire.py` (`5 / 5` automated checks passed):

| Test ID | Category | Input / Scenario | Observed Outcome | Status |
| --- | --- | --- | --- | --- |
| `Test 1` | Normal | Complete valid participant profile dictionary | `validate_participant_data()` returns `(True, "")` | Pass |
| `Test 2` | Normal | 2-member team covering Frontend and Backend roles | `analyse_skill_coverage()` detects `{'Presenter', 'UI/UX Designer'}` gaps | Pass |
| `Test 3` | Boundary | 4 participants partitioned at minimum `team_size = 2` | `generate_teams()` cleanly forms 2 teams of 2 members | Pass |
| `Test 4` | Special | 3-member candidate team checked against `lock_together` and `lock_apart` tuples | `check_lock_rules()` passes valid pair (`True`) and rejects conflict (`False`) | Pass |
| `Test 5` | Invalid | Profile with out-of-range quiz score (`communication = 1.5`) | Rejected with `"Quiz score for 'communication' must be between 0.0 and 1.0."` | Pass |

---

## Technical Notes

- **Zero External Dependencies:** Built exclusively with the Python standard library (`json`, `random`, `itertools`, `os`, `sys`).
- **Modular Architecture:** Strictly separated into four layers (Input, Storage, Processing, Output) so individual modules can be imported and tested independently without launching the interactive menu.
- **Verified Environment:** Tested on Python `3.15.2` (`.venv`) on Windows with UTF-8 terminal output.

---

## Contributors

Developed at **Bennett University** (`Computational Thinking and Programming — 2026CSAE100`, Batch `S-33`). Detailed module breakdowns and viva-ready ownership notes are documented in [contributor.md](contributor.md):

| Name | Enrollment No. | Role | Primary Module Ownership |
| --- | --- | --- | --- |
| **Aditi** | `S26CSEU2297` | Team Lead, Schema Architect & Organizer UI | `models.py`, `organizer.py`, `seed_data.py` |
| **Shubham Choudhary** | `S26CSEU2333` | Storage & Psychometric Assessment Specialist | `storage.py`, `quiz.py` |
| **Ayman Khan** | `S26CSEU2348` | User Experience & Input Validation Engineer | `profiles.py`, `main.py`, `ui_utils.py` |
| **Sargam Singh** | `S26CSEU2289` | Skill Analytics & Set Mathematics | `analysis.py` |
| **Janya Suri** | `S26CSEU2290` | Matching Algorithm, Combinatorics & Testing | `matching.py`, `test_northspire.py` |
