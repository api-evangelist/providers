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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/spacebase/security/spacebase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacebase-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spacebase.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://business.spacebase.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.spacebase.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spacebase.com/en/policies/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.spacebase.com/en/policies/terms/
created: '2026-07-17'
description: Spacebase is an online marketplace for booking meeting rooms, event venues, and flexible workspaces, connecting businesses and event planners with more than 18,000 unique spaces across 4,000+ venues in 12 countries and 550+ destinations. The platform offers self-service online booking with transparent pricing, instant confirmation, add-on extras such as WiFi and catering, and a Spacebase booking guarantee, alongside consultant support for complex bookings and business accounts with negotiated rates and monthly invoicing. Spacebase is a portfolio company of Point Nine. This profile was enriched by the API Evangelist pipeline; the company operates a consumer/business booking marketplace and publishes no public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spacebase.png
layout: provider
modified: '2026-07-21'
name: Spacebase
nav: Providers
network: true
overview: 'Spacebase is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Meeting Rooms, Event Spaces, Co-Working, and Workspace Booking.


  Spacebase''s developer surface includes pricing, support, and 4 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.87
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spacebase/spacebase-2026-10-11T192610.png
security:
- kind: domain-security
  name: Spacebase Domain Security
  slug: spacebase-domain-security
  summary_line: TLSv1.3 · DMARC
slug: spacebase
tags:
- Company
- Meeting Rooms
- Event Spaces
- Co-Working
- Workspace Booking
- Venue Marketplace
- Booking
website: https://www.spacebase.com/en
---
