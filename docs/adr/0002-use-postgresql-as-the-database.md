# 0002. Use PostgreSQL as the database

Date: 2026-12-18

## Status

Accepted

## Context

The system stores related data (customers, devices, orders, quotes, events)
that must stay consistent, and several users work on it at the same time.
SQLite was enough for earlier single-user projects but does not handle
concurrent writes well.

## Decision

We will use PostgreSQL as the relational database.

## Consequences

- Foreign keys, constraints and transactions keep the data consistent.
- It handles concurrent users and is the usual choice in production.
- It requires a running database server, which Docker Compose provides
  (see ADR 0006).
