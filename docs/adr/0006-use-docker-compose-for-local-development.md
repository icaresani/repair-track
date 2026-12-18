# 0006. Use Docker Compose for local development

Date: 2026-12-18

## Status

Accepted

## Context

The project needs PostgreSQL, the backend and the frontend running
together. Installing and configuring each one by hand on every machine is
slow and leads to "it works on my machine" problems.

## Decision

We will use Docker Compose to run the whole stack locally with a single
command.

## Consequences

- Any developer can start the project with `docker compose up`.
- Development runs in an environment close to production (Linux).
- Docker must be installed, and it uses more resources than running the
  services directly.
