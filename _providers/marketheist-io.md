---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fetch historical OHLCV price data and run quantitative backtests on 20+ built-in technical indicators.
  name: MarketHeist Backtest API
  slug: marketheist-backtest-api
- baseURL: https://api.marketheist.io
  baseurl_source: declared
  description: Fetch historical OHLCV price data and run quantitative backtests on 20+ built-in technical indicators. All data is sourced from Yahoo Finance. Backtests run server-side on Cloudflare Workers.
  name: MarketHeist Backtest API API
  slug: marketheist-backtest-api-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/marketheist-io/rules/marketheist-io-rules.yml
  title: ''
  type: Spectral
  url: rules/marketheist-io-rules.yml
- group: design
  href: https://artifacts.apis.io/marketheist-io/json-ld/marketheist-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marketheist-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/marketheist-io/vocabulary/marketheist-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marketheist-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/marketheist-io/conformance/marketheist-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marketheist-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/marketheist-io/data-model/marketheist-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marketheist-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/marketheist-io/authentication/marketheist-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marketheist-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/marketheist-io/errors/marketheist-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marketheist-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/marketheist-io/llms/marketheist-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/marketheist-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/marketheist-io/well-known/marketheist-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marketheist-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/marketheist-io/hosts/marketheist-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marketheist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/marketheist-io/vendors/marketheist-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marketheist-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://marketheist.io/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/marketheist-io/security/marketheist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marketheist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marketheist.io/
- group: docs
  title: ''
  type: Documentation
  url: https://marketheist.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://marketheist.io/docs/
created: '2026-11-18'
description: MarketHeist provides free, no‑code quantitative investing tools that let users design portfolios, backtest strategies, and analyze market context using 30+ years of historical data. The platform runs entirely in the browser, offers AI‑callable APIs, and supports sharing and forking of portfolio models. It is educational, does not require an account for core features, and emphasizes composability and real‑time metrics.
image: https://marketheist.io/portfolio/og-image.png
json_schemas:
- name: BacktestConfig
  property_count: 7
  slug: marketheist-io-backtest-config
- name: BacktestResponse
  property_count: 8
  slug: marketheist-io-backtest-response
- name: Frequency
  property_count: 0
  slug: marketheist-io-frequency
- name: OhlcvResponse
  property_count: 3
  slug: marketheist-io-ohlcv-response
jsonld:
- class_count: 8
  name: Marketheist Io Context
  property_count: 37
  slug: marketheist-io-context
layout: provider
modified: '2026-11-18'
name: MarketHeist
nav: Providers
network: true
overview: 'MarketHeist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Backtest API API, and 1 more. Tagged areas include Finance, Investment, Portfolio, and Backtesting.


  The MarketHeist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MarketHeist''s developer surface includes authentication, getting-started guide, documentation, API reference, and 12 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MarketHeist API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: marketheist-io-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.14
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/marketheist-io/marketheist-io-2026-12-08T230148.png
security:
- kind: authentication
  name: MarketHeist Authentication
  slug: marketheist-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MarketHeist Domain Security
  slug: marketheist-io-domain-security
  summary_line: TLSv1.3
slug: marketheist-io
tags:
- Finance
- Investment
- Portfolio
- Backtesting
website: https://marketheist.io/
---
