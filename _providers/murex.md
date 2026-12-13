---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Murex Agentic Access
  operation_count: 49
  slug: murex-agentic-access
  summary_line: 49 operations · 6 acting
api_count: 5
apis:
- description: Comprehensive capital markets platform providing trading, risk management, and post-trade operations across all asset classes.
  name: Murex MX.3 Platform
  slug: murex-mx3-platform
- baseURL: https://api.murex.com/v1/position
  baseurl_source: spec
  description: Accounting entries and journal operations
  name: Murex Accounting API
  slug: murex-accounting-api
- baseURL: https://api.murex.com/v1/position
  baseurl_source: spec
  description: Cash flow projections and management
  name: Murex Cash Flows API
  slug: murex-cash-flows-api
- baseURL: https://api.murex.com/v1/posttrade
  baseurl_source: spec
  description: Collateral management and margin operations
  name: Murex Collateral API
  slug: murex-collateral-api
- baseURL: https://api.murex.com/v1/posttrade
  baseurl_source: spec
  description: Trade confirmation generation and matching
  name: Murex Confirmations API
  slug: murex-confirmations-api
- baseURL: https://api.murex.com/v1/marketdata
  baseurl_source: spec
  description: Yield curves and forward curves
  name: Murex Curves API
  slug: murex-curves-api
- baseURL: https://api.murex.com/v1/marketdata
  baseurl_source: spec
  description: Foreign exchange rates and crosses
  name: Murex FX Rates API
  slug: murex-fx-rates-api
- baseURL: https://api.murex.com/v1/trading
  baseurl_source: spec
  description: Financial instrument reference data
  name: Murex Instruments API
  slug: murex-instruments-api
- baseURL: https://api.murex.com/v1/risk
  baseurl_source: spec
  description: Risk limit monitoring and management
  name: Murex Limits API
  slug: murex-limits-api
- baseURL: https://api.murex.com/v1/trading
  baseurl_source: spec
  description: Order creation, modification, and lifecycle management
  name: Murex Orders API
  slug: murex-orders-api
- baseURL: https://api.murex.com/v1/position
  baseurl_source: spec
  description: Profit and loss calculations and reporting
  name: Murex P&L API
  slug: murex-p-l-api
- baseURL: https://api.murex.com/v1/trading
  baseurl_source: spec
  description: Trading portfolio and book management
  name: Murex Portfolios API
  slug: murex-portfolios-api
- baseURL: https://api.murex.com/v1/position
  baseurl_source: spec
  description: Portfolio position retrieval and management
  name: Murex Positions API
  slug: murex-positions-api
- baseURL: https://api.murex.com/v1/marketdata
  baseurl_source: spec
  description: Real-time and historical price quotes
  name: Murex Quotes API
  slug: murex-quotes-api
- baseURL: https://api.murex.com/v1/posttrade
  baseurl_source: spec
  description: Position and cash reconciliation operations
  name: Murex Reconciliations API
  slug: murex-reconciliations-api
- baseURL: https://api.murex.com/v1/marketdata
  baseurl_source: spec
  description: Market reference and static data
  name: Murex Reference Data API
  slug: murex-reference-data-api
- baseURL: https://api.murex.com/v1/risk
  baseurl_source: spec
  description: Regulatory capital and compliance metrics
  name: Murex Regulatory API
  slug: murex-regulatory-api
- baseURL: https://api.murex.com/v1/posttrade
  baseurl_source: spec
  description: Regulatory trade and transaction reporting
  name: Murex Regulatory Reporting API
  slug: murex-regulatory-reporting-api
- baseURL: https://api.murex.com/v1/risk
  baseurl_source: spec
  description: Greek and sensitivity calculations
  name: Murex Sensitivities API
  slug: murex-sensitivities-api
- baseURL: https://api.murex.com/v1/posttrade
  baseurl_source: spec
  description: Settlement instruction management and processing
  name: Murex Settlements API
  slug: murex-settlements-api
- baseURL: https://api.murex.com/v1/risk
  baseurl_source: spec
  description: Stress testing and scenario analysis
  name: Murex Stress Testing API
  slug: murex-stress-testing-api
- baseURL: https://api.murex.com/v1/trading
  baseurl_source: spec
  description: Trade execution and trade blotter operations
  name: Murex Trades API
  slug: murex-trades-api
- baseURL: https://api.murex.com/v1/risk
  baseurl_source: spec
  description: Value at Risk calculations and reports
  name: Murex VaR API
  slug: murex-var-api
- baseURL: https://api.murex.com/v1/marketdata
  baseurl_source: spec
  description: Volatility surfaces and skew data
  name: Murex Volatility API
  slug: murex-volatility-api
