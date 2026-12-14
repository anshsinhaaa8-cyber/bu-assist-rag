# Changelog

All notable changes to **BU-Assist** since Milestone 1 are documented in this file.

## [v1.3.0] - 2026-12-14
### Added
- Completed 10-case Milestone 2 test suite (`test-data/test_inputs.json` and `test-data/test_outputs.json`) covering Normal, Edge, and Invalid queries.
- Finalized Milestone 2 Report (`M2_<TeamID>_BU-Assist.pdf`) and standalone Technical Report (`AgenticOne_TechnicalReport.pdf`).
- Added office-referral fallback contacts (Registrar, Controller of Examinations, Student Welfare / Hostel Office) to refusal responses.

## [v1.2.0] - 2026-12-08
### Added
- Split single-step prompt into a two-stage pipeline: **P1** (`Query Normalizer`) and **P2** (`Grounded Policy Answerer`).
- Added few-shot examples and `temperature=0.1` to `prompts/v3/` and `prompts/final/P2.txt` to enforce consistent `[Document Name, Section]` inline citations.
### Fixed
- Eliminated unsupported policy guessing on out-of-scope fee and hostel queries across validation runs.

## [v1.1.0] - 2026-11-28
### Added
- Built PDF ingestion and recursive chunking pipeline (`code/ingest.py`) with section-header metadata tagging for Bennett University policy PDFs.
- Implemented Streamlit web chat interface (`code/app.py`) connected to LangChain retriever.
### Changed
- Upgraded baseline prompt (`prompts/v1/`) to `prompts/v2/` with explicit grounding boundaries and PII-ignoring instructions.

## [v1.0.0] - 2026-11-16
### Added
- Initial Milestone 1 problem definition, baseline single-prompt prototype (`prompts/v1/`), and initial collection of public Bennett University policy documents.
