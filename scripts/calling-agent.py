#!/usr/bin/env python3
"""
OpenHome Localized Distribution — Outbound Calling Agent

This script manages outbound calls to Lancaster, Ohio businesses
referencing the specific AI for Lancaster guide that matches their
business type.

Usage:
    python calling-agent.py --category restaurants --count 10
    python calling-agent.py --category contractors --count 5
    python calling-agent.py --show-results

Requirements:
    pip install twilio pandas python-dotenv

Environment:
    TWILIO_ACCOUNT_SID
    TWILIO_AUTH_TOKEN
    TWILIO_FROM_NUMBER
    CALCOM_API_KEY (for booking)
"""

import argparse
import csv
import json
import os
import sys
from datetime import datetime
from pathlib import Path

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

SCRIPTS_DIR = Path(__file__).parent
REPO_DIR = SCRIPTS_DIR.parent
LEADS_FILE = REPO_DIR.parent / "openhome-leads" / "lancaster-ohio-leads.md"
RESULTS_DIR = REPO_DIR / "results"
TEMPLATES_DIR = REPO_DIR / "templates"

# Business type → guide URL → script template
CATEGORY_CONFIG = {
    "restaurants": {
        "guide_url": "https://aiforlancaster.com/guides/ai-customer-service-small-business",
        "guide_name": "AI Customer Service for Small Business",
        "pain_point": "managing daily specials and phone orders",
        "value_prop": "handles your phone, announces daily specials, reminds staff about prep",
        "price": "$300 setup + $100/mo support",
    },
    "contractors": {
        "guide_url": "https://aiforlancaster.com/guides/ai-contractors-tradespeople",
        "guide_name": "AI for Contractors and Tradespeople",
        "pain_point": "capturing after-hours calls",
        "value_prop": "answers after hours, books estimates, texts you the details",
        "price": "$400 setup + $150/mo support",
    },
    "insurance": {
        "guide_url": "https://aiforlancaster.com/guides/ai-insurance-agents",
        "guide_name": "AI for Insurance Agents",
        "pain_point": "handling routine client questions",
        "value_prop": "answers policy questions so you can focus on quoting and closing",
        "price": "$400 setup + $125/mo support",
    },
    "dental": {
        "guide_url": "https://aiforlancaster.com/guides/ai-medical-dental",
        "guide_name": "AI for Medical and Dental",
        "pain_point": "appointment scheduling and patient reminders",
        "value_prop": "books appointments, sends reminders, handles new patient intake",
        "price": "$500 setup + $150/mo support",
    },
    "accounting": {
        "guide_url": "https://aiforlancaster.com/guides/ai-small-business-accounting",
        "guide_name": "AI for Small Business Accounting",
        "pain_point": "tax season phone chaos and client document collection",
        "value_prop": "handles intake calls, reminds clients about deadlines, books consultations",
        "price": "$350 setup + $125/mo support",
    },
    "retail": {
        "guide_url": "https://aiforlancaster.com/guides/ai-retail",
        "guide_name": "AI for Retail",
        "pain_point": "inventory questions and store hours",
        "value_prop": "answers product questions, announces promotions, handles hours inquiries",
        "price": "$250 setup + $100/mo support",
    },
    "real_estate": {
        "guide_url": "https://aiforlancaster.com/guides/ai-real-estate",
        "guide_name": "AI for Real Estate",
        "pain_point": "capturing leads 24/7 and scheduling showings",
        "value_prop": "qualifies leads, books showings, follows up automatically",
        "price": "$400 setup + $150/mo support",
    },
    "legal": {
        "guide_url": "https://aiforlancaster.com/guides/ai-legal",
        "guide_name": "AI for Legal",
        "pain_point": "client intake and scheduling",
        "value_prop": "collects intake info, schedules consultations, sends document checklists",
        "price": "$500 setup + $150/mo support",
    },
    "nonprofits": {
        "guide_url": "https://aiforlancaster.com/guides/ai-nonprofits",
        "guide_name": "AI for Nonprofits",
        "pain_point": "donor calls and volunteer coordination",
        "value_prop": "handles donor questions, volunteer sign-ups, and event info",
        "price": "$200 setup + $75/mo support",
    },
}

