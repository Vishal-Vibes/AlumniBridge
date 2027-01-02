# Module workspaces

Create one directory per allocated module: `m01` through `m10`. Each module owns its own frontend, backend and database folders.

Suggested structure:

```text
modules/
  m01/
    README.md
    frontend/
    backend/
    database/
    tests/
    docs/
  ...
  m10/
```

Do not move or overwrite existing application code to match this suggestion. If the repository already has a module layout, document the mapping first. Each module README should name its owner, boundaries, dependencies and run/test commands.
