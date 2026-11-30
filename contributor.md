# Contributors — NorthSpire

This document lists the project team for **NorthSpire: Intelligent Hackathon Team Formation System** (`Bennett University`, Course `2026CSAE100`, Batch / Section `S-33`, Academic Year `2026–27`) and outlines how implementation and documentation responsibilities are divided across the codebase.

## Team Overview

| Name | Enrollment No. | Role | Primary Ownership |
| --- | --- | --- | --- |
| **Aditi** | `S26CSEU2297` | Team Lead, Schema Architect & Organizer Workflow | `models.py`, `organizer.py`, `seed_data.py`, report coordination |
| **Shubham Choudhary** | `S26CSEU2333` | Storage & Psychometric Assessment Specialist | `storage.py`, `quiz.py` |
| **Ayman Khan** | `S26CSEU2348` | User Experience & Input Validation Engineer | `profiles.py`, `main.py`, `ui_utils.py` |
| **Sargam Singh** | `S26CSEU2289` | Skill Analytics & Set Mathematics | `analysis.py` |
| **Janya Suri** | `S26CSEU2290` | Algorithmic Optimization, Combinatorics & Testing | `matching.py`, `test_northspire.py` |

---

## Task Division

### 1. Aditi (`S26CSEU2297`) — Team Lead, Data Modeling & Organizer Control Panel

- **Core Data Schemas & Validation (`models.py`)**
  - Define domain reference constants: `VALID_SKILLS` (15 skills), `VALID_INTERESTS` (10 domains), `VALID_ROLES` (10 roles), `EXPERIENCE_LEVELS` (levels 1–4), `WORK_PREFERENCES` (`Remote`, `In-Person`, `Hybrid`), and `ESSENTIAL_ROLES` (`Frontend Developer`, `Backend Developer`, `UI/UX Designer`, `Presenter`).
  - Implement `create_participant_profile()` to construct normalized participant record dictionaries.
  - Implement `validate_participant_data()` to enforce required keys, non-empty strings/lists, valid skill memberships, experience bounds, work preferences, and `[0.0, 1.0]` numeric quiz score validation.
- **Organizer Workflow & Dashboard (`organizer.py`)**
  - Build `get_team_size()` with bounded validation (`2` to `min(num_participants, 6)`).
  - Build `get_lock_rules()` to let organizers register immutable `(name1, name2)` tuple rules for `lock_together` and `lock_apart` constraints while preventing self-pairing or out-of-range indices.
  - Implement `manage_participants_menu()`, `_run_team_generation()`, and `organizer_menu()` supporting roster viewing, participant removal, collective skill analysis, iterative regeneration/re-tuning, and team export.
- **Demo Dataset & Report Coordination (`seed_data.py`, `doc/NorthSpire Project Report.pdf`)**
  - Maintain 10 realistic sample participant records in `seed_data.py` for instant system demonstration.
  - Coordinate overall team workflow and author report **Section 1 (Problem Statement)**, **Section 2 (Project Objectives)**, and **Section 4 (Algorithm & Flowchart)**.

---

### 2. Shubham Choudhary (`S26CSEU2333`) — Storage Layer & Psychometric Quiz Engine

- **JSON Data Persistence & Export (`storage.py`)**
  - Implement `load_participants()` and `save_participants()` backed by `participants_data.json` with resilient `try / except` handling for `FileNotFoundError`, `json.JSONDecodeError`, `IOError`, and `PermissionError`.
  - Implement `add_participant()` (case-insensitive duplicate prevention), `remove_participant()`, and formatted tabular listing in `list_all_participants()`.
  - Implement `export_teams()` to serialize finalized team rosters with member skills, roles, experience levels, and work preferences into `generated_teams.json`.
- **10-Question Psychometric Quiz (`quiz.py`)**
  - Design `QUIZ_QUESTIONS` covering 5 behavioral dimensions (2 weighted questions per dimension): `communication`, `problem_solving`, `leadership`, `work_habits`, and `collaboration`.
  - Implement `run_quiz()` with live progress bars, trait labels, and `A/B/C/D` validation loops returning averaged `0.0–1.0` trait scores.
  - Implement `display_quiz_results()` to render normalized trait bars, tier classifications (`Strong`, `Balanced`, `Developing`), and the overall trait index.
- **Report Contribution**
  - Author report **Section 3 (Main Features / Modules)** and **Section 5 (File Handling & Exception Handling)**.

---

### 3. Ayman Khan (`S26CSEU2348`) — User Experience, Input Validation & CLI Entry Point

- **Interactive Registration & Sanitization (`profiles.py`)**
  - Implement `display_options()`, `get_valid_name()` (`strip()`, `title()`, alphabetic validation), `select_multiple()` (comma-separated multi-select with duplicate deduplication and max-item enforcement), and `select_single()`.
  - Implement `_run_step()` and `create_full_profile()` orchestrating the 6-step participant onboarding flow, quiz execution, score review, and final confirmation screen.
