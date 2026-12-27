---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 2
  name: Trading 212 Agentic Access
  operation_count: 22
  slug: trading212-agentic-access
  summary_line: 22 operations · 10 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://live.trading212.com/api/v0
  baseurl_source: declared
  description: Access fundamental information about your trading account. Retrieve details such as your account ID, currency, and current cash balance.
  name: Trading 212 Accounts API
  slug: trading212-accounts-api
- baseURL: https://live.trading212.com/api/v0
  baseurl_source: declared
  description: Review your account's trading history. Access detailed records of past orders, dividend payments, and cash transactions, or generate downloadable CSV reports for analysis and record-keeping.
  name: Trading 212 Historical events API
  slug: trading212-historical-events-api
- baseURL: https://live.trading212.com/api/v0
  baseurl_source: declared
  description: Discover what you can trade. These endpoints provide comprehensive lists of all tradable instruments and the exchanges they belong to, including details like tickers and trading hours.
  name: Trading 212 Instruments API
  slug: trading212-instruments-api
- baseURL: https://live.trading212.com/api/v0
  baseurl_source: declared
  description: '**⚠️ Order Limitations** * Orders can be executed only in the **main account currency** Place, monitor, and cancel equity trade orders. This section provides the core functionality for programmaticall'
  name: Trading 212 Orders API
  slug: trading212-orders-api
- baseURL: https://live.trading212.com/api/v0
  baseurl_source: declared
  description: Manage your investment Pies. Use these endpoints to create, view, update, and delete your custom portfolios, making automated and diversified investing simple. **Deprecation notice:** The current stat
  name: Trading 212 Pies (Deprecated) API
  slug: trading212-pies-deprecated-api
- baseURL: https://live.trading212.com/api/v0
  baseurl_source: declared
  description: Get a real-time overview of all your open positions, including quantity, average price, and current profit or loss.
  name: Trading 212 Positions API
  slug: trading212-positions-api
artifact_total: 82
collections:
- collection_type: open
  name: Trading 212 Public Accounts API
  slug: open-trading212-accounts-api
- collection_type: open
  name: Trading 212 Public Accounts Historical events API
  slug: open-trading212-historical-events-api
- collection_type: open
  name: Trading 212 Public Accounts Instruments API
  slug: open-trading212-instruments-api
- collection_type: open
  name: Trading 212 Public Accounts Orders API
  slug: open-trading212-orders-api
- collection_type: open
  name: Trading 212 Public Accounts Pies (Deprecated) API
  slug: open-trading212-pies-deprecated-api
- collection_type: open
  name: Trading 212 Public Accounts Positions API
  slug: open-trading212-positions-api
common:
- group: other
  href: https://artifacts.apis.io/trading212/capabilities/trading212-capability-edges.yml
  title: Trading 212 Business Capability Map
  type: CapabilityMap
  url: capabilities/trading212-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://trading212.com
- group: agent
  href: https://artifacts.apis.io/trading212/agentic-access/trading212-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trading212-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trading212/security/trading212-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/trading212-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/trading212/security/trading212-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trading212-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trading212/authentication/trading212-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trading212-authentication.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trading212.com/legal-documentation/API-Terms_EN.pdf
- group: auth
  title: ''
  type: Authentication
  url: https://docs.trading212.com/api/section/authentication
- group: operate
  title: ''
  type: RateLimiting
  url: https://docs.trading212.com/api/section/rate-limiting/how-it-works
- group: operate
  title: ''
  type: Community
  url: https://community.trading212.com/
- group: operate
  title: ''
  type: HelpCentre
  url: https://helpcentre.trading212.com/
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/trading212/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/trading212/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/trading212/refs/heads/main/finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/trading212/terms/trading212-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trading212-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trading212/eligibility/trading212-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trading212-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trading212/ai-preferences/trading212-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trading212-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trading212/data-license/trading212-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trading212-data-license.yml
created: '2026-06-13'
description: Trading 212 is a commission-free investing platform offering a REST API for accessing portfolio data, managing orders, viewing positions, retrieving instrument metadata, and accessing account information. The API supports Invest and Stocks ISA account types and provides both a live trading environment and a paper trading (demo) environment for safe development and testing.
examples:
- key_count: 7
  name: Delete_Api_V0_Equity_Orders_Id
  slug: delete_api_v0_equity_orders_id
- key_count: 7
  name: Delete_Api_V0_Equity_Pies_Id
  slug: delete_api_v0_equity_pies_id
- key_count: 7
  name: Get_Api_V0_Equity_Account_Summary
  slug: get_api_v0_equity_account_summary
- key_count: 7
  name: Get_Api_V0_Equity_History_Dividends
  slug: get_api_v0_equity_history_dividends
- key_count: 7
  name: Get_Api_V0_Equity_History_Exports
  slug: get_api_v0_equity_history_exports
- key_count: 7
  name: Get_Api_V0_Equity_History_Orders
  slug: get_api_v0_equity_history_orders
- key_count: 7
  name: Get_Api_V0_Equity_History_Transactions
  slug: get_api_v0_equity_history_transactions
- key_count: 7
  name: Get_Api_V0_Equity_Metadata_Exchanges
  slug: get_api_v0_equity_metadata_exchanges
- key_count: 7
  name: Get_Api_V0_Equity_Metadata_Instruments
  slug: get_api_v0_equity_metadata_instruments
- key_count: 7
  name: Get_Api_V0_Equity_Orders
  slug: get_api_v0_equity_orders
- key_count: 7
  name: Get_Api_V0_Equity_Orders_Id
  slug: get_api_v0_equity_orders_id
