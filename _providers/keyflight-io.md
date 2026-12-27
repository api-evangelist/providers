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
  href: https://artifacts.apis.io/keyflight-io/security/keyflight-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyflight-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keyflight.io/
created: '2026-12-25'
description: KeyFlight PNR Converter provides a free dummy flight ticket generator and PNR reservation service. Users can quickly create a realistic flight itinerary, complete with airline details, departure and arrival times, airport codes, and a verifiable PNR number. The service is aimed at visa applicants and travelers needing a temporary reservation for embassy or travel documentation, offering tickets that are valid for short periods (typically 1‑3 days) and can be customized for various travel scenarios. It also includes sample hotel bookings and other travel‑related details to enhance the realism of the generated documents.
layout: provider
modified: '2026-12-25'
name: KeyFlight PNR Converter
nav: Providers
network: true
overview: KeyFlight PNR Converter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Flights, Visa, PNR, Dummy Ticket, and Travel.
random_paper: 28
score:
  band: minimal
  composite: 2.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.37
  coverage:
    artifact_dirs: 4
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: KeyFlight PNR Converter Domain Security
  slug: keyflight-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: keyflight-io
tags:
- Flights
- Visa
- PNR
- Dummy Ticket
- Travel
website: https://keyflight.io/
---
