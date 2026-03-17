# Business Rules - Portal Unit

## 1. Scoring Logic
**Rule ID**: BR-SCORE-01
**Description**: Calculate the aggregate score for an Idea using a weighted average of all submitted evaluations.
- **Weights**:
    - **Impact**: 50% (0.5)
    - **Innovation**: 30% (0.3)
    - **Feasibility**: 20% (0.2)
- **Formula**: `Final Score = Average((Impact * 0.5) + (Innovation * 0.3) + (Feasibility * 0.2))` across all panel members.

## 2. Independent Assessment Access
**Rule ID**: BR-AUTH-01
**Description**: Prevent panel members from seeing results before their work is complete.
- **Constraint**: If a User with the role `PANEL_MEMBER` has any assigned Ideas with status `UNDER_REVIEW` that they have not yet evaluated, the "Leaderboard" and "Analytics" pages must be inaccessible.
- **Action**: Redirect to "My Reviews" with a message: "Complete pending evaluations to view results."

## 3. Submission Constraints
**Rule ID**: BR-SUB-01
- **Constraint**: An Idea cannot be submitted if any of the mandatory fields (Title, Description, Impact) are empty.
- **Constraint**: Only ideas in `DRAFT` status can be edited by the Submitter.

## 4. Recognition Trigger
**Rule ID**: BR-REC-01
- **Constraint**: Only an `ADMIN` can finalize the recognition cycle.
- **Action**: Selecting the "Trigger Recognition" action must lock all evaluations for the top 3 ideas and dispatch the external webhook.

## 5. Webhook Payload
**Rule ID**: BR-INT-01
- **Format**: JSON POST
- **Payload Structure**:
```json
{
  "event": "IDEA_RECOGNITION",
  "rank": 1,
  "title": "String",
  "submitter": "String",
  "category": "String",
  "score_breakdown": {
    "total": 9.5,
    "feasibility": 8.0,
    "impact": 10.0,
    "innovation": 9.0
  },
  "link": "URL"
}
```
