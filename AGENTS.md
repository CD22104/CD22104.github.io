# Maintenance instructions

This repository is public. Treat privacy, factuality, and link provenance as release-blocking requirements.

## Privacy

- Never add private offers, private CVs, source scans, original full-resolution photographs, temporary extracts, local filesystem paths, credentials, cookies, tokens, phone numbers, home addresses, administrative identifiers, immigration or medical data, signatures, scholarship amounts, tuition information, or hidden sensitive text.
- Publish only purpose-built, metadata-stripped image derivatives and the sanitized public CV.
- Before every push, inspect tracked files, staged changes, image metadata, PDF text and metadata, and repository history for accidental disclosure.
- Do not add analytics, tracking pixels, telemetry, visitor counters, advertising, cookies, or third-party comment systems.

## Factuality

- Use "PhD Student", never "PhD Candidate".
- Current research: Agent Safety, particularly failure mechanisms, error propagation, harm, diagnosis, and recovery in autonomous agent systems.
- Do not imply an Agent Safety paper has already been published.
- List "Reviewer, ICLR 2027" only under Academic Service; do not elevate the role.
- Do not add claims, dates, metrics, rankings, titles, publication statuses, author roles, awards, links, or profiles without a supplied source or an exact-match primary public record.
- Verify publication links against OpenReview, official conference proceedings, ACM/DOI records, or an author-owned project. Omit links that cannot be verified; never publish TODO placeholders.
- Preserve exact author order and highlight Die Chen in publication author lists.

## Assets and release

- Do not edit the compiled CV in place; update `cv/generate_cv.py`, regenerate, extract text, render every page, and repeat privacy/layout checks.
- Preserve semantic HTML, keyboard access, focus visibility, sufficient contrast, reduced-motion support, mobile readability, and dependency-free static hosting.
- Never force-push. Run a local server, link checks, responsive browser checks, metadata checks, and privacy searches before release.
