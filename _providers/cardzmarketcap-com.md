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
- description: Public read‑only JSON API providing daily market‑cap indexes for graded Pokémon and One‑Piece cards.
  name: CardZ Marketcap API
  slug: cardz-marketcap-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/cardzmarketcap-com/llms/cardzmarketcap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardzmarketcap-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cardzmarketcap-com/hosts/cardzmarketcap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardzmarketcap-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardzmarketcap-com/vendors/cardzmarketcap-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardzmarketcap-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cardzmarketcap-com/security/cardzmarketcap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardzmarketcap-com-domain-security.yml
- group: company
  href: https://cardzmarketcap.com/
  title: ''
  type: Website
  url: https://cardzmarketcap.com/?utm_source=apisio&utm_medium=directory&utm_campaign=backlinks_2026q4
- group: docs
  title: ''
  type: Documentation
  url: https://cardzmarketcap.com/data
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardzmarketcap.com/terms
coverage:
  checked: '2026-11-16'
  detail: Documentation provides endpoint details in HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec.
  evidence:
  - status: 200
    url: https://cardzmarketcap.com/data
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: CardZ Marketcap provides a free, keyless public JSON API delivering daily market-cap indexes for graded Pokémon and One Piece trading cards at PSA 10 grade. The service aggregates verified PSA 10 populations and reference prices to calculate market caps, updating daily. It offers open, read‑only endpoints without authentication, supporting queries by scope (all, Pokémon, One‑Piece, watchlist) and individual card lookups. The API is documented at https://cardzmarketcap.com/data and is intended for fair‑use, attribution, and market intelligence purposes.
image: https://cardzmarketcap.com/brand/og-light.png
layout: provider
modified: '2026-11-16'
name: CardZ Marketcap
nav: Providers
network: true
overview: 'CardZ Marketcap is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading Cards, Market Data, and PSA.


  CardZ Marketcap''s developer surface includes documentation and 6 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 9.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.9
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CardZ Marketcap Domain Security
  slug: cardzmarketcap-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cardzmarketcap-com
tags:
- Company
- Trading Cards
- Market Data
- PSA
website: https://cardzmarketcap.com/
---
