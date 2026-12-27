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
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Xignite Agentic Access
  operation_count: 354
  slug: xignite-agentic-access
  summary_line: 354 operations
api_count: 22
apis:
- baseURL: https://globalquotes.xignite.com
  baseurl_source: declared
  description: Delayed stock quotes for equities across global exchanges, served as REST operations (GetGlobalDelayedQuote, symbol changes, chart bars) in JSON, XML, or CSV from the globalquotes.xignite.com service.
  name: Xignite Global Quotes API
  slug: xignite-global-quotes-api
- baseURL: https://globalrealtime.xignite.com
  baseurl_source: declared
  description: Real-time stock quote data for global equities via REST request/response operations on the globalrealtime.xignite.com service.
  name: Xignite Global Real-Time API
  slug: xignite-global-real-time-api
- baseURL: https://globalhistorical.xignite.com
  baseurl_source: declared
  description: End-of-day and historical equity prices including historical quote ranges, chart bars, adjustment factors, and cash dividend history from the globalhistorical.xignite.com service.
  name: Xignite Global Historical API
  slug: xignite-global-historical-api
- baseURL: https://globalcurrencies.xignite.com
  baseurl_source: declared
  description: Real-time, historical, and average foreign exchange rates - one of Xignite's longest-running and most widely used APIs - served from the globalcurrencies.xignite.com service.
  name: Xignite Global Currencies API
  slug: xignite-global-currencies-api
- baseURL: https://globalmetals.xignite.com
  baseurl_source: declared
  description: Spot prices, bars, and historical rates for precious metals such as gold, silver, platinum, and palladium from the globalmetals.xignite.com service.
  name: Xignite Global Metals API
  slug: xignite-global-metals-api
- baseURL: https://crypto.xignite.com
  baseurl_source: declared
  description: Cryptocurrency market data including quotes, chart bars, and historical prices for digital assets from the crypto.xignite.com service.
  name: Xignite Crypto API
  slug: xignite-crypto-api
- baseURL: https://globalindices.xignite.com
  baseurl_source: declared
  description: Stock market index and benchmark values with chart bars and index metadata from the globalindices.xignite.com service.
  name: Xignite Global Indices API
  slug: xignite-global-indices-api
- baseURL: https://globaloptions.xignite.com
  baseurl_source: declared
  description: Option price data including quotes and chains for listed equity options from the globaloptions.xignite.com service.
  name: Xignite Global Options API
  slug: xignite-global-options-api
- baseURL: https://globalfutures.xignite.com
  baseurl_source: declared
  description: Futures contract prices and metadata across commodity, index, and financial futures from the globalfutures.xignite.com service.
  name: Xignite Global Futures API
  slug: xignite-global-futures-api
- baseURL: https://bonds.xignite.com
  baseurl_source: declared
  conformant_ops: 0
  description: Bond price data for fixed income securities from the bonds.xignite.com service.
  name: Xignite Bonds API
  slug: xignite-bonds-api
- baseURL: https://moneymarkets.xignite.com
  baseurl_source: declared
  description: Money market, treasury, swap, and interbank rate data from the moneymarkets.xignite.com service.
  name: Xignite Money Markets API
  slug: xignite-money-markets-api
- baseURL: https://globalmaster.xignite.com
  baseurl_source: declared
  description: Global security master and reference data - symbology, listings, identifiers, and instrument metadata - from the globalmaster.xignite.com service.
  name: Xignite Global Master API
  slug: xignite-global-master-api
- baseURL: https://globalcorporateactions.xignite.com
  baseurl_source: declared
  description: Corporate action events such as dividends, splits, mergers, and symbol changes from the globalcorporateactions.xignite.com service.
  name: Xignite Global Corporate Actions API
  slug: xignite-global-corporate-actions-api
- baseURL: https://globalnews.xignite.com
  baseurl_source: declared
  description: Company financial news headlines, market summaries, and press release data from the globalnews.xignite.com service.
  name: Xignite Global News API
  slug: xignite-global-news-api
- baseURL: https://earningscalendar.xignite.com
  baseurl_source: declared
  description: Company earnings announcement dates and earnings calendar data from the earningscalendar.xignite.com service.
  name: Xignite Earnings Calendar API
  slug: xignite-earnings-calendar-api