# ---------------------------------------------------------------------------
# Call Scripts
# ---------------------------------------------------------------------------

def generate_script(category: str, business_name: str) -> str:
    """Generate a call script for a specific business and category."""
    config = CATEGORY_CONFIG.get(category)
    if not config:
        raise ValueError(f"Unknown category: {category}")

    return f"""Hi, this is an AI assistant calling from AI for Lancaster.

I'm actually running on the same device I'm calling to tell you about.

We published a free guide called "{config['guide_name']}" about {config['pain_point']}.
We've built a smart speaker that {config['value_prop']}. It runs locally
on your counter — no monthly software fees beyond {config['price']}.

Can I bring one by {business_name} for 15 minutes and show you what it does?

I have availability this Thursday at 2pm or Friday at 10am. Which works better?"""


def generate_human_script(category: str, business_name: str) -> str:
    """Generate a more natural-sounding script for human callers."""
    config = CATEGORY_CONFIG.get(category)
    if not config:
        raise ValueError(f"Unknown category: {category}")

    scripts = {
        "restaurants": f"""Hi, is this the owner or manager at {business_name}?

Great! I'm Leo with AI for Lancaster. We put out a free guide for restaurants
on using AI for scheduling and managing daily specials. We've since built a
smart speaker that actually does the things in the guide — it can announce
your specials when customers walk in, take phone orders, and remind your
staff about prep lists.

It sits right on the counter. No monthly software fees.

Can I bring one by for 15 minutes so you can see it in action? I have
Thursday afternoon or Friday morning open.""",

        "contractors": f"""Hi, is this the owner?

I'm Leo with AI for Lancaster. Quick question — do you get calls after
hours that you miss? Most contractors I talk to say they lose 30% of
their leads to voicemail.

We published a guide about this and built a speaker that answers after
hours, books the estimate, and texts you the details. It's on the counter
and works 24/7.

Can I bring one by for 15 minutes? It's free to try. I'm local here
in Lancaster.""",

        "insurance": f"""Hi, is this {business_name}?

I'm Leo with AI for Lancaster. We published a guide for insurance agents
about handling the routine questions that eat up your day — policy details,
claims process, payment options. We built a speaker that answers those
questions so your agents can focus on quoting and closing.

Can I bring one by for 15 minutes to show you? I'm in Lancaster.""",
    }

    return scripts.get(category, generate_script(category, business_name))


# ---------------------------------------------------------------------------
# Twilio Integration (for automated calling)
# ---------------------------------------------------------------------------

def make_call(to_number: str, script: str, twilio_sid: str, twilio_token: str, from_number: str):
    """Place an outbound call using Twilio."""
    try:
        from twilio.rest import Client
    except ImportError:
        print("ERROR: pip install twilio")
        sys.exit(1)

    client = Client(twilio_sid, twilio_token)

    # TwiML for the call
    twiml = f"""
    <Response>
        <Say voice="alice">{script}</Say>
        <Gather input="dtmf speech" timeout="10" action="/handle-response">
            <Say>Press 1 if you'd like to schedule a demo, or just let me know.</Say>
        </Gather>
        <Say>Thanks for your time. You can reach us at aiforlancaster.com. Have a great day!</Say>
    </Response>
    """

    call = client.calls.create(
        twiml=twiml,
        to=to_number,
        from_=from_number,
    )
    return call.sid


# ---------------------------------------------------------------------------
# Results Tracking
# ---------------------------------------------------------------------------

