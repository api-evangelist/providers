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
  href: https://artifacts.apis.io/infocast/security/infocast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/infocast-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/infocast
- group: company
  title: ''
  type: Website
  url: https://infocastinc.com/
- group: other
  title: ''
  type: Events
  url: https://infocastinc.com/events/
- group: company
  title: ''
  type: About
  url: https://infocastinc.com/about/
- group: other
  title: ''
  type: Parent Company
  url: https://www.clarionevents.com/
created: '2024-01-15'
description: Infocast is an event management company (acquired by Clarion Events in 2024) that has produced premier deal-making conferences and summits for more than 35 years across energy, finance, infrastructure, manufacturing, and emerging technology sectors. Infocast does not currently publish a public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/infocast.png
layout: provider
modified: '2026-04-28'
name: Infocast
nav: Providers
network: true
overview: Infocast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Conferences, Energy, Event, Industry Intelligence, and Infrastructure.
random_paper: 15
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.13
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/infocast/infocast-2026-06-20T183339.png
security:
- kind: domain-security
  name: Infocast Domain Security
  slug: infocast-domain-security
  summary_line: TLSv1.3 · HSTS
slug: infocast
tags:
- Conferences
- Energy
- Event
- Industry Intelligence
- Infrastructure
website: https://infocastinc.com/
---
