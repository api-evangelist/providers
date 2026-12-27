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
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/proof-trading/conformance/proof-trading-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proof-trading-conformance.yml
- group: other
  href: https://artifacts.apis.io/proof-trading/hosts/proof-trading-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proof-trading-hosts.yml
- group: auth
  href: https://artifacts.apis.io/proof-trading/security/proof-trading-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proof-trading-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prooftrading.com
- group: company
  title: ''
  type: Blog
  url: https://medium.com/prooftrading/latest
coverage:
  checked: '2026-12-23'
  detail: Proof Trading is an execution-only institutional equities broker whose clients reach its algos over private FIX sessions; prooftrading.com publishes algo guides, research PDFs and engineering posts but no developer documentation, FIX rules of engagement, SDK or machine-readable contract, and api.prooftrading.com serves only a "Model Data" single-page app shell.
  evidence:
  - status: 200
    url: https://prooftrading.com
  - status: 200
    url: https://prooftrading.com/offerings/
  - status: 200
    url: https://prooftrading.com/technology/
  - status: 200
    url: https://api.prooftrading.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Proof Trading provides a cloud‑based institutional equities execution platform. As an execution‑only broker‑dealer, it builds algorithms and offers transparent trading services to institutional clients. The company operates its own trading platform in the cloud and supplies research, tools, and market data resources.
layout: provider
modified: '2026-12-23'
name: Proof Trading
nav: Providers
network: true
overview: 'Proof Trading is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Equities Execution, Broker-Dealer, Institutional Trading, Cloud Trading Platform, and Market Research.


  Proof Trading''s developer surface includes engineering blog and 4 more developer resources.'
plans:
- name: Proof Trading Plans Pricing
  plan_count: 0
  slug: proof-trading-plans-pricing
random_paper: 20
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 20.6
      score: 10.7
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.43
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Proof Trading Domain Security
  slug: proof-trading-domain-security
  summary_line: TLSv1.3
slug: proof-trading
tags:
- Equities Execution
- Broker-Dealer
- Institutional Trading
- Cloud Trading Platform
- Market Research
website: https://prooftrading.com
---
