# Find leads

**Goal:** add good, named contacts to the tracker. Quality over volume: start with 40 a week.
**Inputs:** a request like "find 40 Head of Brand at beauty brands in New York". Apollo connector (or an Apollo CSV), Apify connector.

## Steps
1. Restate the request: titles, company type, city, number. Ask if anything is missing.
2. **Apollo first.** Search people with those titles, locations, industries and company sizes.
   - Before pulling emails, say how many credits it will use and ask OK.
   - If the Apollo connector cannot search (free plan or personal email), tell the user to export a CSV from Apollo
     (People search > select contacts > Export > CSV), save it in .tmp/, then run:
     `python3 execution/clean_leads_csv.py .tmp/<file>.csv --verified-only`
3. **Apify for lists Apollo does not have** (agencies from Google Maps, brands running ads, Instagram accounts):
   - Find the right actor. Say the actor name and the cost per 1,000 results. Cap at 100 results. Ask OK before running.
4. Remove anyone already in the tracker (match by email).
5. For each person, look at the company website or Instagram and write one line in notes: why T8P fits
   (a recent launch, a campaign, weak video content).
6. Show the list. After OK, add them to the tracker: source apollo or apify, stage new.
7. Finish with: how many added, how many skipped and why, credits or dollars used.

## Done when
The requested number of leads are in the tracker with an email and a "why we fit" note.

## Watch out
- Never run anything that costs money without showing the cost first.
- Skip generic emails (info@, hello@) unless the user asks for them.
- Start lists (from Jeremy's plan): fashion and beauty brands with in-house marketing; creative and talent agencies; luxury hospitality; brands already running video ads.
