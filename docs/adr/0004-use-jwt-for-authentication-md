# 0004. Use JWT for authentication

Date: 2026-12-18

## Status

Accepted

## Context

Staff users (administrators and technicians) must log in, and each request
must identify the user and their role to enforce permissions (RBAC).

## Decision

We will authenticate staff users with JSON Web Tokens (JWT) signed by the
backend. Passwords are stored hashed with bcrypt.

## Consequences

- The API is stateless: each request carries its own token.
- Tokens have a short expiration time to limit the damage if one leaks.
- A JWT cannot be revoked before it expires without extra mechanisms
  (e.g. a deny list), which is accepted for the first version.
- The signing secret must stay out of the repository (`.env`).
