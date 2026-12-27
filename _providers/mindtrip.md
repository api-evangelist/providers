---
access_model:
  confidence: low
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
  public: false
  source:
  - plans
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.3
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: Consumer-facing web application for conversational AI trip planning, itinerary building, collaboration, and booking of flights, hotels, restaurants, experiences, and events.
  name: Mindtrip Web Application
  slug: web
- description: Agentic AI flight discovery, booking, and payments experience launched in May 2026, powered by Sabre's travel content APIs and PayPal's payments API.
  name: Mindtrip Flights
  slug: flights
- description: In-app hotel discovery and booking experience using partner travel content for rates, availability, and reservations.
  name: Mindtrip Hotels
  slug: hotels
- description: In-app restaurant discovery and reservation experience.
  name: Mindtrip Restaurants
  slug: restaurants
- description: In-app booking for activities, experiences, concerts, comedy shows, farmers' markets, and family events.
  name: Mindtrip Experiences and Events
  slug: experiences-events
- description: Program that pays travel creators for sharing recommendations and itineraries on the Mindtrip platform.
  name: Mindtrip Creator Program
  slug: creator-program
- description: Partnerships and integrations for destinations, DMOs, hotels, and travel suppliers to reach Mindtrip travelers; the primary B2B surface and the channel for partner API conversations.
  name: Mindtrip for Business
  slug: business
- description: Inbound integrations Mindtrip consumes for travel content and payments, including Sabre (Mosaic platform, flight and lodging APIs), PayPal (payments), Ripe ITA Platform, and GuideGeek. No general-purp
  name: Mindtrip Partner Integrations
  slug: partner-integrations
artifact_total: 13
common:
- group: company
  title: ''
  type: Blog
  url: https://mindtrip.ai/press
- group: auth
  href: https://artifacts.apis.io/mindtrip/security/mindtrip-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mindtrip-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mindtrip/security/mindtrip-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mindtrip-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mindtrip-ai
- group: company
  title: ''
  type: Website
  url: https://mindtrip.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://mindtrip.ai/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/mindtrip-ai
- group: commercial
  href: https://artifacts.apis.io/mindtrip/plans/mindtrip-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mindtrip-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mindtrip/rate-limits/mindtrip-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mindtrip-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mindtrip/finops/mindtrip-finops.yml
  title: ''
  type: FinOps
  url: finops/mindtrip-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://mindtrip.ai/business
- group: commercial
  title: ''
  type: Pricing
  url: https://mindtrip.ai/
- group: company
  title: Mindtrip Flights Launch (May 2026)
  type: Press
  url: https://www.prnewswire.com/news-releases/mindtrip-launches-travels-first-all-in-one-agentic-ai-flight-booking-experience-powered-by-partnership-with-sabre-and-paypal-302763838.html
created: '2026-05-23'
description: Mindtrip is an AI-powered travel planning platform that lets travelers discover destinations, build itineraries, and book flights, hotels, restaurants, experiences, and events through a conversational interface and collaborative trip workspace. Mindtrip Flights launched in May 2026 as the industry's first end-to-end agentic AI flight booking experience, powered by partnership with Sabre (travel content / GDS APIs) and PayPal (payments). Mindtrip is primarily a consumer product; it does not currently expose a general-purpose public REST API, but participates in partner integrations (Sabre Mosaic, PayPal, Ripe ITA, GuideGeek) and runs a Creator and Business program for destinations and hotels.
finops:
- has_sources: true
  method: generated
  name: Mindtrip Finops
  primary_unit: ''
  service_category: Travel
  slug: mindtrip-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mindtrip.png
layout: provider
modified: '2026-10-06'
name: Mindtrip
nav: Providers
network: true
overview: 'Mindtrip is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Artificial Intelligence, AI Agents, Itinerary Planning, and Booking.


  Mindtrip''s developer surface includes engineering blog, documentation, GitHub presence, pricing, and 9 more developer resources.'
plans:
- name: Mindtrip Plans Pricing
  plan_count: 3
  slug: mindtrip-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Mindtrip Rate Limits
  slug: mindtrip-rate-limits
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 14.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.95
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 13.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mindtrip/mindtrip-2026-10-11T191015.png
security:
- kind: domain-security
  name: Mindtrip Domain Security
  slug: mindtrip-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Mindtrip Vulnerability Disclosure
  slug: mindtrip-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mindtrip
tags:
- Travel
- Artificial Intelligence
- AI Agents
- Itinerary Planning
- Booking
- Consumer
website: https://mindtrip.ai/
---
