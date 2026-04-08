# Business Type → Ability Configuration Map

Each business type from aiforlancaster.com maps to a specific set of OpenHome abilities.
This is the "product catalog" — pre-built configurations that ship with the speaker.

---

## TIER 1: First Wave (Highest Conversion Expected)

### 1. Restaurants, Bakeries, Cafes

**Guide:** AI for Customer Service for Small Business
**Pain point:** Phone rings constantly. Staff multitasks. Orders get missed. Daily specials change and nobody updates the website.

**Ability Stack:**

| Ability | Type | Trigger | Description |
|---------|------|---------|-------------|
| Daily Specials | Background Daemon | Time-based (morning) | Reads daily specials to walk-in customers |
| Order Intake | Skill | "I'd like to order" | Takes phone/walk-in orders, sends to kitchen display |
| Hours & Location | Brain Skill | Auto-triggered | Answers hours, location, parking, wait time questions |
| Staff Schedule | Background Daemon | Time-based | Reminds staff of shift changes and prep lists |
| Reservation Check | Skill | "Do you have a table?" | Checks availability, books via integration |

**Config Template:** `templates/restaurant-config.json`
**Estimated Setup Time:** 2-3 hours
**Monthly Value:** Saves 10-15 hours/week of phone answering
**Pitch Price:** $300 config + $100/mo

**Real Lancaster Examples:**
- Ale House 1890 (1620 reviews, banquet space)
- Cherry Street Pub (2417 reviews, top-rated)
- Provisions Bakery & Deli (daily specials rotation)
- L-City Coffee+ (custom orders, high-frequency)

---

### 2. Contractors & Home Services

**Guide:** AI for Contractors and Tradespeople
**Pain point:** Missed after-hours calls = missed revenue. Dispatch is chaotic. Reviews don't happen automatically.

**Ability Stack:**

| Ability | Type | Trigger | Description |
|---------|------|---------|-------------|
| After-Hours Answering | Background Daemon | Always on | Answers calls, collects service type, urgency, callback info |
| Estimate Booking | Skill | "I need an estimate" | Schedules estimate appointments, sends confirmation |
| Review Request | Background Daemon | Job completion trigger | Sends follow-up asking for Google/Yelp review |
| Dispatch Notify | Background Daemon | New job trigger | Texts tech with job details and address |
| Service FAQ | Brain Skill | Auto-triggered | Answers common questions (service area, pricing range, warranty) |

**Config Template:** `templates/contractor-config.json`
**Estimated Setup Time:** 2-3 hours
**Monthly Value:** Captures 20-40% more after-hours leads
**Pitch Price:** $400 config + $150/mo

**Real Lancaster Examples:**
- Joe's Drain Cleaning LLC (local, one-truck operation)
- MK Electric (local electrical)
- Complete Property Renovations (general contractor)
- Pure Comfort Heating & Cooling (local HVAC)

**Note:** Skip large regional players (Bryant, Apex, Eco, Logan). They have systems. Target independents.

---

### 3. Insurance Agents

**Guide:** AI for Insurance Agents
**Pain point:** Same 10 questions from every client. Renewal reminders are manual. Claims intake is a bottleneck.

**Ability Stack:**

| Ability | Type | Trigger | Description |
|---------|------|---------|-------------|
| Policy FAQ | Brain Skill | Auto-triggered | Answers coverage questions, deductible info, claims process |
| Renewal Reminder | Background Daemon | 30/14/7 day triggers | Reminds clients of upcoming renewals |
| Claims Intake | Skill | "I need to file a claim" | Collects incident details, creates intake record |
| Appointment Booking | Skill | "I'd like to schedule" | Books policy review appointments |
| New Quote Request | Skill | "I need a quote" | Collects info needed for quoting, sends to agent |

**Config Template:** `templates/insurance-config.json`
**Estimated Setup Time:** 3-4 hours (more compliance-sensitive)
**Monthly Value:** Frees 15-20 hours/month of phone time
**Pitch Price:** $400 config + $125/mo

**Real Lancaster Examples:**
- Wentz Insurance (family owned, 740-653-5535)
- Hammer Insurance (2700 Kull Rd)
- Mitchell Insurance (1518 E Main St, Erie)
- Steve R. Gibson (711 W Fair Ave, Nationwide)

