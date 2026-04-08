# Lead Generation Pipeline

## The Funnel

```
aiforlancaster.com (content)
    ↓
Lead list (research — this repo)
    ↓
Outbound AI call (references the guide)
    ↓
Demo booked (Cal.com or phone)
    ↓
In-person demo (speaker delivered)
    ↓
Configuration + sale
```

## Phase 1: Manual Outreach (Weeks 1-2)

Before building the calling agent, prove the script manually.

**Pick 10 restaurants.** Call them yourself. Use this script:

> "Hi, this is Leo with AI for Lancaster. We published a free guide for restaurants on using AI for scheduling and order management. I'm calling because we've built a speaker that actually does the things in the guide — handles your phone, announces daily specials, reminds staff about prep. Can I bring it by for 15 minutes and show you what it does?"

**Track everything:**
- Answer rate
- Conversation length
- Objection type (price, trust, "too busy," "not interested")
- Demo booked (yes/no)
- Interest level (1-5)

**Success threshold:** If 3+ out of 10 book a demo, the model works. Move to Phase 2.

## Phase 2: AI Calling Agent (Weeks 3-4)

Once the script is proven, automate it.

### Architecture

```
Lead list (CSV from this repo)
    ↓
Calling agent (Twilio or Bland.ai)
    ↓
Conversation (references specific guide)
    ↓
Calendar booking (Cal.com API)
    ↓
Lore entry (CRM record)
    ↓
Follow-up sequence
```

### The Calling Agent

The agent that makes outbound calls IS the product demo. Every call demonstrates the capability the business would be buying.

**Voice:** Warm, local, not robotic. Reference the specific guide by name.

**Script structure:**
1. Introduction: "Hi, this is an AI assistant calling from [company]. I'm actually running on the same device I'm calling to tell you about."
2. Value prop: Reference the specific guide. "We published a guide for [business type] about [specific pain point]. We've built a speaker that solves it."
3. Ask: "Can I bring one by for 15 minutes? It's free to try."
4. Handle objections:
   - "Too busy" → "That's exactly the problem. The speaker handles the things that make you busy."
   - "Not interested" → "No problem. If you change your mind, the guide is at aiforlancaster.com."
   - "How much?" → "Configuration starts at $200. No monthly fees unless you want ongoing support."
5. Book: "I have Thursday at 2pm or Friday at 10am. Which works better?"

### Tech Stack

- **Calling:** Twilio Programmable Voice or Bland.ai
- **Calendar:** Cal.com (self-hosted, free)
- **CRM:** Lore-based entries (MD files per business)
- **Scheduling:** Cron job that feeds leads to the calling agent

### Script per Business Type

Each guide category gets a tailored script:

**Restaurant script:**
> "Hi, this is an AI assistant calling about a guide we published for restaurants on managing daily specials and phone orders. We've built a smart speaker that can announce your specials when customers walk in and take phone orders automatically. It runs locally — no monthly software fees. Can I bring one by to show you?"

**Contractor script:**
> "Hi, this is an AI assistant calling about a guide we published for contractors on capturing after-hours calls. Most contractors miss 30% of their calls. We've built a speaker that answers after hours, books estimates, and texts you the details. Can I bring one by and show you?"

**Insurance script:**
> "Hi, this is an AI assistant calling about a guide we published for insurance agents on handling routine client questions. Your clients call with the same 10 questions every week. We've built a speaker that answers them so you can focus on quoting and closing. Can I bring one by?"

## Phase 3: Scale (Month 2+)

Once the calling agent converts at >20%:

1. Expand to Tier 2 business types
2. Add follow-up sequences (call → text → email)
3. Build referral program (each customer refers 1-2 peers)
4. Approach Chamber of Commerce for bulk presentation
5. Pitch local press ("Lancaster business uses AI speaker")

## Lead Data

Full lead list with 90+ businesses across 8 categories is in:
`../lancaster-ohio-leads.md` (clawd/openhome-leads/)

Each entry includes:
- Business name
- Address
- Phone number (when available)
- Review count and rating (proxy for traffic)
- Specific notes for pitch customization

## Experiment Tracking

Use this template for every batch of calls:

```
Date: ___________
Category: ___________
Businesses called: ___
Answered: ___
Conversation length avg: ___
Demos booked: ___
Interest level avg: ___
Top objection: ___________
Script changes needed: ___________
```

If >30% book demos → scale this category
If 10-30% → iterate script
If <10% → wrong category or wrong script. Pivot.