artifact_total: 62
collections:
- collection_type: open
  name: Murex MX.3 Market Data Accounting API
  slug: open-murex-accounting-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Cash Flows API
  slug: open-murex-cash-flows-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Collateral API
  slug: open-murex-collateral-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Confirmations API
  slug: open-murex-confirmations-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Curves API
  slug: open-murex-curves-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting FX Rates API
  slug: open-murex-fx-rates-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Instruments API
  slug: open-murex-instruments-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Limits API
  slug: open-murex-limits-api
- collection_type: open
  name: Murex MX.3 Market Data API
  slug: open-murex-market-data
- collection_type: open
  name: Murex MX.3 Market Data Accounting Orders API
  slug: open-murex-orders-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting P&L API
  slug: open-murex-p-l-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Portfolios API
  slug: open-murex-portfolios-api
- collection_type: open
  name: Murex MX.3 Position API
  slug: open-murex-position
- collection_type: open
  name: Murex MX.3 Market Data Accounting Positions API
  slug: open-murex-positions-api
- collection_type: open
  name: Murex MX.3 Post-Trade API
  slug: open-murex-post-trade
- collection_type: open
  name: Murex MX.3 Market Data Accounting Quotes API
  slug: open-murex-quotes-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Reconciliations API
  slug: open-murex-reconciliations-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Reference Data API
  slug: open-murex-reference-data-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Regulatory API
  slug: open-murex-regulatory-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Regulatory Reporting API
  slug: open-murex-regulatory-reporting-api
- collection_type: open
  name: Murex MX.3 Risk API
  slug: open-murex-risk
- collection_type: open
  name: Murex MX.3 Market Data Accounting Sensitivities API
  slug: open-murex-sensitivities-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Settlements API
  slug: open-murex-settlements-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Stress Testing API
  slug: open-murex-stress-testing-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Trades API
  slug: open-murex-trades-api
- collection_type: open
  name: Murex MX.3 Trading API
  slug: open-murex-trading
- collection_type: open
  name: Murex MX.3 Market Data Accounting VaR API
  slug: open-murex-var-api
- collection_type: open
  name: Murex MX.3 Market Data Accounting Volatility API
  slug: open-murex-volatility-api
common:
- group: commercial
  href: https://artifacts.apis.io/murex/plans/murex-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/murex-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/murex/rate-limits/murex-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/murex-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/murex/finops/murex-finops.yml
  title: ''
  type: FinOps
  url: finops/murex-finops.yml
- group: other
  href: https://artifacts.apis.io/murex/capabilities/murex-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/murex-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/murex/agentic-access/murex-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/murex-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/murex/security/murex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/murex-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/murex/authentication/murex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/murex-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/murex
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/murex
- group: company
  title: ''
  type: Website
  url: https://www.murex.com
- group: operate
  title: ''
  type: Support
  url: https://www.murex.com/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.murex.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.murex.com/en/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.murex.com/en/news
created: '2024-01-01'
description: Murex is a global fintech leader in trading, treasury, risk management and post-trade operations software. Their MX.3 platform provides comprehensive solutions for capital markets across asset classes.
finops:
- has_sources: false
  method: generated
  name: Murex Finops
  primary_unit: request
  service_category: API
  slug: murex-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/murex.png
json_schemas:
- name: Murex Position
  property_count: 23
  slug: murex-position
- name: Murex Trade
  property_count: 27
  slug: murex-trade
jsonld:
- class_count: 0
  name: Murex Context
  property_count: 11
  slug: murex-context
layout: provider
modified: '2026-05-19'
name: Murex
nav: Providers
network: true
overview: 'Murex publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Accounting API, Cash Flows API, Collateral API, and 21 more. Tagged areas include Capital Markets, Enterprise Software, Financial Services, Fintech, and Risk Management.


  The Murex catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Murex''s developer surface includes authentication, support, engineering blog, and 11 more developer resources.'
plans:
- name: Murex Plans Pricing
  plan_count: 3
  slug: murex-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Murex Rate Limits
  slug: murex-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Murex — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: murex-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 20.6
      score: 15.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 52.3
    catalog_earned_first_party: 0.0
    catalog_gap: 62.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 60.8
    developer_ergonomics: 14.0
    discoverability: 62.5
    operational_transparency: 11.9
  previous_composite: 26.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/murex/murex-2026-06-20T185859.png
security:
- kind: authentication
  name: Murex Authentication
  slug: murex-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Murex Domain Security
  slug: murex-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: murex
tags:
- Capital Markets
- Enterprise Software
- Financial Services
- Fintech
- Risk Management
- Trading
website: https://www.murex.com
---
