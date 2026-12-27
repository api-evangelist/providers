---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- description: Read‑only market data API providing pricing, valuation, factor and index information via HTTP GET endpoints.
  name: Contivo Trader API
  slug: contivo-trader-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/contivo-trader/hosts/contivo-trader-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contivo-trader-hosts.yml
- group: other
  href: https://artifacts.apis.io/contivo-trader/vendors/contivo-trader-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contivo-trader-vendors.yml
- group: auth
  href: https://artifacts.apis.io/contivo-trader/security/contivo-trader-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contivo-trader-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://contivo-trader.supersubject.ai/server.json
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://contivo-trader.supersubject.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Contivo Trader provides a Market Data Cloud Platform (MCP) that offers read‑only, streamable HTTP access to a self‑built market database covering A‑share, Hong Kong and US equities, futures, indices, factor data, valuation metrics and point‑in‑time snapshots. The service exposes tools such as get_prices, get_valuation, get_factor and index_ to retrieve pricing, fundamental and factor information for research and analytics purposes. No authentication is required, and data is delivered in JSON format suitable for integration into trading, risk, or data‑science pipelines.
json_schemas:
- name: PostV1AgentsConnectRequest
  property_count: 3
  slug: contivo-trader-post-v1-agents-connect-request
jsonld:
- class_count: 1
  name: Contivo Trader Context
  property_count: 3
  slug: contivo-trader-context
layout: provider
modified: '2026-12-04'
name: Contivo Trader
nav: Providers
network: true
overview: 'Contivo Trader is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Market Data, Finance, Stocks, Futures, and Valuation.


  The Contivo Trader catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Contivo Trader''s developer surface includes documentation and 3 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Contivo Trader API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: contivo-trader-rules
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.28
      facet: regulatory
      mean: 20.6
      score: 5.4
      weight: 0.15
    base: 12.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 9.9
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Contivo Trader Domain Security
  slug: contivo-trader-domain-security
  summary_line: TLSv1.3 · DMARC
slug: contivo-trader
tags:
- Market Data
- Finance
- Stocks
- Futures
- Valuation
---
