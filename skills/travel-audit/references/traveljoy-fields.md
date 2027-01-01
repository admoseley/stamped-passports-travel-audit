<!-- Maintainer: keep this resource aligned with SKILL.md and the two output templates. Bracketed template fields are intentionally filled per trip. -->

# TravelJoy handoff schema

This is an advisor copy/paste schema, not a verified TravelJoy API/import format. Map to the current editor's available fields. No direct write integration is bundled.

Trip: title, version/as-of, destination, traveler count/rooming, dates and zones, WTK summary, pace, budget basis, status.

Day: local date, title, overnight location/property, purpose, breakfast/lunch/dinner and intentional free time.

Item: stable ID; type (flight/hotel/transfer/activity/meal/free time/other); client-facing title and description; local start/end with time zone; location/address/map link; provider; pickup/drop-off or meeting point; check-in cutoff; duration and transport allowance; party coverage; inclusions/exclusions; price-line ID; obligation/inclusion/certainty/payment classification; booking status/reference only as appropriate; cancellation/deposit deadlines with zone; reservation action/owner; source IDs; fallback.

Flights also need airline/flight number, airports, connection, local dates, baggage/fare terms. Hotels need room category, beds, occupancy, nights, check-in/out and meal benefits. Meals need included-vs-extra basis, dining venue/area, operating/reservation caveats and dietary fit. Transfers need each direction, mode, luggage, meeting instructions and coverage gaps.

Advisor appendix: requirement matrix; findings; change log; cost ledger/reconciliation; source ledger; grade/gates; questions and next actions. Unknowns remain visible. Keep internal negotiation, sensitive traveler facts and margin information out of client copy.
