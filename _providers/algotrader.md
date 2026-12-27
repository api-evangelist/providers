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
- group: other
  href: https://artifacts.apis.io/algotrader/hosts/algotrader-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algotrader-hosts.yml
- group: other
  href: https://artifacts.apis.io/algotrader/vendors/algotrader-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algotrader-vendors.yml
- group: auth
  href: https://artifacts.apis.io/algotrader/security/algotrader-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algotrader-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/algotrader
created: '2026-09-24'
description: Algotrader is a fintech company that provides algorithmic trading solutions and APIs for developers to integrate automated trading strategies. The company focuses on delivering low-latency market data, order execution, and portfolio management tools for both retail and institutional clients. Algotrader aims to democratize access to sophisticated trading algorithms through a robust developer platform. and added to the network as a stub for full-pipeline profiling.
layout: provider
modified: '2026-09-24'
name: Algotrader
nav: Providers
network: true
overview: Algotrader is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Algorithmic Trading, Developer Platform, and Finance.
random_paper: 21
score:
  band: minimal
  composite: 1.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.69
  coverage:
    artifact_dirs: 5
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
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 1.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/algotrader/algotrader-2026-11-03T120626.png
security:
- kind: domain-security
  name: Algotrader Domain Security
  slug: algotrader-domain-security
  summary_line: TLSv1.3 · DMARC
slug: algotrader
tags:
- Company
- Fintech
- Algorithmic Trading
- Developer Platform
- Finance
website: https://equityzen.com/company/algotrader
---
