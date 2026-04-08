# OpenHome Localized Distribution Plan

**The thesis:** AI for Lancaster (aiforlancaster.com) is not a website. It's a product catalog.

Every guide published on the site maps to a pre-configured OpenHome speaker delivered to a local business. We don't sell software. We sell the answer to "I read the book, now what?"

## What This Repo Contains

- **Business model** for local OpenHome distribution
- **Lead generation pipeline** with AI-powered outbound calling
- **Ability configurations** mapped to each business type from the book
- **Experiment design** for validating which categories convert fastest
- **Scaling playbook** from first demo to 100K production units

## The Model

```
aiforlancaster.com (content) → Lead list (research) → Outbound AI call (demo)
→ In-person demo (speaker delivered) → Configuration (abilities pre-loaded)
→ Monthly support (ongoing revenue) → Rev share (80/20 on production units)
```

## Business Types Covered

| Category | Guide on Site | Voice Use Case | Priority |
|----------|---------------|----------------|----------|
| Restaurants/Cafes | Customer service, scheduling | Orders, specials, reservations | TIER 1 |
| Contractors/Trades | Estimates, scheduling, follow-up | After-hours calls, booking, reviews | TIER 1 |
| Insurance Agents | Admin, quoting, compliance | Policy Q&A, claims intake, renewals | TIER 1 |
| Dental/Medical | Scheduling, patient intake | Appointments, reminders (HIPAA) | TIER 2 |
| Accounting | Bookkeeping, tax | Client intake, document reminders | TIER 2 |
| Retail | Inventory, marketing | Store hours, product Q&A, promos | TIER 2 |
| Real Estate | Listings, lead nurture | Showing scheduling, lead qualification | TIER 2 |
| Legal | Document utility, research | Client intake, scheduling, FAQ | TIER 2 |
| Nonprofits | Grant writing, donor comms | Donor Q&A, volunteer scheduling | TIER 3 |

## Revenue Model

- **Configuration fee:** $200-500 per business (one-time)
- **Monthly support:** $100-150/mo (agent tuning, new abilities)
- **OpenHome rev share:** 80/20 developer split on token usage
- **Production pre-install:** 100K units shipping early 2027

## Quick Start

1. Read `docs/01-overview.md` for the full business model
2. Check `docs/02-business-types.md` to map guides to configs
3. Run `scripts/calling-agent.py` to start outbound outreach
4. Review `pitch/brady-email.md` for the OpenHome partnership pitch

## Status

- [x] Lancaster, Ohio lead research (90+ businesses mapped)
- [x] Business type → guide → ability mapping
- [x] Calling agent script
- [ ] Dev kit arrival (mid-late April 2026)
- [ ] First 3 ability configs built
- [ ] First 10 outbound calls
- [ ] First paying customer
- [ ] OpenHome partnership confirmed
