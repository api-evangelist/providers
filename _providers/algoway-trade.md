---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Webhook intake that accepts TradingView alerts, Telegram signals and custom JSON payloads (ticker, order_action, order_contracts, order_type, price, sl_price, tp_price, platform_name) and routes them '
  name: AlgoWay Webhook Signal API
  slug: algoway-webhook-signal-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/algoway-trade/plans/algoway-trade-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/algoway-trade-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/algoway-trade/errors/algoway-trade-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/algoway-trade-error-codes.yml
- group: other
  href: https://artifacts.apis.io/algoway-trade/hosts/algoway-trade-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/algoway-trade-hosts.yml
- group: build
  href: https://artifacts.apis.io/algoway-trade/integrations/algoway-trade-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/algoway-trade-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/algoway-trade/vendors/algoway-trade-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/algoway-trade-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Algoway
- group: auth
  href: https://artifacts.apis.io/algoway-trade/security/algoway-trade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algoway-trade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://algoway.trade/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.algoway.trade/
- group: docs
  title: ''
  type: Documentation
  url: https://algoway.readme.io/docs
created: '2026-12-24'
description: AlgoWay (algoway.trade) is a trading automation service that receives webhook signals, such as TradingView alerts, Telegram signals and custom JSON payloads, and routes them as orders to connected broker and cryptocurrency exchange accounts, including MetaTrader 5, TradeLocker, cTrader and DXtrade. A payload carries the symbol, order action, volume, order type, stop loss, take profit and trading mode. The owner also lists two public helper APIs, a webhook JSON validator and a webhook safety check, with documentation at docs.algoway.trade.
layout: provider
modified: '2026-12-24'
name: AlgoWay
nav: Providers
network: true
overview: 'AlgoWay is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading APIs, Trading Automation, Webhook, and Financial Services.


  AlgoWay''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: AlgoWay Plans Pricing
  plan_count: 4
  slug: algoway-trade-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: AlgoWay Rate Limits
  slug: algoway-trade-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.91
      facet: regulatory
      mean: 20.6
      score: 7.9
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AlgoWay Domain Security
  slug: algoway-trade-domain-security
  summary_line: DMARC
slug: algoway-trade
tags:
- Company
- Trading APIs
- Trading Automation
- Webhook
- Financial Services
- Brokerage
- Cryptocurrency
- TradingView
website: https://algoway.trade/
---
