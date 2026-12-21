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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tiingo Agentic Access
  operation_count: 37
  slug: tiingo-agentic-access
  summary_line: 37 operations
api_count: 1
apis:
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The BOATS API from Tiingo — 2 operation(s) for boats.
  name: Tiingo BOATS API
  slug: tiingo-boats-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Corporate Actions API from Tiingo — 5 operation(s) for corporate actions.
  name: Tiingo Corporate Actions API
  slug: tiingo-corporate-actions-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Crypto API from Tiingo — 3 operation(s) for crypto.
  name: Tiingo Crypto API
  slug: tiingo-crypto-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Crypto Yield API from Tiingo — 4 operation(s) for crypto yield.
  name: Tiingo Crypto Yield API
  slug: tiingo-crypto-yield-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The End-of-Day API from Tiingo — 2 operation(s) for end-of-day.
  name: Tiingo End Of Day API
  slug: tiingo-end-of-day-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Equity Realtime API from Tiingo — 2 operation(s) for equity realtime.
  name: Tiingo Equity Realtime API
  slug: tiingo-equity-realtime-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Forex API from Tiingo — 2 operation(s) for forex.
  name: Tiingo Forex API
  slug: tiingo-forex-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Fund Fees API from Tiingo — 2 operation(s) for fund fees.
  name: Tiingo Fund Fees API
  slug: tiingo-fund-fees-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Fundamentals API from Tiingo — 4 operation(s) for fundamentals.
  name: Tiingo Fundamentals API
  slug: tiingo-fundamentals-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The IEX API from Tiingo — 2 operation(s) for iex.
  name: Tiingo IEX API
  slug: tiingo-iex-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The News API from Tiingo — 3 operation(s) for news.
  name: Tiingo News API
  slug: tiingo-news-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  description: The Small Exchange API from Tiingo — 4 operation(s) for small exchange.
  name: Tiingo Small Exchange API
  slug: tiingo-small-exchange-api
- baseURL: https://api.tiingo.com/tiingo/daily
  baseurl_source: declared
  conformant_ops: 1
  description: The Utilities API from Tiingo — 2 operation(s) for utilities.
  name: Tiingo Utilities API
  slug: tiingo-utilities-api
artifact_total: 62
asyncapis:
- description: Tiingo's WebSocket streaming interface for real-time market data. Clients subscribe and unsubscribe to data feeds by sending a JSON request containing eventName, an authorization API token, and eventD
  name: Tiingo WebSocket API
  slug: tiingo-websockets-asyncapi
collections:
- collection_type: postman
  name: Tiingo API
  slug: postman-tiingo
- collection_type: open
  name: Tiingo API
  slug: open-tiingo
common:
- group: build
  href: https://artifacts.apis.io/tiingo/packages/tiingo-packages.yml
  title: ''
  type: SDKs
  url: packages/tiingo-packages.yml
- group: build
  href: https://artifacts.apis.io/tiingo/packages/tiingo-packages.yml
  title: ''
  type: Packages
  url: packages/tiingo-packages.yml
- group: design
  href: https://artifacts.apis.io/tiingo/rules/tiingo-rules.yml
  title: ''
  type: Spectral
  url: rules/tiingo-rules.yml
- group: design
  href: https://artifacts.apis.io/tiingo/json-ld/tiingo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiingo-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiingo/vocabulary/tiingo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiingo-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/tiingo/hosts/tiingo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tiingo-hosts.yml
- group: other
  href: https://artifacts.apis.io/tiingo/vendors/tiingo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tiingo-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.tiingo.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/tiingo/overview
- group: agent
  href: https://artifacts.apis.io/tiingo/agentic-access/tiingo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiingo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tiingo/security/tiingo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiingo-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tiingo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tiingo
- group: start
  title: ''
  type: Portal
  url: https://www.tiingo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.tiingo.com/documentation/general/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tiingo.com/about/pricing
- group: commercial
  href: https://artifacts.apis.io/tiingo/plans/tiingo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tiingo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tiingo/rate-limits/tiingo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tiingo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tiingo/finops/tiingo-finops.yml
  title: ''
  type: FinOps
  url: finops/tiingo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tiingo.com/blog/feed/
- group: docs
  href: https://artifacts.apis.io/tiingo/asyncapi/tiingo-websockets-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/tiingo-websockets-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/tiingo/mcp/tiingo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tiingo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tiingo/llms/tiingo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tiingo-llms.txt
- group: other
  href: https://artifacts.apis.io/tiingo/overlays/tiingo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiingo-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/tiingo/conformance/tiingo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiingo-conformance.yml
- group: design
  href: https://artifacts.apis.io/tiingo/errors/tiingo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiingo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiingo/lifecycle/tiingo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiingo-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiingo.com/
- group: operate
  href: https://artifacts.apis.io/tiingo/changelog/tiingo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiingo-changelog.yml
- group: auth
  href: https://artifacts.apis.io/tiingo/authentication/tiingo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiingo-authentication.yml
- group: design
  href: https://artifacts.apis.io/tiingo/conventions/tiingo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiingo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tiingo/data-model/tiingo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiingo-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tiingo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  title: ''
  type: APIReference
  url: https://www.tiingo.com/documentation/general/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tiingo.com/documentation/general/connecting
- group: operate
  title: ''
  type: Support
  url: https://www.tiingo.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiingo.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiingo.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://www.tiingo.com/
