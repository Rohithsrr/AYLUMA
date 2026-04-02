# AY LUMA - Smart Vehicle Pooling MVP

Production-ready MVP for AY LUMA with React + Tailwind frontend, FastAPI backend, PostgreSQL, Firebase OTP auth, Razorpay payments, and matching logic.

## Architecture

- **Frontend**: React (Vite), Tailwind CSS, Firebase OTP login, mobile-first pages.
- **Backend**: FastAPI, SQLAlchemy ORM, JWT session tokens after Firebase ID token verification.
- **Database**: PostgreSQL (Supabase-compatible connection string).
- **Payments**: Razorpay order creation + signature verification.
- **Maps**: API placeholders for Google Maps integration and coordinates-based matching.
- **Deployment**: Dockerfiles for frontend/backend + docker-compose.

## Backend Features

- Authentication via `/api/v1/auth/firebase-login`.
- Users profile and rides count/rating.
- Driver ride creation and listing.
- Rider search and request-to-join flow.
- Distance + time-window based matching (`±15 min`, configurable radius).
- Razorpay create/verify payment endpoints.
- Reviews + average rating updates.
- Notifications API scaffolding.
- Admin APIs: users, rides, analytics.
- AI-like logic:
  - Suggested rides from search history.
  - Distance-based price recommendation.
  - Peak slot detection heuristic.

## Folder Structure

```txt
backend/
  app/
    core/
    db/
    models/
    routes/
    schemas/
    services/
frontend/
  src/
    api/
    components/
    contexts/
    pages/
    utils/
```

## Local Setup

### 1) Clone and configure

```bash
cp .env.example .env
# Fill real Firebase, Razorpay, and DB values
```

Add Firebase service account JSON for backend and set `FIREBASE_CREDENTIALS_PATH`.

> For local MVP testing without external credentials, keep `FIREBASE_MOCK_MODE=true` and `RAZORPAY_MOCK_MODE=true` in `.env`.

### 2) Run with Docker

```bash
docker compose up --build
```

- Backend: `http://localhost:8000`
- Frontend: `http://localhost:5173`

### 3) Run manually (without Docker)

#### Backend

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

To test auth quickly in mock mode:

```bash
curl -X POST http://localhost:8000/api/v1/auth/firebase-login \
  -H 'Content-Type: application/json' \
  -d '{"id_token":"mock:+911234567890","name":"Demo User"}'
```

#### Frontend

```bash
cd frontend
npm install
npm run dev
```

## API Notes

- Use `Authorization: Bearer <jwt>` for protected endpoints.
- JWT is generated after Firebase ID token validation.
- Ride matching sorts by nearest combined source+destination distance then lower price.

## Production Readiness Notes

- Replace permissive CORS with explicit domains.
- Add role-based admin authorization.
- Use Alembic migrations instead of `create_all` for production.
- Add test suite (pytest + integration tests).
- Add observability (structured logging, tracing, metrics).

## Supabase

Use Supabase Postgres URI in `DATABASE_URL`.

Example format:

```txt
postgresql+psycopg2://postgres:<password>@<host>:5432/postgres
```
