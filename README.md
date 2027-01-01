# AlumniBridge

**An Intelligent Alumni–Student Connect & Mentorship Platform**

AlumniBridge is one integrated full-stack application for students, alumni mentors and faculty/admins. This repository provides a shared foundation and ten independently owned modules.

## Project status
This branch establishes the application scaffold, shared design system, Flask API foundation, authentication baseline, module boundaries and development documentation. Module-specific workflows remain to be implemented and tested end-to-end by their owners.

## Stack
- Frontend: React + Vite, React Router, Axios, Tailwind CSS, Lucide React, Recharts
- Backend: Python, Flask, Flask-CORS, Flask-SQLAlchemy, Flask-Migrate, Flask-JWT-Extended
- Database: PostgreSQL
- AI/data: scikit-learn, pandas, NumPy; optional Sentence Transformers and approved LLM integration

## Repository layout
```text
frontend/                 React application and shared UI
  src/app/                App shell and routing
  src/components/         Shared reusable components
  src/modules/            Ten module-owned frontend areas
  src/styles/             Global styles and design tokens
backend/                  Flask application
  app/core/               Shared configuration, extensions and auth
  app/modules/            Ten module-owned backend areas
  migrations/             Alembic migration history (generated)
docs/                     Architecture, API, database and workflow docs
```

## Quick start
1. Copy `.env.example` to `.env` and configure PostgreSQL credentials and strong JWT secrets.
2. Backend: create/activate a virtual environment, then `pip install -r backend/requirements.txt`.
3. Create the PostgreSQL database and run migrations (see [backend/README.md](backend/README.md)).
4. Frontend: `cd frontend && npm install && npm run dev`.
5. Backend: `cd backend && python run.py`.

Frontend API base URL defaults to `http://localhost:5000/api/v1`.

## Module ownership
See [docs/MODULES.md](docs/MODULES.md) for the ten module boundaries and deliverables. Each owner is responsible for UI, API, persistence, validation, tests and documentation.

## Collaboration
Branch from `develop`, work only in the assigned module and open a PR into `develop`. Never commit secrets or real student/alumni personal data. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Safety and scope
Use synthetic sample data only. Matching is advisory and must never auto-assign students. Batch approval remains a faculty/HOD decision. Do not connect production college systems or deploy publicly without explicit college approval.
