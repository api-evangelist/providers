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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/nd-x-app/well-known/nd-x-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nd-x-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/nd-x-app/hosts/nd-x-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nd-x-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/nd-x-app/vendors/nd-x-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nd-x-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/nd-x-app/security/nd-x-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nd-x-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nd-x.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nd-x.app/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL or MCP spec could be retrieved from the provider's hosts.
  evidence:
  - status: error
    url: https://api.nd-x.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: NDEX is a Swiss retro gaming price comparison platform that aggregates real sales data of retro video games and consoles in CHF. It provides calculated prices, including Pokémon card market values, based on actual Swiss transactions, helping collectors and buyers assess market values.
image: https://www.nd-x.app/opengraph-image
layout: provider
modified: '2026-11-19'
name: NDEX
nav: Providers
network: true
overview: NDEX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Retro Gaming, Price Comparison, Swiss Market, Collectibles, and Gaming.
random_paper: 21
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 15.1
      score: 13.7
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.31
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NDEX Domain Security
  slug: nd-x-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nd-x-app
tags:
- Retro Gaming
- Price Comparison
- Swiss Market
- Collectibles
- Gaming
website: https://nd-x.app/
---
