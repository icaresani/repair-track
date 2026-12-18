# 0001. Use FastAPI for the backend

Date: 2026-12-18

## Status

Accepted

## Context

RepairTrack needs a REST API that serves the React frontend. The team
already works with Python, and the API must validate input strictly and be
easy to document and test.

## Decision

We will build the backend with FastAPI.

## Consequences

- Request and response validation comes from Pydantic models.
- OpenAPI documentation is generated automatically at `/docs`.
- Async support is available if it is needed later.
- FastAPI is less "batteries included" than Django: authentication, admin
  and migrations must be added explicitly (e.g. SQLAlchemy and Alembic).
