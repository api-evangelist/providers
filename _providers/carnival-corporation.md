---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: OceanMedallion is Carnival Corporation's wearable IoT device and experience platform deployed across Princess Cruises and being adopted across other Carnival brands. The medallion enables keyless stat
  name: OceanMedallion
  slug: ocean-medallion
- description: Carnival VIFP (Very Important Fun Person) Club is Carnival Cruise Line's loyalty program with tiered status based on cruise days. Members receive priority booking, onboard perks, complimentary service
  name: Carnival VIFP Club
  slug: carnival-vifp-club
- description: Princess Captain's Circle is Princess Cruises' loyalty program offering tiered membership benefits including priority embarkation, onboard perks, exclusive events, and members-only offers based on num
  name: Princess Captain's Circle
  slug: princess-captains-circle
- description: Mariner Society is Holland America Line's loyalty program offering tiered benefits including stateroom upgrades, onboard credit, complimentary internet, and priority services for repeat guests.
  name: Holland America Mariner Society
  slug: holland-america-mariner-society
- description: Each Carnival Corporation brand operates its own online booking portal for cruise search, itinerary selection, stateroom selection, payment, and reservation management. Travel-agent variants integrate
  name: Carnival Brand Booking Portals
  slug: cruise-booking-portal
artifact_total: 27
common:
- group: auth
  href: https://artifacts.apis.io/carnival-corporation/security/carnival-corporation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carnival-corporation-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.carnivalcorp.com/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carnival-corporation
- group: company
  title: ''
  type: Website
  url: https://www.carnivalcorp.com/
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.carnivalcorp.com/investor-relations
- group: other
  title: ''
  type: Brands
  url: https://www.carnivalcorp.com/our-brands
- group: other
  title: ''
  type: Sustainability
  url: https://www.carnivalcorp.com/sustainability
created: '2026-05-05'
description: Carnival Corporation & plc is the world's largest cruise company operating eight cruise line brands (Carnival Cruise Line, Princess Cruises, Holland America Line, Seabourn, Cunard, P&O Cruises, Costa Cruises, AIDA Cruises), plus the White Pass and Yukon Route. Carnival operates the OceanMedallion wearable IoT technology and mobile experience platform, the Carnival HUB app, the Princess MedallionClass app, and a portfolio of guest-facing digital experiences across its fleet of over 90 ships.
features:
- description: OceanMedallion personalizes the onboard guest experience using BLE-based wearables.
  name: Wearable IoT Cruise Experience
- description: Brand-specific mobile apps for onboard navigation, dining, and service requests.
  name: Mobile Cruise Apps
- description: Pre-cruise digital check-in for embarkation across all Carnival brands.
  name: Online Check-In
- description: Browse and reserve port-of-call excursions through brand apps and websites.
  name: Shore Excursion Booking
- description: Make and manage specialty-dining reservations digitally.
  name: Dining Reservations
- description: Tiered repeat-guest loyalty programs across all major brands.
  name: Loyalty Programs
- description: Travel-agent-facing booking systems for all Carnival brands.
  name: Travel Agent Tools
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carnival-corporation.png
integrations:
- description: Subsidiary brand operating MedallionClass and Captain's Circle programs.
  name: Princess Cruises
- description: Subsidiary brand operating Carnival HUB app and VIFP Club loyalty.
  name: Carnival Cruise Line
- description: Subsidiary brand operating Navigator app and Mariner Society loyalty.
  name: Holland America Line
- description: Subsidiary ultra-luxury cruise brand.
  name: Seabourn
- description: Subsidiary heritage transatlantic and luxury cruise brand.
  name: Cunard
- description: UK-market cruise brand subsidiary.
  name: P&O Cruises
- description: European Mediterranean cruise brand subsidiary.
  name: Costa Cruises
- description: German-market cruise brand subsidiary.
  name: AIDA Cruises
- description: Skagway, Alaska railroad and port retail operation.
  name: White Pass and Yukon Route
layout: provider
modified: '2026-05-16'
name: Carnival
nav: Providers
network: true
overview: 'Carnival is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cruise Lines, Travel, Hospitality, Mobile App, and Loyalty.


  Carnival''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 8.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.47
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 6.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carnival-corporation/carnival-corporation-2026-06-20T174014.png
security:
- kind: domain-security
  name: Carnival Domain Security
  slug: carnival-corporation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carnival-corporation
tags:
- Cruise Lines
- Travel
- Hospitality
- Mobile App
- Loyalty
- Wearables
use_cases:
- description: Search, book, and plan multi-segment cruise vacations across global itineraries.
  name: Cruise Vacation Planning
- description: Use wearable and mobile technology to personalize service throughout the voyage.
  name: Onboard Experience Personalization
- description: Mobile apps let family groups coordinate dining, excursions, and onboard activities.
  name: Family Cruise Coordination
- description: Encourage repeat bookings through tiered loyalty programs.
  name: Repeat-Guest Loyalty Engagement
- description: Travel-agency channel partnerships using agent-facing booking tools.
  name: Travel Agent Bookings
website: https://www.carnivalcorp.com/
---
