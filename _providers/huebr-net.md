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
  href: https://artifacts.apis.io/huebr-net/hosts/huebr-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/huebr-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/huebr-net/vendors/huebr-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/huebr-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.huebr.net/terms
- group: operate
  title: ''
  type: Support
  url: https://www.huebr.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.huebr.net/privacy
- group: auth
  href: https://artifacts.apis.io/huebr-net/security/huebr-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huebr-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://huebr.net/
coverage:
  checked: '2026-11-12'
  detail: OpenAPI spec fetch at https://api.huebr.net/openapi.json returned HTTP 502, and no other contract locations yielded a parsable spec.
  evidence:
  - status: 502
    url: https://api.huebr.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Huebr provides a prediction market platform offering live odds from Polymarket, Kalshi, PredictIt, and Manifold, aggregated across venues. It delivers consensus prices, arbitrage signals, and mispricing insights via MCP and REST APIs, enabling AI agents to access market data for decision-making and strategy development. The service focuses on AI-driven forecasting and analytics, presenting a comprehensive view of market sentiment for emerging AI applications.
image: https://huebr.net/opengraph-image?181e425d6eafa245
layout: provider
modified: '2026-11-11'
name: huebr
nav: Providers
network: true
overview: 'huebr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Prediction-Market, Artificial Intelligence, Analytics, Odds, and Forecasting.


  huebr''s developer surface includes support and 6 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 9.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.55
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huebr-net/huebr-net-2026-12-08T215335.png
security:
- kind: domain-security
  name: huebr Domain Security
  slug: huebr-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: huebr-net
tags:
- Prediction-Market
- Artificial Intelligence
- Analytics
- Odds
- Forecasting
website: https://huebr.net/
---
