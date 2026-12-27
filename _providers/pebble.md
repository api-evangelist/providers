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
  href: https://artifacts.apis.io/pebble/security/pebble-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pebble-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pebblelife.com
- group: company
  title: ''
  type: Blog
  url: https://pebblelife.com/insights
- group: operate
  title: ''
  type: Support
  url: https://pebblelife.com/faq
- group: start
  title: ''
  type: Login
  url: https://pebblelife.com/customer-portal/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pebblelife.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pebblelife.com/privacy-policy
- group: other
  href: https://artifacts.apis.io/pebble/privacy/pebble-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pebble-privacy-policy.yml
created: '2026-07-17'
description: Pebble is a Silicon Valley electric-vehicle and consumer-hardware company that designs and manufactures the Pebble Flow, an all-electric travel trailer (RV) with an integrated battery, solar, and motor-assist drivetrain. The product line pairs the trailer with the Pebble mobile app for remote control and monitoring, offering features such as autonomous "Magic Hitch" coupling, remote-control positioning, automatic leveling and setup, and up to seven days of off-grid capability. Backed by Lightspeed Venture Partners, Pebble sells direct-to-consumer under the tagline "Where Home Meets the Road." As of this enrichment pass Pebble publishes no public developer API, developer portal, or documented API surface; its only software touchpoint is the consumer-facing Pebble Control Center app.
image: https://pebblelife.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Pebble
nav: Providers
network: true
overview: 'Pebble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Electric Vehicles, Recreational Vehicles, and Consumer Hardware.


  Pebble''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pebble/pebble-2026-09-02T150931.png
security:
- kind: domain-security
  name: Pebble Domain Security
  slug: pebble-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pebble
tags:
- Company
- Automotive
- Electric Vehicles
- Recreational Vehicles
- Consumer Hardware
- Mobility
- Travel
- IoT
website: https://pebblelife.com
---