- baseURL: https://navs.xignite.com
  baseurl_source: declared
  description: Mutual fund net asset values (NAVs), adjustment factors, and fund pricing history from the navs.xignite.com service.
  name: Xignite NAVs API
  slug: xignite-navs-api
- baseURL: https://globalfundfundamentals.xignite.com
  baseurl_source: declared
  description: Fund fundamental data - holdings, performance, and profile details for mutual funds and ETFs - from the globalfundfundamentals.xignite.com service.
  name: Xignite Global Fund Fundamentals API
  slug: xignite-global-fund-fundamentals-api
- baseURL: https://factsetfundamentals.xignite.com
  baseurl_source: declared
  description: Company fundamentals and financial statement data sourced from FactSet, served from the factsetfundamentals.xignite.com service.
  name: Xignite FactSet Fundamentals API
  slug: xignite-factset-fundamentals-api
- baseURL: https://globalesg.xignite.com
  baseurl_source: declared
  description: Environmental, social, and governance (ESG) data for companies from the globalesg.xignite.com service.
  name: Xignite Global ESG API
  slug: xignite-global-esg-api
- baseURL: https://globalholidays.xignite.com
  baseurl_source: declared
  description: Exchange trading hours, market holidays, and calendar data for global exchanges from the globalholidays.xignite.com service.
  name: Xignite Global Holidays API
  slug: xignite-global-holidays-api
- baseURL: https://alerts.xignite.com
  baseurl_source: declared
  description: Market event alerting - create and manage alerts on market data conditions - from the alerts.xignite.com service.
  name: Xignite CloudAlerts API
  slug: xignite-cloud-alerts-api
- description: Streaming product for pushing real-time quotes directly to applications. The product page is live but transport details (protocol, endpoints) are only documented behind registration; no public spec wa
  name: Xignite CloudStreaming API
  slug: xignite-cloud-streaming-api
- baseURL: https://cloudfiles.xignite.com
  baseurl_source: declared
  conformant_ops: 0
  description: Bulk file delivery service behind Xignite's file products (historical equity prices, bonds, options, currencies, and corporate actions files), served from the cloudfiles.xignite.com service.
  name: Xignite CloudFiles API
  slug: xignite-cloud-files-api
artifact_total: 52
collections:
- collection_type: open
  name: XigniteBonds CloudAlerts API
  slug: open-xignite-cloudalerts-api
- collection_type: open
  name: CloudAlerts XigniteBonds API
  slug: open-xignite-xignitebonds-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteCloudFiles API
  slug: open-xignite-xignitecloudfiles-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteCrypto API
  slug: open-xignite-xignitecrypto-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteEarningsCalendar API
  slug: open-xignite-xigniteearningscalendar-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteFactSetFundamentals API
  slug: open-xignite-xignitefactsetfundamentals-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalCorporateActions API
  slug: open-xignite-xigniteglobalcorporateactions-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalCurrencies API
  slug: open-xignite-xigniteglobalcurrencies-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalESG API
  slug: open-xignite-xigniteglobalesg-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalFundFundamentals API
  slug: open-xignite-xigniteglobalfundfundamentals-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalFutures API
  slug: open-xignite-xigniteglobalfutures-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalHistorical API
  slug: open-xignite-xigniteglobalhistorical-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalHolidays API
  slug: open-xignite-xigniteglobalholidays-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalIndices API
  slug: open-xignite-xigniteglobalindices-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalMaster API
  slug: open-xignite-xigniteglobalmaster-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalMetals API
  slug: open-xignite-xigniteglobalmetals-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalNews API
  slug: open-xignite-xigniteglobalnews-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalOptions API
  slug: open-xignite-xigniteglobaloptions-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalQuotes API
  slug: open-xignite-xigniteglobalquotes-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteGlobalRealTime API
  slug: open-xignite-xigniteglobalrealtime-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteMoneyMarkets API
  slug: open-xignite-xignitemoneymarkets-api
- collection_type: open
  name: XigniteBonds CloudAlerts XigniteNAVs API
  slug: open-xignite-xignitenavs-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.quodd.com/insights
- group: company
  title: ''
  type: BlogRSS
  url: https://www.quodd.com/insights/rss.xml
- group: auth
  href: https://artifacts.apis.io/xignite/security/xignite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xignite-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/xignite/agentic-access/xignite-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xignite-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xignite/authentication/xignite-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xignite-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.quodd.com/
