# Maintaining Travel Audit

Keep the skill focused on auditing supplied TravelJoy and WTK documents and producing the two defined deliverables. Treat pacing and grading as configurable defaults, not contracted supplier rules. Preserve /travelaudit as a convention and distinguish native host commands.

Use this repository as the maintained source. Never add real client documents, identifiers, booking confirmations, payment information or credentials. Use fictional fixtures only. Do not change installed plugin caches directly. Keep templates, resource links and README consistent. JSON cannot contain comments; explain manifest/example fields in Markdown instead.

Run `python3 -m unittest discover -s tests -v` after changing the helper. Run the standard skill validator if its dependencies are available; record rather than conceal missing checks. Do not infer booking readiness from the helper's exit status.
