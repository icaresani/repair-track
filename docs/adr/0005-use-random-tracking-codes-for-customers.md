# 0005. Use random tracking codes for customers

Date: 2026-12-18

## Status

Accepted

## Context

Customers must be able to check the status of their order without creating
an account. If they used the order number, which is sequential, anyone
could guess other numbers and see other customers' orders (IDOR).

## Decision

Each order gets a random tracking code generated with a cryptographically
secure generator (`secrets`). Customers use this code to check their order.

## Consequences

- Tracking codes cannot be guessed from other orders.
- The public tracking page shows only the minimum information needed.
- The tracking endpoint is rate limited to make brute force impractical.
- If a customer loses the code, the shop must give it to them again.
