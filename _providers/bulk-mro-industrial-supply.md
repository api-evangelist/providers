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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/bulk-mro-industrial-supply/hosts/bulk-mro-industrial-supply-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bulk-mro-industrial-supply-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://bulkmro.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://bulkmro.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/bulk-mro-industrial-supply/security/bulk-mro-industrial-supply-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bulk-mro-industrial-supply-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bulkmro.com
coverage:
  checked: '2026-12-13'
  detail: The website is a WordPress site with no machine‑readable API specification; attempts to fetch common OpenAPI paths returned 404.
  evidence:
  - status: 404
    url: https://bulkmro.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-13'
description: Bulk MRO Industrial Supply is an India‑based B2B procurement and supply chain platform offering a wide range of products and services across categories such as manufacturing, chemicals, pharmaceuticals, and infrastructure. Founded in 2015, the company provides integrated solutions for procurement, financing, cross‑border trade, fulfillment, and turnkey project execution, serving global enterprises with a network of over 1.5 million products. It aims to streamline sourcing, improve working capital, and enhance supply‑chain resilience for its customers.
layout: provider
modified: '2026-12-13'
name: Bulk MRO Industrial Supply
nav: Providers
network: true
overview: 'Bulk MRO Industrial Supply is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Supply Chain, B2B, and India.


  Bulk MRO Industrial Supply''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 5.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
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
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 3.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bulk MRO Industrial Supply Domain Security
  slug: bulk-mro-industrial-supply-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bulk-mro-industrial-supply
tags:
- Company
- Procurement
- Supply Chain
- B2B
- India
website: https://bulkmro.com
---
