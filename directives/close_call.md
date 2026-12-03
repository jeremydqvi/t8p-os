# Close call

**Goal:** agreement signed and deposit paid BEFORE the call ends.
## Before the call
- Read clients/<company>/close_plan_<date>.md.
- Have the client portal open (portal.t8pstudios.com). Prepare their project so it only needs a click.
## On the call (David + Isa)
1. Show the concept and the plan. Then give the price, live.
2. Create or open their project in the portal while on the call.
3. They review and sign the agreement in the portal.
4. They pay the deposit in the portal (Stripe). Stay on the call until it goes through. Small talk is fine.
5. Never leave signing or paying for "later this week".
## After the call
- Tell Claude: "[Company] signed and paid." Claude sets stage won, won_at today, est_value, and logs a touch.
- If they did not sign: Claude logs why and drafts a follow-up for the next morning.
