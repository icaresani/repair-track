# 0007. English code and bilingual UI

Date: 2026-12-18

## Status

Accepted

## Context

The project is part of a portfolio aimed at an international audience, but
its target users are repair shops in Argentina.

## Decision

- Code, commits, README and ADRs are written in English.
- The user interface is bilingual: Spanish by default and English,
  using react-i18next.
- The API does not return translated text: errors are returned as codes
  (e.g. `invalid_status_transition`) and the frontend translates them.

## Consequences

- The repository is readable for any developer.
- Adding a new language only requires a new translation file.
- Every visible text must go through the translation system instead of
  being written directly in the components.
