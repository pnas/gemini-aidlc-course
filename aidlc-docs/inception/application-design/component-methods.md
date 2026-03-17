# Component Methods - Ideation Portal

This document lists the high-level method signatures for the service layer and key component interfaces.

## 1. Idea Service (`services/idea.py`)

| Method | Description | Input | Output |
| :--- | :--- | :--- | :--- |
| `save_draft` | Stores idea details without making them public. | `user_id`, `data` | `Idea` object |
| `submit_idea` | Transitions a draft to a final submission. | `idea_id` | `Boolean` |
| `get_user_ideas` | Retrieves all ideas submitted by a specific user. | `user_id` | `QuerySet<Idea>` |

## 2. Evaluation Service (`services/evaluation.py`)

| Method | Description | Input | Output |
| :--- | :--- | :--- | :--- |
| `submit_evaluation` | Records a panel member's scores. | `panel_id`, `idea_id`, `scores` | `Evaluation` object |
| `is_independent` | Ensures evaluator hasn't seen other scores. | `user_id`, `idea_id` | `Boolean` |
| `calculate_aggregate` | Computes the average scores for an idea. | `idea_id` | `Dict (metrics)` |

## 3. Recognition Service (`services/recognition.py`)

| Method | Description | Input | Output |
| :--- | :--- | :--- | :--- |
| `rank_ideas` | Ranks all fully evaluated ideas. | None | `List<Idea>` |
| `finalize_top_three`| Marks the top 3 and triggers webhook. | `admin_id` | `List<Idea>` |

## 4. Integration Service (`integrations/webhook.py`)

| Method | Description | Input | Output |
| :--- | :--- | :--- | :--- |
| `send_notification` | Dispatches POST request to external URL. | `payload` | `Status Code` |
