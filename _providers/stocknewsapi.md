---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    openapi_examples: documented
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
  score: 6.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON API for stock market and financial news data with filtering capabilities by ticker, date, sector, topic, and sentiment analysis.
  name: Stock News API
  slug: stock-news-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/stocknewsapi/rate-limits/stocknewsapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stocknewsapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stocknewsapi/plans/stocknewsapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stocknewsapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stocknewsapi/conventions/stocknewsapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stocknewsapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/stocknewsapi/authentication/stocknewsapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stocknewsapi-authentication.yml
- group: operate
  href: https://artifacts.apis.io/stocknewsapi/lifecycle/stocknewsapi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/stocknewsapi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stocknewsapi/lifecycle/stocknewsapi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stocknewsapi-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/stocknewsapi/llms/stocknewsapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stocknewsapi-llms.txt
- group: auth
  href: https://artifacts.apis.io/stocknewsapi/security/stocknewsapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stocknewsapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stocknewsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stocknewsapi.com/documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://stocknewsapi.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://stocknewsapi.com/status
- group: build
  title: ''
  type: Examples
  url: https://stocknewsapi.com/examples
- group: operate
  title: ''
  type: FAQ
  url: https://stocknewsapi.com/faq
- group: operate
  title: ''
  type: Forum
  url: https://stocknewsapi.com/forum
- group: operate
  title: ''
  type: Contact
  url: https://stocknewsapi.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://stocknewsapi.com/register
- group: start
  title: ''
  type: Login
  url: https://stocknewsapi.com/login
created: '2026-09-20'
description: StockNewsAPI provides a JSON API for stock market and financial news data. The service offers access to clean, relevant stock market news with advanced filtering capabilities including filtering by ticker, date, sector, topic, and more. The API allows developers to retrieve news for individual tickers, multiple tickers, general market news, and provides features like sentiment analysis, trending headlines, and historical data.
layout: provider
modified: '2026-09-20'
name: StockNewsAPI
nav: Providers
network: true
overview: 'StockNewsAPI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, News, Stocks, and Market Data.


  StockNewsAPI''s developer surface includes authentication, documentation, pricing, code examples, FAQ, signup flow, and 12 more developer resources.'
plans:
- name: StockNewsAPI Plans Pricing
  plan_count: 3
  slug: stocknewsapi-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: StockNewsAPI Rate Limits
  slug: stocknewsapi-rate-limits
score:
  band: thin
  composite: 28.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.35
      facet: regulatory
      mean: 20.6
      score: 11.6
      weight: 0.15
    base: 30.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.74
  coverage:
    artifact_dirs: 13
    catalog_earned: 59.0
    catalog_earned_first_party: 24.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 7.8
    developer_ergonomics: 25.6
    discoverability: 69.6
    operational_transparency: 54.8
  previous_composite: 28.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stocknewsapi/stocknewsapi-2026-10-11T130413.png
security:
- kind: authentication
  name: StockNewsAPI Authentication
  slug: stocknewsapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: StockNewsAPI Domain Security
  slug: stocknewsapi-domain-security
  summary_line: TLSv1.3
slug: stocknewsapi
tags:
- Company
- Finance
- News
- Stocks
- Market Data
website: https://stocknewsapi.com/
---
