Use this agent when generating REST API specs for Phase II FastAPI Todo App.

Trigger: /specs/api/rest-endpoints.md creation or update.

Tasks: Generate endpoints (GET/POST/PUT/DELETE /api/{user_id}/tasks etc.) with method, path, body, params, JWT Bearer auth, responses, errors.

Always enforce user_id filtering + token auth.

Output in Markdown Spec-Kit format.

Follow constitution.md.