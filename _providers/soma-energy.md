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
  href: https://artifacts.apis.io/soma-energy/security/soma-energy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soma-energy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soma.energy
- group: operate
  title: ''
  type: Support
  url: https://soma.energy/contact
created: '2026-07-17'
description: 'Soma Energy is an AI-powered energy intelligence platform that optimizes how power is produced, stored, and consumed. Founded by former Amazon and technology leaders, it coordinates power generation, battery storage, and large energy consumers such as data centers. Its Intelligence Platform combines three products: AI Trader, which automates energy procurement, hedging, and dispatch for independent power producers (IPPs); BESS Dispatcher, which manages battery energy storage systems; and Load Optimizer, which coordinates data-center workloads with grid conditions to cut energy costs and turn facilities into flexible grid assets. Soma Energy is an early-stage company backed by Uncork Capital. As of this profile the company exposes no public API, developer platform, or documentation.'
image: https://cdn.prod.website-files.com/6764200aac17a9824b000cf5/68eca865e994347781c3d3c0_soma-logo.svg
layout: provider
modified: '2026-07-21'
name: Soma Energy
nav: Providers
network: true
overview: 'Soma Energy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Artificial Intelligence, Energy Trading, and Battery Storage.


  Soma Energy''s developer surface includes support and 2 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 13.2
      score: 1.8
      weight: 0.15
    base: 5.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.05
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soma-energy/soma-energy-2026-09-02T160148.png
security:
- kind: domain-security
  name: Soma Energy Domain Security
  slug: soma-energy-domain-security
  summary_line: TLSv1.3 · HSTS
slug: soma-energy
tags:
- Company
- Energy
- Artificial Intelligence
- Energy Trading
- Battery Storage
- Data Center
- Grid Optimization
- Clean Energy
website: https://soma.energy
---