- group: commercial
  href: https://artifacts.apis.io/tiingo/terms/tiingo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tiingo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tiingo/privacy/tiingo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tiingo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tiingo/eligibility/tiingo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tiingo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tiingo/ai-preferences/tiingo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tiingo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tiingo/data-license/tiingo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tiingo-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: Documentation is public but no machine‑readable OpenAPI/AsyncAPI contract is published; only generated specs exist.
  evidence:
  - status: 200
    url: https://www.tiingo.com/documentation/forex
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-08'
description: Tiingo offers a comprehensive suite of financial market data APIs covering US equities, cryptocurrency, foreign exchange, fundamentals, and news. The platform provides both REST and WebSocket endpoints for end‑of‑day prices, intraday IEX data, crypto market data, forex rates, fundamental company information, and real‑time news feeds. Designed for quantitative researchers, developers, and traders, Tiingo’s APIs enable seamless integration of high‑quality, low‑latency data into applications and trading strategies.
finops:
- has_sources: true
  method: derived
  name: Tiingo Finops
  primary_unit: subscription
  service_category: ''
  slug: tiingo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tiingo.png
json_schemas:
- name: BoatsPriceBar
  property_count: 6
  slug: tiingo-boats-price-bar
- name: BoatsTopOfBook
  property_count: 17
  slug: tiingo-boats-top-of-book
- name: CryptoMeta
  property_count: 5
  slug: tiingo-crypto-meta
- name: CryptoPrices
  property_count: 5
  slug: tiingo-crypto-prices
- name: CryptoTopOfBook
  property_count: 5
  slug: tiingo-crypto-top-of-book
- name: DailyMeta
  property_count: 6
  slug: tiingo-daily-meta
- name: DailyPriceBar
  property_count: 13
  slug: tiingo-daily-price-bar
- name: Distribution
  property_count: 8
  slug: tiingo-distribution
- name: DistributionYield
  property_count: 2
  slug: tiingo-distribution-yield
- name: EquityRealtimePriceBar
  property_count: 6
  slug: tiingo-equity-realtime-price-bar
- name: EquityRealtimeTopOfBook
  property_count: 14
  slug: tiingo-equity-realtime-top-of-book
- name: ForexPriceBar
  property_count: 6
  slug: tiingo-forex-price-bar
- name: ForexTopOfBook
  property_count: 7
  slug: tiingo-forex-top-of-book
- name: FundFeeMetrics
  property_count: 22
  slug: tiingo-fund-fee-metrics
- name: FundFees
  property_count: 6
  slug: tiingo-fund-fees
- name: FundamentalsDaily
  property_count: 6
  slug: tiingo-fundamentals-daily
- name: FundamentalsDefinition
  property_count: 5
  slug: tiingo-fundamentals-definition
- name: FundamentalsMeta
  property_count: 16
  slug: tiingo-fundamentals-meta
- name: FundamentalsStatement
  property_count: 4
  slug: tiingo-fundamentals-statement
- name: IexPriceBar
  property_count: 6
  slug: tiingo-iex-price-bar
- name: IexTopOfBook
  property_count: 17
  slug: tiingo-iex-top-of-book
- name: NewsArticle
  property_count: 9
  slug: tiingo-news-article
- name: NewsBulkFile
  property_count: 7
  slug: tiingo-news-bulk-file
- name: SearchResult
  property_count: 6
  slug: tiingo-search-result
- name: SmallXEodBar
  property_count: 8
  slug: tiingo-small-xeod-bar
- name: SmallXMeta
  property_count: 12
  slug: tiingo-small-xmeta
- name: SmallXPriceBar
  property_count: 6
  slug: tiingo-small-xprice-bar
- name: SmallXTopOfBook
  property_count: 18
  slug: tiingo-small-xtop-of-book
- name: Split
  property_count: 7
  slug: tiingo-split
- name: YieldMetrics
  property_count: 34
  slug: tiingo-yield-metrics
- name: YieldPlatform
  property_count: 3
  slug: tiingo-yield-platform
- name: YieldPool
  property_count: 7
  slug: tiingo-yield-pool
- name: YieldTick
  property_count: 9
  slug: tiingo-yield-tick
jsonld:
- class_count: 36
  name: Tiingo Context
  property_count: 181
  slug: tiingo-context
layout: provider
modified: '2026-07-22'
name: Tiingo
nav: Providers
network: true
overview: 'Tiingo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including BOATS API, Corporate Actions API, Crypto API, and 10 more. Tagged areas include Fintech, Market Data, Stocks, Cryptocurrency, and Foreign Exchange.


  The Tiingo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Tiingo''s developer surface includes developer portal, documentation, pricing, engineering blog, changelog, authentication, API reference, and 37 more developer resources.'
plans:
- name: Tiingo Plans Pricing
  plan_count: 5
  slug: tiingo-plans-pricing
- name: Tiingo Price Estimates
  plan_count: 0
  slug: tiingo-price-estimates
random_paper: 10
rate_limits:
- limit_count: 4
  name: Tiingo Rate Limits
  slug: tiingo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Tiingo API Rules
  rule_count: 62
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 6
  slug: tiingo-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.68
      facet: regulatory
      mean: 20.6
      score: 25.1
      weight: 0.15
    base: 54.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.68
  coverage:
    artifact_dirs: 47
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 33.8
    developer_ergonomics: 70.2
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 13
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 25.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tiingo/tiingo-2026-06-20T195345.png
security:
- kind: authentication
  name: Tiingo Authentication
  slug: tiingo-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Tiingo Domain Security
  slug: tiingo-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: Snapshot crypto and forex markets
  slug: tiingo-crypto-fx-snapshot
- name: Pull end-of-day price history for backtesting
  slug: tiingo-eod-price-history
- name: Research company fundamentals
  slug: tiingo-fundamentals-research
- name: Scan ticker-tagged market news
  slug: tiingo-market-news-scan
slug: tiingo
tags:
- Fintech
- Market Data
- Stocks
- Cryptocurrency
- Foreign Exchange
- News
- Fundamentals
- WebSocket
- Real-Time
- Financial Data
website: https://www.tiingo.com/
---
