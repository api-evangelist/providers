---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.4
  scored_at: '2026-11-28'
api_count: 5
apis:
- description: Query a partner's events through the DICE Ticket Holders GraphQL API - event name, state, start/end datetimes, currency, URL, artists, genres, ticket types, price tiers, and total ticket allocation. E
  name: DICE Events API
  slug: dice-fm-events-api
- description: Retrieve who currently holds a ticket for an event for access management and attendance tracking - ticket code, ticket type, seat, full price, fees, commission and DICE commission, the holder (fan), c
  name: DICE Tickets and Ticket Holders API
  slug: dice-fm-tickets-api
- description: 'Query orders and sales to understand event finances and feed sales into business intelligence - purchase timestamp, quantity, sales channel, full price, commission and DICE commission, fee breakdown, '
  name: DICE Orders and Sales API
  slug: dice-fm-orders-sales-api
- description: Track ticket returns and transfers - a Return links a ticket and order with a returned-at timestamp and reason, and a TicketTransfer records tickets and orders moved between fans with a transferred-at
  name: DICE Returns and Transfers API
  slug: dice-fm-returns-transfers-api
- description: Read venue details attached to events - venue name, type, age limit, address fields, coordinates, and timezone. Venues are resolved through the events they host on the Ticket Holders GraphQL schema. E
  name: DICE Venues API
  slug: dice-fm-venues-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/dice-fm/security/dice-fm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dice-fm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dice-fm/security/dice-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dice-fm-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dicefm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dice-fm
- group: company
  title: ''
  type: Website
  url: https://dice.fm
- group: docs
  title: ''
  type: Documentation
  url: https://partners-endpoint.dice.fm/graphql/docs/index.html
- group: start
  title: ''
  type: Portal
  url: https://mio.dice.fm/
- group: start
  title: ''
  type: SignUp
  url: https://dice.fm/partners
- group: commercial
  href: https://artifacts.apis.io/dice-fm/plans/dice-fm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dice-fm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dice-fm/rate-limits/dice-fm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dice-fm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dice-fm/finops/dice-fm-finops.yml
  title: ''
  type: FinOps
  url: finops/dice-fm-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dice.fm/blog
created: '2026-07-05'
description: DICE is a live music and events ticketing platform (dice.fm) connecting fans to gigs, club nights, festivals, and experiences, with a fan-facing mobile app and a partner platform (MIO) for promoters, venues, and festivals. For partners, DICE exposes a documented but access-gated GraphQL API - the Ticket Holders API at partners-endpoint.dice.fm/graphql - that lets downstream systems query events, tickets and ticket holders, orders and sales, returns and transfers, fans, and venues. API tokens are generated inside MIO and passed as a Bearer authorization header; the API is available to DICE partners rather than as an open self-service developer program.
finops:
- has_sources: true
  method: generated
  name: DICE Finops
  primary_unit: ''
  service_category: Ticketing and Events
  slug: dice-fm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dice-fm.png
layout: provider
modified: '2026-07-05'
name: DICE
nav: Providers
network: true
overview: 'DICE is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, Live Music, Event, GraphQL, and Entertainment.


  DICE''s developer surface includes documentation, developer portal, signup flow, engineering blog, and 8 more developer resources.'
plans:
- name: DICE Plans Pricing
  plan_count: 2
  slug: dice-fm-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: DICE Rate Limits
  slug: dice-fm-rate-limits
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 45.0
    catalog_earned_first_party: 0.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 28.6
    discoverability: 71.4
    operational_transparency: 21.4
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dice-fm/dice-fm-2026-07-25T211936.png
security:
- kind: domain-security
  name: DICE Domain Security
  slug: dice-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DICE Vulnerability Disclosure
  slug: dice-fm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dice-fm
tags:
- Ticketing
- Live Music
- Event
- GraphQL
- Entertainment
- Partner API
website: https://dice.fm
---
