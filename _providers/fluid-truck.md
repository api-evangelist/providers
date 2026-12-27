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
  href: https://artifacts.apis.io/fluid-truck/security/fluid-truck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluid-truck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluidtruck.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fluidtruck
- group: build
  href: https://artifacts.apis.io/fluid-truck/packages/fluid-truck-packages.yml
  title: ''
  type: Packages
  url: packages/fluid-truck-packages.yml
- group: agent
  href: https://artifacts.apis.io/fluid-truck/llms/fluid-truck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluid-truck-llms.txt
coverage:
  checked: '2026-08-16'
  detail: Fluid Truck is wound down — Chapter 11 in Delaware October 2024, assets sold to Kingbee Rentals December 2024, converted to Chapter 7 liquidation September 2025 — and fluidtruck.com now fails the TLS handshake outright on every request while app.fluidtruck.com returns Vercel DEPLOYMENT_NOT_FOUND, so there is no surface left to read and no archived evidence a developer program ever existed.
  evidence:
  - status: 0
    url: https://fluidtruck.com/
  - status: 301
    url: http://fluidtruck.com/
  - status: 404
    url: https://app.fluidtruck.com/
  - status: 200
    url: https://status.fluidtruck.com/
  - status: 200
    url: https://fluidtruck.github.io/helm-charts/index.yaml
  reason: defunct
  state: none
created: '2026-08-16'
description: 'Fluid Truck was a Denver, Colorado peer-to-peer commercial vehicle sharing platform founded in 2016 by James Eberhard and Jenifer Snyder, often described as "the Zipcar of commercial vehicles". It operated an app-based, self-service rental marketplace for cargo vans, box trucks and flatbeds across roughly 400 cities in 32 US states, and ran the Fluid Vehicle Investor Program (FVIP) through which individuals and small businesses bought fleets that Fluid managed and rented out. The company raised over $80 million in venture funding, filed for Chapter 11 bankruptcy in Delaware in October 2024 after an $20.6 million cash loss in 2023, sold substantially all assets to Kingbee Rentals in December 2024, and the case converted to Chapter 7 liquidation in September 2025. The company is wound down: no developer program, API documentation, or machine-readable contract was ever published, and its own web properties no longer serve a valid TLS certificate.'
layout: provider
modified: '2026-09-15'
name: Fluid Truck
nav: Providers
network: true
overview: Fluid Truck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Logistics, Vehicle Rental, and Fleet Management.
random_paper: 10
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fluid Truck Domain Security
  slug: fluid-truck-domain-security
  summary_line: DMARC
slug: fluid-truck
tags:
- Company
- Transportation
- Logistics
- Vehicle Rental
- Fleet Management
- Mobility
- Marketplace
- Defunct
website: https://fluidtruck.com/
---
