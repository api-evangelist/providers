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
api_count: 1
apis:
- description: Developer portal for Gridbert MCP service offering chatbot memory and electricity cost calculations.
  name: Gridbert API
  slug: gridbert-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/gridbert-at/llms/gridbert-at-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gridbert-at-llms.txt
- group: other
  href: https://artifacts.apis.io/gridbert-at/hosts/gridbert-at-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gridbert-at-hosts.yml
- group: other
  href: https://artifacts.apis.io/gridbert-at/vendors/gridbert-at-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gridbert-at-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gridbert-at/security/gridbert-at-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gridbert-at-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gridbert.at/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://gridbert.at/openapi.json
  - status: 404
    url: https://app.gridbert.at/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gridbert provides an MCP service for Austrian households, offering a chatbot memory for energy situations and deterministic calculations for electricity costs. It aims to give customers a personalized energy overview and free service for households, supporting both German and English languages. The platform integrates with APIs like api.gridbert.at and offers a developer portal for integration.
image: https://www.gridbert.at/gridbert-icon-1024.png
layout: provider
modified: '2026-11-10'
name: Gridbert
nav: Providers
network: true
overview: Gridbert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, MCP, Austria, Chatbots, and Free.
random_paper: 29
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gridbert-at/gridbert-at-2026-12-08T213310.png
security:
- kind: domain-security
  name: Gridbert Domain Security
  slug: gridbert-at-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gridbert-at
tags:
- Energy
- MCP
- Austria
- Chatbots
- Free
website: https://www.gridbert.at/
---
