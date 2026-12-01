# Security notes

2026-12-01

- `GET /recipes` – 200 OK, returns all recipes including ones with `"is_public": false`.
- `DELETE /recipes/1` – 204 No Content, recipe 1 removed from `GET /recipes` results.
- `PATCH /recipes/2` – 200 OK, recipe 2 title changed as an anonymous requester.