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

1. Read `docs/07-book-distribution.md` — start here, this is the immediate play
2. Read `pitch/brady-email.md` — the email to Brady asking for book sponsorship
3. Read `docs/01-overview.md` for the full business model
4. Check `docs/02-business-types.md` to map guides to configs
5. Run `scripts/calling-agent.py` to start outbound outreach

## Immediate Play: Physical Book Distribution

Before the hardware arrives, get 200 printed copies of the AI for Lancaster
book into local businesses. Every copy has a QR code on the back leading to
a demo request page. The book is the funnel. The speaker is the product.

See `docs/07-book-distribution.md` for the full distribution plan.

## Status

- [x] Lancaster, Ohio lead research (90+ businesses mapped)
- [x] Business type → guide → ability mapping
- [x] Calling agent script
- [x] Book distribution strategy + drop locations
- [x] Email to Brady drafted (book sponsorship ask)
- [ ] Brady responds to email
- [ ] Back cover mockup created
- [ ] Print order placed (200 copies)
- [ ] Books distributed to Lancaster businesses
- [ ] QR landing page live (aiforlancaster.com/demo)
- [ ] Dev kit arrival (mid-late April 2026)
- [ ] First 3 ability configs built
- [ ] First demo from book QR scan
- [ ] First paying customer
- [ ] OpenHome partnership confirmed
