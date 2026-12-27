---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for TradeChainly platform providing crypto trading journal functionalities.
  name: TradeChainly API
  slug: tradechainly-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/tradechainly-com/plans/tradechainly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tradechainly-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/tradechainly-com/llms/tradechainly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tradechainly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tradechainly-com/well-known/tradechainly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tradechainly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tradechainly-com/hosts/tradechainly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tradechainly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tradechainly-com/vendors/tradechainly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tradechainly-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tradechainly.com/privacyPolicy
- group: commercial
  title: ''
  type: Pricing
  url: https://tradechainly.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://tradechainly.com/blog
- group: auth
  href: https://artifacts.apis.io/tradechainly-com/security/tradechainly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tradechainly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tradechainly.com/
coverage:
  checked: '2026-11-27'
  detail: Main site and app return HTML pages for /openapi.json, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 404
    url: https://tradechainly.com/openapi.json
  - status: 200
    url: https://app.tradechainly.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TradeChainly provides a crypto trading journal and analytics platform that syncs spot and futures trades from major exchanges such as Binance, Bybit, Coinbase, Crypto.com, Kraken, KuCoin and OKX. Users can track performance, review trade history, and access a 7‑day free trial without a credit card. The service offers comprehensive dashboards, portfolio insights, and automated data import to help traders make informed decisions.
image: https://tradechainly.com/images/App%20Logo/og-image-final.png
layout: provider
modified: '2026-11-26'
name: TradeChainly
nav: Providers
network: true
overview: 'TradeChainly is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Trading, Journals, Analytics, and Platform.


  TradeChainly''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: TradeChainly Plans Pricing
  plan_count: 1
  slug: tradechainly-com-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.6
      score: 11.9
      weight: 0.15
    base: 13.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TradeChainly Domain Security
  slug: tradechainly-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tradechainly-com
tags:
- Cryptocurrency
- Trading
- Journals
- Analytics
- Platform
website: https://tradechainly.com/
---