- key_count: 7
  name: Get_Api_V0_Equity_Pies
  slug: get_api_v0_equity_pies
- key_count: 7
  name: Get_Api_V0_Equity_Pies_Id
  slug: get_api_v0_equity_pies_id
- key_count: 7
  name: Get_Api_V0_Equity_Positions
  slug: get_api_v0_equity_positions
- key_count: 7
  name: Post_Api_V0_Equity_History_Exports
  slug: post_api_v0_equity_history_exports
- key_count: 7
  name: Post_Api_V0_Equity_Orders_Limit
  slug: post_api_v0_equity_orders_limit
- key_count: 7
  name: Post_Api_V0_Equity_Orders_Market
  slug: post_api_v0_equity_orders_market
- key_count: 7
  name: Post_Api_V0_Equity_Orders_Stop
  slug: post_api_v0_equity_orders_stop
- key_count: 7
  name: Post_Api_V0_Equity_Orders_Stop_Limit
  slug: post_api_v0_equity_orders_stop_limit
- key_count: 7
  name: Post_Api_V0_Equity_Pies
  slug: post_api_v0_equity_pies
- key_count: 7
  name: Post_Api_V0_Equity_Pies_Id
  slug: post_api_v0_equity_pies_id
- key_count: 7
  name: Post_Api_V0_Equity_Pies_Id_Duplicate
  slug: post_api_v0_equity_pies_id_duplicate
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trading212.png
json_schemas:
- name: AccountBucketDetailedResponse
  property_count: 10
  slug: AccountBucketDetailedResponse
- name: AccountBucketInstrumentResult
  property_count: 6
  slug: AccountBucketInstrumentResult
- name: AccountBucketInstrumentsDetailedResponse
  property_count: 2
  slug: AccountBucketInstrumentsDetailedResponse
- name: AccountBucketResultResponse
  property_count: 6
  slug: AccountBucketResultResponse
- name: AccountSummary
  property_count: 5
  slug: AccountSummary
- name: Cash
  property_count: 3
  slug: Cash
- name: DividendDetails
  property_count: 3
  slug: DividendDetails
- name: DuplicateBucketRequest
  property_count: 2
  slug: DuplicateBucketRequest
- name: EnqueuedReportResponse
  property_count: 1
  slug: EnqueuedReportResponse
- name: Exchange
  property_count: 3
  slug: Exchange
- name: Fill
  property_count: 7
  slug: Fill
- name: FillWalletImpact
  property_count: 5
  slug: FillWalletImpact
- name: HistoricalOrder
  property_count: 2
  slug: HistoricalOrder
- name: HistoryDividendItem
  property_count: 11
  slug: HistoryDividendItem
- name: HistoryTransactionItem
  property_count: 5
  slug: HistoryTransactionItem
- name: Instrument
  property_count: 4
  slug: Instrument
- name: InstrumentIssue
  property_count: 2
  slug: InstrumentIssue
- name: InvestmentResult
  property_count: 4
  slug: InvestmentResult
- name: Investments
  property_count: 4
  slug: Investments
- name: LimitRequest
  property_count: 4
  slug: LimitRequest
- name: MarketRequest
  property_count: 3
  slug: MarketRequest
- name: Order
  property_count: 18
  slug: Order
- name: PaginatedResponseHistoricalOrder
  property_count: 2
  slug: PaginatedResponseHistoricalOrder
- name: PaginatedResponseHistoryDividendItem
  property_count: 2
  slug: PaginatedResponseHistoryDividendItem
- name: PaginatedResponseHistoryTransactionItem
  property_count: 2
  slug: PaginatedResponseHistoryTransactionItem
- name: PieRequest
  property_count: 6
  slug: PieRequest
- name: Position
  property_count: 8
  slug: Position
- name: PositionWalletImpact
  property_count: 5
  slug: PositionWalletImpact
- name: PublicReportRequest
  property_count: 3
  slug: PublicReportRequest
- name: ReportDataIncluded
  property_count: 4
  slug: ReportDataIncluded
- name: ReportResponse
  property_count: 6
  slug: ReportResponse
- name: StopLimitRequest
  property_count: 5
  slug: StopLimitRequest
- name: StopRequest
  property_count: 4
  slug: StopRequest
- name: Tax
  property_count: 4
  slug: Tax
- name: TimeEvent
  property_count: 2
  slug: TimeEvent
- name: TimeValidity
  property_count: 0
  slug: TimeValidity
- name: TradableInstrument
  property_count: 10
  slug: TradableInstrument
- name: WorkingSchedule
  property_count: 2
  slug: WorkingSchedule
jsonld:
- class_count: 0
  name: Api Context
  property_count: 0
  slug: api
- class_count: 38
  name: context Context
  property_count: 0
  slug: context
layout: provider
modified: '2026-09-16'
name: Trading 212
nav: Providers
network: true
overview: 'Trading 212 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Historical events API, Instruments API, and 3 more. Tagged areas include Investing, Finance, Trading, Stocks, and Portfolio.


  The Trading 212 catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Trading 212''s developer surface includes authentication and 17 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 14
rate_limits:
- limit_count: 18
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Trading 212 — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: trading212-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 20.6
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.63
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.7
    catalog_earned_first_party: 0.0
    catalog_gap: 56.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 76.0
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trading212/trading212-2026-06-20T195528.png
security:
- kind: authentication
  name: Trading 212 Authentication
  slug: trading212-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Trading 212 Domain Security
  slug: trading212-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Trading 212 Vulnerability Disclosure
  slug: trading212-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: trading212
tags:
- Investing
- Finance
- Trading
- Stocks
- Portfolio
- Commission-Free
- ISA
website: https://trading212.com
---
