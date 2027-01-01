# Shared frontend component contract

## Shared UI library
Place generic components in frontend/src/components/ui and domain-neutral form/table/feedback components in their respective folders.

Required shared primitives:
- Button: primary, secondary, ghost, danger; loading/disabled states.
- Input, Select, Textarea: labels, help text, validation and accessible error association.
- Card, Badge, Modal/Drawer, Tabs, Table, Pagination.
- Alert/Toast, EmptyState, Skeleton/Spinner, ConfirmDialog.
- AppHeader, Sidebar, PageHeader, Breadcrumbs (owned by app shell).

## Rules
- Use design tokens; no local competing palette or typography.
- Prefer composition and props over copied component implementations.
- Keyboard accessible, visible focus, semantic HTML and responsive behavior.
- Do not add a UI library without agreement.
- Module-specific components stay in their module folder.
- Include tests for interactive components and document breaking prop changes.
