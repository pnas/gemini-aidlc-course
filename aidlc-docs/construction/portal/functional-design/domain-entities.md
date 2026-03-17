# Domain Entities - Portal Unit

## 1. User Entity (Persona: Employee, Panel Member, Admin)
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | UUID | Unique identifier. |
| `email` | String | Unique email used for login. |
| `full_name` | String | User's display name. |
| `role` | Enum | `EMPLOYEE`, `PANEL_MEMBER`, `ADMIN`. |

## 2. Idea Entity (Persona: Employee)
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | UUID | Unique identifier. |
| `submitter` | Reference | Link to the User (Employee). |
| `title` | String | Short title of the idea. |
| `description`| Text | Detailed explanation. |
| `category` | String | e.g., Product, Process, Culture. |
| `impact` | Text | Description of expected benefits. |
| `status` | Enum | `DRAFT`, `SUBMITTED`, `UNDER_REVIEW`, `RECOGNIZED`. |
| `created_at` | DateTime | Auto-timestamp. |
| `final_score` | Decimal | Aggregated score (calculated). |

## 3. Evaluation Entity (Persona: Panel Member)
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | UUID | Unique identifier. |
| `idea` | Reference | Link to the Idea being evaluated. |
| `evaluator` | Reference | Link to the User (Panel Member). |
| `feasibility`| Integer | Score 1-10. |
| `impact` | Integer | Score 1-10. |
| `innovation` | Integer | Score 1-10. |
| `comments` | Text | Optional qualitative feedback. |
| `submitted_at`| DateTime | Timestamp of score submission. |

## 4. Webhook Log Entity (Persona: Automation System)
| Field | Type | Description |
| :--- | :--- | :--- |
| `id` | UUID | Unique identifier. |
| `idea` | Reference | Link to the recognized Idea. |
| `payload` | JSON | Exact data sent to the webhook. |
| `status_code`| Integer | Response from the external system. |
| `timestamp` | DateTime | When the trigger occurred. |
