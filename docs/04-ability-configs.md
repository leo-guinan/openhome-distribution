# Ability Configuration Guide

## How OpenHome Abilities Work

Based on docs.openhome.com:

- **Abilities** are Python scripts that extend agent functionality
- **Four categories:** Skill (trigger words), Brain Skills (auto-delegated), Background Daemon (always running), Local (device-side)
- **Trigger words** activate Skills on demand
- **Background daemons** use `background.py` filename — critical, platform won't auto-start otherwise
- **Context files** (.md) are injected into the agent prompt at the user level
- **Marketplace** allows sharing and installing community abilities

## Ability Architecture for Distribution

Each business type gets a "stack" of abilities pre-configured:

```
OpenHome Device
├── Agent (personality + voice + description)
├── Context Files (.md)
│   ├── business_info.md (hours, address, about)
│   ├── services_or_menu.md (what they offer)
│   ├── faq.md (common questions + answers)
│   └── staff_info.md (schedules, prep lists)
├── Abilities
│   ├── Background Daemons (always-on)
│   │   ├── After-hours answering
│   │   ├── Daily specials announcer
│   │   └── Review request sender
│   ├── Skills (trigger words)
│   │   ├── Order intake
│   │   ├── Estimate booking
│   │   └── Claims intake
│   └── Brain Skills (auto)
│       ├── Hours & location
│       ├── FAQ handler
│       └── Service information
└── LED Config (visual feedback)
```

## Context File Injection

OpenHome injects `.md` files at the user level into the agent's context. This is how we give the agent "knowledge" about the specific business.

Each config template includes placeholder context files:

```
business_info.md    → Name, address, hours, description
menu_or_services.md → What they offer
faq.md              → Common questions with answers
staff_info.md       → Schedules and internal notes
```

These are populated during the on-site configuration visit.

## Creating a New Business Config

1. Choose the business type template from `templates/`
2. Replace placeholder values with actual business data
3. Upload context files via the OpenHome dashboard
4. Create abilities using the Live Editor or upload `.zip`
5. Set trigger words for Skills
6. Test with "Start Live Test" button
7. Deploy to the device

## LED Feedback Patterns

Use the LED controller for ambient visual feedback:

| State | Color | Behavior |
|-------|-------|----------|
| Idle | Warm white | Low brightness, static |
| Listening | Blue | Medium brightness |
| Speaking | Amber | Higher brightness |
| New lead/notification | Green | Pulsing |
| Urgent | Red | Fast pulsing |
| Daily specials ready | Green | Slow pulse |

These make the device feel alive and give the business owner passive feedback about system activity.

## Compliance Considerations

| Business Type | Compliance Risk | Mitigation |
|---------------|----------------|------------|
| Restaurants | Low | None needed |
| Contractors | Low | None needed |
| Insurance | Medium | Don't provide coverage advice or quotes |
| Dental/Medical | HIGH (HIPAA) | Don't store/transmit PHI; limit to scheduling |
| Legal | HIGH (liability) | Don't provide legal advice; intake only |
| Accounting | Medium | Don't provide tax advice; scheduling only |
| Retail | Low | None needed |
| Real Estate | Low | None needed |
| Nonprofits | Low | None needed |

## Template File Structure

```json
{
  "business_type": "...",
  "version": "...",
  "agent": {
    "name": "Marvin",
    "description": "...",
    "personality": "...",
    "voice": "..."
  },
  "context_files": [...],
  "abilities": [...],
  "integrations": [...],
  "compliance": {...},
  "led_config": {...}
}
```

See `templates/` for complete examples. Each template is self-documenting — replace `{PLACEHOLDER}` values during on-site setup.
