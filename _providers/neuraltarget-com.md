---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 1
apis:
- description: Public read‑only catalog of active trading strategies; supports listing, filtering and metadata retrieval.
  name: NeuralTarget Public Catalog API
  slug: neuraltarget-public-catalog-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/neuraltarget-com/plans/neuraltarget-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neuraltarget-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/neuraltarget-com/llms/neuraltarget-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neuraltarget-com-llms.txt
- group: other
  href: https://artifacts.apis.io/neuraltarget-com/hosts/neuraltarget-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neuraltarget-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/neuraltarget-com/vendors/neuraltarget-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neuraltarget-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://neuraltarget.com/auth/register
- group: auth
  href: https://artifacts.apis.io/neuraltarget-com/security/neuraltarget-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neuraltarget-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neuraltarget.com
- group: docs
  title: ''
  type: Documentation
  url: https://neuraltarget.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://neuraltarget.com/en/docs
- group: operate
  title: ''
  type: Support
  url: https://neuraltarget.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://neuraltarget.com/en/plans
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neuraltarget.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neuraltarget.com/legal/privacy
coverage:
  checked: '2026-12-12'
  detail: Developer documentation provides only endpoint listings without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://neuraltarget.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-12'
description: NeuralTarget provides a subscription marketplace for pre‑built, backtested automated trading strategies. Users can browse strategies across Forex, Stocks, and Crypto, filter by market, broker, symbol and timeframe, then download a ready‑to‑run file for platforms such as MetaTrader 4, MetaTrader 5, TradingView (Pine Script) and FreqTrade. The site offers documentation, pricing plans, and a free account creation flow, emphasizing validated performance metrics like annual return and drawdown for each strategy.
layout: provider
modified: '2026-12-12'
name: NeuralTarget Strategy Catalog API
nav: Providers
network: true
overview: 'NeuralTarget Strategy Catalog API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading, Marketplace, Strategies, and Automation.


  NeuralTarget Strategy Catalog API''s developer surface includes signup flow, documentation, getting-started guide, support, pricing, and 8 more developer resources.'
plans:
- name: NeuralTarget Strategy Catalog API Plans Pricing
  plan_count: 5
  slug: neuraltarget-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 20.6
      score: 13.6
      weight: 0.15
    base: 24.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 47.0
    catalog_earned_first_party: 12.0
    catalog_gap: 68.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NeuralTarget Strategy Catalog API Domain Security
  slug: neuraltarget-com-domain-security
  summary_line: TLSv1.3
slug: neuraltarget-com
tags:
- Company
- Trading
- Marketplace
- Strategies
- Automation
website: https://neuraltarget.com
---
