# BU-Assist: RAG-Grounded Campus Helpdesk Assistant

**BU-Assist** is a Retrieval-Augmented Generation (RAG) campus helpdesk assistant built for Bennett University students. It retrieves verified rules from official university policy PDFs (academic regulations, attendance rules, examinations, fee structures, and hostel guidelines), normalizes ambiguous student queries, and generates grounded answers with inline `[Document Name, Section]` citations—or explicitly refuses when a policy is missing from the knowledge base.

---

## Developer Details

* **Project Title:** BU-Assist: RAG-Grounded Campus Helpdesk Assistant
* **Course / Milestone:** SCSE4041 Mini Project — Milestone 2
* **Developer (Solo):** Ansh Mohan (`S24CSEU2614`)
* **Repository Link:** `https://github.com/anshsinhaaa8-cyber/bu-assist-rag`
* **Prototype Link:** [gemini.google.com/customize/skills](https://gemini.google.com/customize/skills)

---

## Repository Structure

```text
bu-assist-rag/
├── README.md                      # Project overview, setup steps, developer info, and prototype link
├── CHANGELOG.md                   # Dated log of changes made since Milestone 1
├── prompts/
│   ├── v1/                        # Baseline single-prompt draft
│   ├── v2/                        # Added inline citation rules and refusal guardrails
│   ├── v3/                        # Added few-shot examples and low-temperature formatting
│   └── final/
│       ├── P1.txt                 # Final Prompt 1: Query Normalizer & Ambiguity Detector
│       └── P2.txt                 # Final Prompt 2: Grounded Policy Answerer & Refusal Guard
├── code/
│   ├── app.py                     # Streamlit chat UI and RAG orchestration
│   ├── ingest.py                  # Policy PDF chunking and vector store indexing
│   └── requirements.txt           # Python dependencies
├── test-data/
│   ├── test_inputs.json           # 10 test cases (Normal, Edge, and Invalid inputs)
│   └── test_outputs.json          # Saved model outputs and Pass/Fail evaluation logs
└── docs/
    ├── architecture.png
