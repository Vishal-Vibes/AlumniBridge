# AlumniBridge design system

The TCE Connect light-theme reference is the approved visual baseline for AlumniBridge. The canonical tokens live in `shared/design-system/tokens.css`; the frontend imports that file rather than maintaining a second palette.

## Palette

| Token | Value | Use |
|---|---|---|
| Primary maroon | `#931F1F` | Brand and primary actions |
| Dark maroon | `#391313` | Foreground text and strong emphasis |
| Gold | `#FFBF00` | Restrained highlights and secondary emphasis |
| Off-white | `#FAFAFA` | Main page canvas |
| White | `#FFFFFF` | Cards, navigation and elevated surfaces |
| Light maroon | `#F6EBEB` | Supporting surfaces and soft highlights |

## Visual rules

- Use a white top navigation with restrained maroon branding and clear primary actions.
- Use an off-white page canvas, white cards, subtle borders and soft shadows.
- Use maroon for primary buttons and important actions.
- Use gold sparingly for highlights, badges and secondary emphasis. Do not use gold for long text; check contrast before using it as a text background.
- Use dark-maroon headings/body text and light-maroon supporting surfaces.
- Keep cards rounded, spacing consistent, metadata compact and layouts responsive.
- Keep form labels explicit, keyboard focus visible, and hover, active, disabled, loading, empty, error and success states distinguishable without color alone.

## Implementation

- Import the shared CSS tokens from `shared/design-system/tokens.css`.
- Use semantic variables; avoid hard-coded palette values in components.
- Tailwind brand, accent, canvas and surface colors resolve through the same CSS variables.
- Keep the existing frontend type hierarchy until a coordinated typography revision is reviewed; the TCE reference primarily defines color and layout treatment.
- Treat the supplied video as a visual reference, not as permission to copy its source code or assets.

## Current implementation boundary

The repository currently contains a shared landing page and authentication UI. Most module routes are placeholders, and the module folders are primarily ownership/readme scaffolds. Applying the design tokens standardizes existing screens; it does not make the nine placeholder routes functional modules.