- **Application Entry Point & Terminal UX (`main.py`, `ui_utils.py`)**
  - Build `display_banner()` and the main role selection loop (`main()`) routing between Participant Registration (`_register_participant`), Organizer Session (`organizer_menu`), and safe exit.
  - Wrap execution paths in `_run_safe()` to handle `KeyboardInterrupt` and unexpected runtime exceptions cleanly without crashing.
  - Provide cross-platform console helpers in `ui_utils.py` (`clear_screen()`, `pause()`, `print_screen_header()`).
- **Report Contribution**
  - Author report **Section 5 (Variables, Data Types, Conditional Statements, and Loops)**.

---

### 4. Sargam Singh (`S26CSEU2289`) — Skill Analytics & Set Mathematics

- **Individual & Team Skill Analysis (`analysis.py`)**
  - Implement `analyse_individual()` to identify each participant's highest-scoring psychometric trait and recommend an optimal team role based on technical skills and leadership score.
  - Implement `analyse_skill_coverage()` using Python **set operations**:
    - **Union (`|` / `.update()`)** to aggregate collective team skills and roles without duplication.
    - **Intersection (`&`)** against `ESSENTIAL_ROLES` to compute covered core competencies and coverage score.
    - **Difference (`-`)** against `ESSENTIAL_ROLES` to surface missing essential hackathon roles (`skill_gaps`).
  - Implement `detect_overlaps()` to identify shared skills across every member pair via set intersection.
  - Build `print_analysis_report()` to present individual breakdowns, unique skill pool counts, coverage percentages, competency gap warnings, and redundancy summaries.
- **Report Contribution**
  - Author report **Section 5 (Lists / Tuples / Sets / Dictionaries)** and **Section 6 (Skill Coverage & Gap Analysis)**.

---

### 5. Janya Suri (`S26CSEU2290`) — Combinatorial Matching Engine & Verification Suite

- **Constraint Filtering & Multi-Factor Scoring (`matching.py`)**
  - Implement `check_lock_rules()` to enforce immutable `(p1, p2)` tuple constraints for both `lock_together` and `lock_apart` rules before expensive scoring.
  - Implement `calculate_pairwise_compatibility()` using normalized mean trait distance (`1.0 - avg_diff`), a `-0.15` leadership-conflict penalty when both members score `>= 0.8` in leadership, and a `+0.10` shared work-preference bonus.
  - Implement `calculate_skill_balance_score()` combining essential role coverage, an overlap redundancy penalty (`-0.05` per excess shared-skill pair), and a `+0.10` mixed-experience bonus (`>= 2` experience levels).
  - Implement `calculate_team_compatibility()` over `itertools.combinations(team_members, 2)` using the composite formula `0.60 * avg_pairwise + 0.40 * skill_balance`.
  - Implement `partition_into_teams()`, `generate_teams()` (250-iteration randomized exploration with sorted tuple fingerprint deduplication and descending ranking), and `display_team_suggestions()`.
- **Automated Verification Suite (`test_northspire.py`)**
  - Implement `run_tests()` verifying 5 core scenarios (`Test 1` normal profile validation, `Test 2` set-difference gap detection, `Test 3` boundary minimum team size `= 2`, `Test 4` lock-rule conflict detection, and `Test 5` invalid out-of-range quiz score rejection).
- **Report Contribution**
  - Author report **Section 6 (Computational Feature & Scoring Formulae)** and **Section 8 (Testing Matrix)**.

---

## File Ownership Summary

| File | Contributor(s) | Area |
| --- | --- | --- |
| `models.py` | Aditi | Domain constants, schema factory & data validation |
| `organizer.py` | Aditi | Organizer control panel, lock rule wizard & regeneration flow |
| `seed_data.py` | Aditi | Sample participant dataset seeder (10 profiles) |
| `storage.py` | Shubham Choudhary | JSON persistence, roster CRUD & final team export |
| `quiz.py` | Shubham Choudhary | 10-question psychometric quiz & trait index display |
| `profiles.py` | Ayman Khan | Interactive 6-step registration & input sanitization |
| `main.py` | Ayman Khan | CLI entry point, banner & role selection menu |
| `ui_utils.py` | Ayman Khan | Terminal screen clearing, pauses & boxed headers |
| `analysis.py` | Sargam Singh | Individual profiling & set-based coverage/gap/overlap analysis |
| `matching.py` | Janya Suri | Lock-rule filtering, partitioning & composite compatibility scoring |
| `test_northspire.py` | Janya Suri | Automated 5-case verification suite |
| `participants_data.json` | Team (generated) | Persistent participant profile records |
| `generated_teams.json` | Team (generated) | Finalized exported hackathon teams |
| `doc/NorthSpire Project Report.pdf` | Full Team | Completed Bennett University mini-project report |
| `README.md` & `contributor.md` | Full Team | Repository documentation, visual showcase & ownership matrix |
