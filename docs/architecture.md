# BU-Assist System Architecture

```mermaid
flowchart TD
    A[Student Query] --> B[Stage 1: P1 Query Normalizer & Ambiguity Detector]
    B --> C{Ambiguous?}
    C -- Yes --> D[Generate Clarifying Question + Normalized Query]
    C -- No --> E[Normalized Keyword Query]
    D --> F[Stage 2: FAISS Vector Retriever Top-K Policy Chunks]
    E --> F
    F --> G{Relevant Policy Found?}
    G -- Yes --> H[Stage 3: P2 Grounded Policy Answerer with Inline Citations]
    G -- No --> I[Refusal Guard + Bennett University Office Referral]
