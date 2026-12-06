# PRD: <feature name>

**Status:** Draft | Approved  ·  **Owner:** pm agent  ·  **Approver:** <human>  ·  **Date:** <yyyy-mm-dd>

## 1. Problem
<One sentence: who has the problem, what hurts, evidence.>

## 2. Success metrics
| Type | Metric | Baseline | Target |
|---|---|---|---|
| North star | | | |
| Guardrail | | | |

## 3. Users and jobs to be done
| Persona | Job to be done |
|---|---|

## 4. Scope
- **In:**
- **Out:**
- **Later:**

## 5. As-is process
<Skip if nothing exists today.>

```mermaid
flowchart LR
    A[Request arrives] --> B[Waits in queue]:::pain --> C[Manual check]:::pain --> D{Valid?}
    D -- yes --> E[Done]
    D -- no --> F[Rework]:::pain --> C
    classDef pain fill:#fde2e2,stroke:#c2410c
```

## 6. To-be process
```mermaid
flowchart LR
    subgraph User
        U1([Start]) --> U2[Submit request]
    end
    subgraph System
        S1{Input valid?}
        S2[Process automatically]
        S3([Done])
    end
    subgraph Reviewer["Human reviewer"]
        H1[Review exception]
    end
    U2 --> S1
    S1 -- yes --> S2 --> S3
    S1 -- no --> U2
    S2 -- "error / low confidence" --> H1 --> S3
```

| As-is step | To-be step | What changed | Metric impact |
|---|---|---|---|

## 7. User stories and acceptance criteria
### US-1: As a <user>, I want <action>, so that <outcome>
- AC-1: Given ..., when ..., then ...

## 8. Scenarios and edge cases
| ID | Category | Scenario | Trigger / input | Expected behaviour | Priority | Story |
|---|---|---|---|---|---|---|
| SC-1 | Happy path | | | | P0 | US-1 |
| SC-2 | Input edge case | | | | P1 | US-1 |
| SC-3 | Failure and recovery | | | | P0 | US-1 |

## 9. Non-functional requirements
| Area | Requirement |
|---|---|
| Scalability | |
| Performance | |
| Reliability | |
| Security | |
| Privacy & compliance | |
| Observability | |
| Accessibility | |
| Cost | |
| Compatibility | |
| Operability | |
| AI quality | |

## 10. Data and API sketch

## 11. Risks and assumptions
| Risk / assumption | Likelihood | Impact | How we test it |
|---|---|---|---|

## 12. Open questions
- [ ] (blocking) ...

## 13. Release plan
| Release | Contents | Metric that unlocks the next step |
|---|---|---|