---

## TIER 2: Second Wave (After Model Proven)

### 4. Dental & Medical

**Guide:** AI for Medical/Dental
**WARNING:** HIPAA applies. All configurations must avoid storing/transmitting PHI without proper safeguards.
**Pain point:** Appointment scheduling, insurance verification, patient reminders.

**Ability Stack:**
- Appointment booking/cancellation/rescheduling
- Insurance verification (basic yes/no, not PHI)
- Appointment reminders
- Office hours and directions
- New patient intake (non-PHII forms only)

**Pitch Price:** $500 config + $150/mo (higher due to compliance)
**Real Lancaster Examples:** Gentle Dental Care, Friendly Dental Care, Lancaster Family Dental, The Dental Hub

---

### 5. Accounting & Bookkeeping

**Guide:** AI for Small Business Accounting
**Pain point:** Tax season phone chaos. Client document collection. Scheduling.

**Ability Stack:**
- Tax season intake scheduling
- Document checklist delivery
- Client Q&A (hours, services, pricing)
- Appointment booking
- Extension deadline reminders

**Pitch Price:** $350 config + $125/mo
**Real Lancaster Examples:** DeLaney & Co CPA, Jones & Company LLC, Oatney & Associates CPA

---

### 6. Retail

**Guide:** AI for Retail
**Pain point:** Inventory questions, store hours, promotions.

**Ability Stack:**
- Store hours and directions
- Product availability lookup
- Current promotions/sales
- Loyalty program info
- Return policy FAQ

**Pitch Price:** $250 config + $100/mo
**Real Lancaster Examples:** Keller Market House, Ava Jewelers, Gay Fad Studios, Sparkle & Rust

---

### 7. Real Estate

**Guide:** AI for Real Estate
**Pain point:** Lead capture 24/7. Showing scheduling. Follow-up.

**Ability Stack:**
- Listing inquiry handling
- Showing scheduler
- Lead qualification
- Neighborhood info
- Mortgage calculator integration

**Pitch Price:** $400 config + $150/mo
**Real Lancaster Examples:** James Roehrenbeck (Remax), Raad Shubaily (Red 1), Wendy Esker (Howard Hanna)

---

### 8. Legal

**Guide:** AI for Legal
**WARNING:** Professional liability. Must not provide legal advice.
**Pain point:** Client intake. Scheduling. Document checklists.

**Ability Stack:**
- Client intake (practice area, basic facts)
- Consultation scheduling
- Document checklist delivery
- Office hours and directions
- Fee structure FAQ

**Pitch Price:** $500 config + $150/mo
**Real Lancaster Examples:** Stebelton Snider, Andrew H. Stevenson, Conrad/Wood Law

---

## TIER 3: Third Wave (Longer Sales Cycle)

### 9. Nonprofits

**Guide:** AI for Nonprofits
**Pain point:** Understaffed. Donor calls. Volunteer coordination.

**Ability Stack:**
- Donation inquiry handling
- Volunteer sign-up
- Event information
- Program FAQ
- Hours and directions

**Pitch Price:** $200 config + $75/mo (discounted — nonprofit)
**Real Lancaster Examples:** Lancaster-Fairfield Community Action Agency, Fairfield Area Humane Society, Family YMCA, United Way of Fairfield County

---

## Configuration Template Structure

Each business-type config follows this schema:

```json
{
  "business_type": "restaurant",
  "agent_name": "Marvin",
  "agent_description": "A helpful AI assistant for [Business Name]",
  "agent_voice": "warm_friendly",
  "abilities": [
    {
      "name": "daily_specials",
      "category": "background_daemon",
      "file": "background.py",
      "trigger": "time:08:00",
      "config": {
        "source": "manual_or_api",
        "update_frequency": "daily"
      }
    }
  ],
  "context_files": [
    "business_info.md",
    "hours.md",
    "menu_or_services.md",
    "faq.md"
  ],
  "integrations": [],
  "compliance": {
    "hipaa": false,
    "professional_liability": false
  }
}
```

See `templates/` for complete examples per business type.
