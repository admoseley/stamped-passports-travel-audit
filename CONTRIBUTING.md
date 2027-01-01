# Contributing

Thank you for helping improve Travel Audit. Open an issue to describe a workflow gap or propose a focused pull request. For substantial changes, discuss the intended behavior first so the review can stay focused.

## Scope

Keep the two primary outputs: an actionable itinerary handoff and an accurate client meeting script. Preserve evidence and uncertainty handling. Treat pace and grading as configurable defaults. Do not imply that a recommendation is a booking or that a mechanical pass certifies feasibility.

## Privacy

Use completely fictional examples. Do not submit WTK forms, client names, real quotes, booking references, contact details, payment information, credentials or proprietary procedures. Issues and pull requests are public. If reporting a possible exposure, use GitHub's private vulnerability reporting if enabled; otherwise contact the maintainer through an available private channel without publishing the affected data.

## Development

1. Fork and clone the repository, then create a focused branch.
2. Update references and templates when their behavior changes.
3. Explain non-obvious logic with concise comments; JSON documentation belongs in Markdown.
4. Run `python3 -m unittest discover -s tests -v` for helper changes.
5. Check relative links, review the diff and describe the problem, change and verification in your pull request.

Instruction-only changes should be exercised with a fictional example when practical. Disclose which hosts you tested. Never claim actual-client validation from synthetic cases.

By contributing, you agree that your contributions are provided under this repository's MIT License and that you have permission to submit them. Be respectful, specific and constructive in discussions.
