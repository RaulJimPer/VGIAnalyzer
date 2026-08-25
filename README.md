# VGIAnalyzer

Data-processing and analytical-visualization system for the video-game industry.

Monorepo:

- `backend/` — Python (FastAPI, ETL, storage). Configure with `uv`.
- `web/` — TypeScript + React/Vite dashboard. Configure with `npm`.

## Quick start

### Backend
```bash
cd backend
uv sync
uv run fastapi dev src/api/main.py
uv run pytest
```

### Web
```bash
cd web
npm install
npm run dev
npm run test
```
