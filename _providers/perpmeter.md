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
- description: Public read‑only API providing market sentiment data for Hyperliquid perpetual contracts. Returns JSON endpoints such as /api/v1/market.json. No authentication required.
  name: PerpMeter API
  slug: perpmeter-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/perpmeter/llms/perpmeter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/perpmeter-llms.txt
- group: other
  href: https://artifacts.apis.io/perpmeter/hosts/perpmeter-hosts.yml
  title: ''
  type: Hosts
  url: hosts/perpmeter-hosts.yml
- group: other
  href: https://artifacts.apis.io/perpmeter/vendors/perpmeter-vendors.yml
  title: ''
  type: Vendors
  url: vendors/perpmeter-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://perpmeter.com/privacy-perps/
- group: auth
  href: https://artifacts.apis.io/perpmeter/security/perpmeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/perpmeter-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://perpmeter.com/
- group: other
  title: ''
  type: Image
  url: https://perpmeter.com/favicon.svg
coverage:
  checked: '2026-12-15'
  detail: Provider offers public JSON endpoints but does not publish an OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://perpmeter.com/api/v1/market.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: PerpMeter provides a free, live sentiment meter for cryptocurrency perpetual contracts on the Hyperliquid exchange. It aggregates data on profitable traders' positions in SOL and BTC perpetuals, categorizing holdings by trader type and updating every ten minutes. No signup is required, and the service is offered as a public, read‑only API for developers and analysts interested in on‑chain trading behavior.
image: https://perpmeter.com/og/home.jpg
layout: provider
modified: '2026-12-14'
name: PerpMeter
nav: Providers
network: true
overview: PerpMeter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Finance, Market Data, and Sentiment.
random_paper: 20
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 20.6
      score: 4.8
      weight: 0.15
    base: 9.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.65
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PerpMeter Domain Security
  slug: perpmeter-domain-security
  summary_line: TLSv1.3 · DMARC
slug: perpmeter
tags:
- Company
- Cryptocurrency
- Finance
- Market Data
- Sentiment
website: https://perpmeter.com/
---