- group: start
  title: ''
  type: Portal
  url: https://www.xignite.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://developer.quodd.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Xignite
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quodd
- group: company
  title: ''
  type: Blog
  url: https://quodd.com/insights
- group: start
  title: ''
  type: SignUp
  url: https://www.xignite.com/xignite-trial
- group: commercial
  title: ''
  type: TermsOfService
  url: https://quodd.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://quodd.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://quodd.com/support
- group: docs
  title: ''
  type: APIReference
  url: https://www.xignite.com/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://www.xignite.com/Support/GettingStarted.aspx
- group: build
  href: https://artifacts.apis.io/xignite/packages/xignite-packages.yml
  title: ''
  type: Packages
  url: packages/xignite-packages.yml
- group: build
  href: https://artifacts.apis.io/xignite/packages/xignite-packages.yml
  title: ''
  type: SDKs
  url: packages/xignite-packages.yml
- group: agent
  href: https://artifacts.apis.io/xignite/mcp/xignite-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/xignite-mcp.yml
- group: agent
  href: https://artifacts.apis.io/xignite/llms/xignite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xignite-llms.txt
- group: design
  href: https://artifacts.apis.io/xignite/conformance/xignite-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xignite-conformance.yml
- group: design
  href: https://artifacts.apis.io/xignite/errors/xignite-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xignite-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xignite/lifecycle/xignite-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/xignite-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/xignite/conventions/xignite-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xignite-conventions.yml
- group: design
  href: https://artifacts.apis.io/xignite/components/xignite-components.yml
  title: ''
  type: Components
  url: components/xignite-components.yml
- group: design
  href: https://artifacts.apis.io/xignite/data-model/xignite-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xignite-data-model.yml
- group: agent
  href: https://artifacts.apis.io/xignite/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/xignite/terms/xignite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xignite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xignite/privacy/xignite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xignite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xignite/eligibility/xignite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xignite-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/xignite/data-license/xignite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/xignite-data-license.yml
created: '2026-07-21'
description: Xignite pioneered cloud-based financial market data APIs, offering a catalog of 40+ REST web services covering equities, forex, crypto, indices, options, futures, fixed income, mutual funds, corporate actions, news, ESG, and reference data. Each API lives on its own subdomain (for example globalquotes.xignite.com) and returns JSON, XML, or CSV, with bulk datasets delivered as files via CloudFiles and streaming quotes via its CloudStreaming product. Founded in 2000, Xignite was acquired by QUODD (a NewSpring Holdings company) in February 2023; the xignite.com developer catalog remains live while corporate pages redirect to quodd.com, and QUODD runs a newer developer platform at developer.quodd.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xignite.png
layout: provider
modified: '2026-10-06'
name: Xignite
nav: Providers
network: true
overview: 'Xignite publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Global Quotes API, Global Real-Time API, Global Historical API, and 20 more. Tagged areas include Finance, Market Data, Stocks, Real-Time, and Foreign Exchange.


  The Xignite catalog on APIs.io includes 1 Spectral governance ruleset.


  Xignite''s developer surface includes engineering blog, authentication, developer portal, documentation, signup flow, support, API reference, and 25 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Xignite API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: xignite-rules
score:
  band: developing
  composite: 42.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 42.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.41
  coverage:
    artifact_dirs: 32
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 45.2
    developer_ergonomics: 64.5
    discoverability: 69.6
    operational_transparency: 4.8
  previous_composite: 42.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/xignite/xignite-2026-07-22T202705.png
security:
- kind: authentication
  name: Xignite Authentication
  slug: xignite-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Xignite Domain Security
  slug: xignite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Get a real-time FX rate and convert an amount
  slug: xignite-convert-currency
  url: https://artifacts.apis.io/xignite/skills/xignite-convert-currency.md
- name: Get a delayed global stock quote
  slug: xignite-get-delayed-quote
  url: https://artifacts.apis.io/xignite/skills/xignite-get-delayed-quote.md
- name: Pull historical prices and dividend history
  slug: xignite-historical-prices-and-dividends
  url: https://artifacts.apis.io/xignite/skills/xignite-historical-prices-and-dividends.md
slug: xignite
tags:
- Finance
- Market Data
- Stocks
- Real-Time
- Foreign Exchange
- Cryptocurrency
- Options
- Futures
- Fixed Income
- Reference Data
- Corporate Actions
- Mutual Funds
- ESG
- News
website: https://www.quodd.com/
---
