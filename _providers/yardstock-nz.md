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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/yardstock-nz/llms/yardstock-nz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yardstock-nz-llms.txt
- group: other
  href: https://artifacts.apis.io/yardstock-nz/a2a/yardstock-nz-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/yardstock-nz-a2a.yml
- group: other
  href: https://artifacts.apis.io/yardstock-nz/hosts/yardstock-nz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yardstock-nz-hosts.yml
- group: other
  href: https://artifacts.apis.io/yardstock-nz/vendors/yardstock-nz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yardstock-nz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/yardstock-nz/security/yardstock-nz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yardstock-nz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yardstock.nz/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite probing known hosts.
  evidence:
  - status: 405
    url: https://stock.yardstock.nz/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: YardStock is a New Zealand based online marketplace that aggregates used car listings from over 438 dealer yards across the country. It provides a searchable platform where consumers can browse, compare, and find detailed information on a wide range of used vehicles, including price, specifications, and dealer contact details. The service aims to simplify the car buying process by offering live stock data directly from dealers, enabling transparent pricing and convenient access to a large inventory of pre-owned cars throughout New Zealand.
layout: provider
modified: '2026-11-28'
name: YardStock
nav: Providers
network: true
overview: YardStock is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Used Cars, New Zealand, Automotive, and Search.
random_paper: 17
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.08
  coverage:
    artifact_dirs: 8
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
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YardStock Domain Security
  slug: yardstock-nz-domain-security
  summary_line: TLSv1.3
slug: yardstock-nz
tags:
- Marketplace
- Used Cars
- New Zealand
- Automotive
- Search
website: https://yardstock.nz/
---
