# GyanGuru v2.0 Release Changelog

## Milestone 1: Signal & Synapse UI/UX Redesign
- **Design System**: Replaced generic indigo theme with a deep charcoal-navy canvas (`#0A0E14`), bioluminescent teal (`#2DD4BF`) and violet (`#8B5CF6`) signal accents, and warm off-white parchment typography (`#F3F4F6`).
- **Signature Interaction**: Introduced Synapse Pulse animated node loader during AI content generation.
- **Theme Switcher**: Added dark/light mode toggle saved in user `localStorage`.
- **Accessibility & Motion**: Implemented `:focus-visible` outline rings, ARIA live regions for notifications, and `prefers-reduced-motion` fallbacks.

## Milestone 2: Persistence Layer & Response Caching (SQLAlchemy)
- **Database Architecture**: Created SQLite database schema (`gyanguru.db`) using SQLAlchemy with `Generation`, `FollowUpMessage`, and `Quiz` models.
- **Response Caching & Dedup**: Implemented TTL cache lookup in `utils/cache.py` hashing `(topic, modality, length)` tuples to eliminate redundant Gemini API calls and reduce cost/latency.
- **Observability**: Logged `cache_hit` and `cache_miss` metrics.

## Milestone 3: Learning History & Analytics Dashboard
- **History Portal**: Built `/history` template and REST API endpoint (`/api/history`) listing past generations filterable by modality and topic.
- **Analytics Metrics**: Rendered total generations count, cache hit rate percentages, and learning streak indicators.

## Milestone 4 & 5: Active-Recall Quizzes & Contextual Follow-up Q&A
- **Active Recall**: Added automatic 3-question MCQ generator (`utils/quiz_utils.py`) with instant in-browser scoring.
- **Contextual Follow-ups**: Enabled "Ask GyanGuru" thread allowing learners to ask follow-up questions scoped to previous explanations.

## Milestone 6 & 7: Unified PDF Study Pack Export & Health Monitoring
- **PDF Exporter**: Built `utils/pdf_utils.py` using `ReportLab` to bundle text explanations, Python code, and audio scripts into a single printable PDF study pack.
- **Observability Endpoint**: Added `/api/health` monitoring route returning database status, cache metrics, and API availability.
- **Automated Tests**: Created Pytest test suite (`tests/test_app.py`) verifying health checks, caching logic, API routes, and AST dependency parsing.
