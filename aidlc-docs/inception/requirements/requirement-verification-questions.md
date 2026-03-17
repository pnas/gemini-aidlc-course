# Requirements Verification Questions

Please answer the following questions to clarify the requirements for the **Ideation Portal**.
Write your answers directly in this file after the `[Answer]:` tags.

---

### 1. Technology Stack
We need to define the core technologies for the application.
**Question:** Do you have specific technology preferences?

A) **Node.js + React (Recommended)**: Node.js (Express) backend, React (Vite) frontend, SQLite database. Good for rapid prototyping and modern web standards.
B) **Python + React**: Python (FastAPI/Flask) backend, React frontend. Good if you prefer Python for analytics/backend.
C) **Full Python**: Django or Flask with server-side templates. Simpler single-language stack.
D) **Other**: (Please specify)

[Answer]: 
C
---

### 2. Authentication & User Management
**Question:** How should users identify themselves and log in?

A) **Simple/Mock Auth**: Dropdown or simple username entry to switch roles (Easiest for testing/prototype).
B) **Local Auth**: Email/Password registration and login with secure sessions/JWT.
C) **Single Sign-On (SSO)**: Simulate or integrate enterprise SSO (OIDC/SAML) - *More complex*.

[Answer]: 
B
---

### 3. Roles & Permissions
You mentioned "Employees" and "Panel Members".
**Question:** Do we also need an **Admin** role?
*Admins typically manage the system, assign panel members, and oversee the process.*

A) **Yes**, add an Admin role to manage users/panels.
B) **No**, panel members can self-manage or roles are pre-assigned in configuration.

[Answer]: 
A
---

### 4. Recognition System
**Question:** What specific actions constitute "formal acknowledgement" for the top 3 ideas?

A) **Digital Badge/Highlight**: Display prominently on the dashboard/leaderboard (In-app only).
B) **Email Notification**: Send automated emails to winners and organization.
C) **External Trigger**: Webhook to external system (e.g., Slack/Teams message).

[Answer]: 
C
---

### 5. Deployment Target
**Question:** Where do you intend to deploy this application initially?

A) **Local Machine**: Run everything locally for development/demo.
B) **Cloud Run (GCP)**: Deploy as containerized services (Web + API).
C) **AWS/Azure/Other**: (Please specify)

[Answer]: 
B