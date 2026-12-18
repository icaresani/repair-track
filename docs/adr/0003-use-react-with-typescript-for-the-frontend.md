# 0003. Use React with TypeScript for the frontend

Date: 2026-12-18

## Status

Accepted

## Context

The application needs a web interface for administrators, technicians and
customers. The frontend talks to the API through well-defined data shapes.

## Decision

We will build the frontend with React and TypeScript, using Vite as the
build tool.

## Consequences

- Static types catch many errors before the code runs and document the
  shape of the data returned by the API.
- React has a large ecosystem (routing, forms, i18n).
- TypeScript adds a learning curve and a compilation step.
