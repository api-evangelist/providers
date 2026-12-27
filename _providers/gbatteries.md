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
  href: https://artifacts.apis.io/gbatteries/security/gbatteries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gbatteries-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gbatteries.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gbatteries.com/legal
- group: other
  href: https://artifacts.apis.io/gbatteries/privacy/gbatteries-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gbatteries-privacy-policy.yml
created: '2026-07-17'
description: GBatteries (GBatteries Energy Canada Inc.) is an Ottawa, Ontario battery technology company developing lithium-metal battery cells and an intelligent, adaptive battery management system for the next generation of electric mobility, from land to air. Its technology targets fast charging (sub-15-minute charge), high energy density (450+ Wh/kg), extended cycle life, and enhanced safety by actively reducing irreversible internal cell damage. The company reports 60+ granted or pending patents and 9+ years of R&D, and was surfaced as a Y Combinator portfolio company. GBatteries is a hardware and battery-management deeptech firm; it publishes no public developer API, SDK, or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gbatteries.png
layout: provider
modified: '2026-07-19'
name: Gbatteries
nav: Providers
network: true
overview: Gbatteries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Energy Storage, Electric Mobility, and Battery Management.
random_paper: 26
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 13.2
      score: 4.1
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.02
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gbatteries/gbatteries-2026-07-25T215505.png
security:
- kind: domain-security
  name: Gbatteries Domain Security
  slug: gbatteries-domain-security
  summary_line: TLSv1.3
slug: gbatteries
tags:
- Company
- Batteries
- Energy Storage
- Electric Mobility
- Battery Management
- Fast Charging
- Lithium Metal
- Deep Tech
- Hardware
website: https://www.gbatteries.com/
---