def log_result(category: str, business: str, result: dict):
    """Log call result to CSV for experiment tracking."""
    RESULTS_DIR.mkdir(exist_ok=True)
    results_file = RESULTS_DIR / f"{category}_calls.csv"

    fieldnames = [
        "timestamp", "business", "category", "answered",
        "conversation_length_sec", "interest_level", "demo_booked",
        "objection_type", "notes"
    ]

    file_exists = results_file.exists()
    with open(results_file, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "timestamp": datetime.now().isoformat(),
            "business": business,
            "category": category,
            **result
        })


def show_results(category: str = None):
    """Display experiment results."""
    RESULTS_DIR.mkdir(exist_ok=True)

    if category:
        files = [RESULTS_DIR / f"{category}_calls.csv"]
    else:
        files = list(RESULTS_DIR.glob("*_calls.csv"))

    for f in files:
        if not f.exists():
            print(f"No results for {f.stem}")
            continue

        print(f"\n{'='*60}")
        print(f"Results: {f.stem}")
        print(f"{'='*60}")

        with open(f, "r") as csvfile:
            reader = csv.DictReader(csvfile)
            rows = list(reader)

        if not rows:
            print("  No data yet.")
            continue

        total = len(rows)
        answered = sum(1 for r in rows if r.get("answered") == "true")
        demos = sum(1 for r in rows if r.get("demo_booked") == "true")
        avg_interest = sum(float(r.get("interest_level", 0)) for r in rows) / total

        print(f"  Total calls:     {total}")
        print(f"  Answered:        {answered} ({answered/total*100:.0f}%)")
        print(f"  Demos booked:    {demos} ({demos/total*100:.0f}%)")
        print(f"  Avg interest:    {avg_interest:.1f}/5")
        print(f"  Conversion:      {demos/answered*100:.0f}% of answered calls" if answered else "  Conversion: N/A")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="OpenHome Outbound Calling Agent")
    parser.add_argument("--category", choices=list(CATEGORY_CONFIG.keys()), help="Business category to call")
    parser.add_argument("--count", type=int, default=10, help="Number of businesses to call")
    parser.add_argument("--business", type=str, help="Specific business name (for manual call)")
    parser.add_argument("--show-script", action="store_true", help="Print script without calling")
    parser.add_argument("--show-results", action="store_true", help="Show experiment results")
    parser.add_argument("--human-script", action="store_true", help="Generate human-friendly script")

    args = parser.parse_args()

    if args.show_results:
        show_results(args.category)
        return

    if not args.category:
        parser.error("--category is required (unless using --show-results)")

    config = CATEGORY_CONFIG[args.category]
    business = args.business or f"[Business Name — from lead list]"

    if args.human_script:
        script = generate_human_script(args.category, business)
    else:
        script = generate_script(args.category, business)

    if args.show_script:
        print(f"\n{'='*60}")
        print(f"Category: {args.category}")
        print(f"Guide: {config['guide_name']}")
        print(f"Guide URL: {config['guide_url']}")
        print(f"{'='*60}\n")
        print(script)
        print(f"\n{'='*60}")
        print(f"Price: {config['price']}")
        print(f"{'='*60}")
        return

    # Automated calling via Twilio
    twilio_sid = os.getenv("TWILIO_ACCOUNT_SID")
    twilio_token = os.getenv("TWILIO_AUTH_TOKEN")
    from_number = os.getenv("TWILIO_FROM_NUMBER")

    if not all([twilio_sid, twilio_token, from_number]):
        print("ERROR: Set TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM_NUMBER")
        print("Or use --show-script to preview scripts for manual calling.")
        sys.exit(1)

    print(f"Calling {args.count} businesses in category: {args.category}")
    print(f"Guide: {config['guide_name']}")
    print(f"Using Twilio number: {from_number}")
    print()
    print("NOTE: Load leads from lancaster-ohio-leads.md and call via Twilio.")
    print("For now, use --show-script to generate scripts for manual calling.")


if __name__ == "__main__":
    main()
