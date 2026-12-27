---
access_model:
  confidence: medium
  label: Self-serve subscription with free playground
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://developer.exchange-data.com/p/api-faq
  - https://developer.exchange-data.com/p/developers-and-startups
  trial: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 24
apis:
- description: Worldwide end-of-day equity pricing (open, high, low, close, bid, ask, last trade, volume) queried by MIC, LocalCode, or ISIN via the GetLatestEODPrices endpoint, returned as JSON or pipe-separated va
  name: EDI End of Day Pricing Data API
  slug: end-of-day-pricing-api
- description: Adjustment factors used to back-adjust end-of-day per-share price series for corporate actions so historical prices can be graphed consistently, via the GetLatestAdjustmentFactors endpoint.
  name: EDI Adjustment Factors Data API
  slug: adjustment-factors-api
- description: Equity analytics measures for worldwide listed securities via the GetLatestEquityAnalytics endpoint on EDI's shared REST base.
  name: EDI Worldwide Equity Analytics API
  slug: worldwide-equity-analytics-api
- description: Daily over-the-counter bond pricing, including independent zero-coupon and swap-implied yield curves for valuations, via the GetBondLatestPricing endpoint.
  name: EDI OTC Data API
  slug: otc-data-api
- description: Listed derivatives security master reference data via the GetOptionSecurityMaster endpoint, covering exchange-traded options contract specifications.
  name: EDI Derivatives Reference Data API
  slug: derivatives-reference-data-api
- description: End-of-day pricing for listed derivatives via the GetDerivativesPricing endpoint.
  name: EDI Derivatives End of Day Pricing API
  slug: derivatives-eod-pricing-api
- description: Worldwide equity corporate actions with 200+ output fields (security identifiers, issuer, event details, dates, payment information) queried by OperationalMic, LocalCode, ISIN, or event code via GetLa
  name: EDI Worldwide Corporate Actions API
  slug: worldwide-corporate-actions-api
- description: Exchange traded notes data via the GetLatestExchangeTradedNotes endpoint.
  name: EDI Exchange Traded Notes API
  slug: exchange-traded-notes-api
- description: Fixed income security master and corporate actions coverage for bonds via the GetBondSecurityMaster endpoint.
  name: EDI Worldwide Fixed Income Corporate Actions API
  slug: worldwide-fixed-income-corporate-actions-api
- description: Consolidated securities reference file (SRF) data for worldwide listed instruments via the GetConsolidatedSRF endpoint.
  name: EDI Securities Reference Data API
  slug: securities-reference-data-api
- description: Holiday observances and market timings for worldwide exchanges via the GetGlobalMarketHolidays endpoint; the service is divided into five products covering holidays and trading hours.
  name: EDI Global Market Holidays and Timings API
  slug: global-market-holidays-api
- description: Shares outstanding figures for worldwide listed equities via the GetLatestSharesOutstanding endpoint.
  name: EDI Worldwide Shares Outstanding API
  slug: worldwide-shares-outstanding-api
- description: Detailed exchange adjustment notices for listed derivatives in a standardized machine-readable format, queried by underlying MIC, ISIN, or symbol via GetLatestDerivActions.
  name: EDI DerivActions API
  slug: derivactions-api
- description: Global economic indicator releases via the GetLatestEconomicIndicator endpoint.
  name: EDI Global Economic Indicators API
  slug: global-economic-indicators-api
- description: Forward-looking economic calendar events via the GetLatestEconomicCalendar endpoint.
  name: EDI Economic Calendar API
  slug: economic-calendar-api
- description: Central bank meeting and announcement calendar via the GetLatestCentralBankCalendar endpoint.
  name: EDI Central Bank Calendar API
  slug: central-bank-calendar-api
- description: United States economic data series via the GetUsEconomicData endpoint (documented on the developer portal with an http:// scheme against the same api3 host).
  name: EDI US Economic Data API
  slug: us-economic-data-api
- description: Worldwide initial public offering data via the GetLatestInitialPublicOfferings endpoint.
  name: EDI Initial Public Offerings API
  slug: initial-public-offerings-api
- description: Corporate bond evaluations via the GetLatestCorporateEvaluations endpoint, documented in the catalogue as the Corporate Bonds Data Dictionary product.
  name: EDI Corporate Bonds Data API
  slug: corporate-bonds-evaluated-pricing-api
- description: Options analytics including Greeks via the GetLatestOptionsGreeks endpoint.
  name: EDI Option Analytics Service API
  slug: option-analytics-api
- description: Fund corporate actions coverage; the documented endpoint GetLatestSouthAfricanFundDistributions returns South African fund distribution events.
  name: EDI Worldwide Funds Corporate Actions API
  slug: worldwide-funds-corporate-actions-api
- description: Investment fund net asset values via the GetLatestNetAssetValue endpoint.
  name: EDI Net Asset Value API
  slug: net-asset-value-api
- description: Index constituent reference data via the GetReferenceNameForIndexConstituents endpoint.
  name: EDI Index Constitution API
  slug: index-constitution-api
- description: Foreign exchange rates via the GetLatestFXRates endpoint.
  name: EDI Foreign Exchange Rates API
  slug: foreign-exchange-rates-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/exchange-data-international/hosts/exchange-data-international-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exchange-data-international-hosts.yml
- group: other
  href: https://artifacts.apis.io/exchange-data-international/vendors/exchange-data-international-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exchange-data-international-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.exchange-data.com/client-setup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.exchange-data.com/pricing-data/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.exchange-data.com/feed/
- group: auth
  href: https://artifacts.apis.io/exchange-data-international/security/exchange-data-international-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exchange-data-international-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/exchange-data-international/well-known/exchange-data-international-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exchange-data-international-well-known.yml
- group: auth
  href: https://artifacts.apis.io/exchange-data-international/authentication/exchange-data-international-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exchange-data-international-authentication.yml
- group: design
  href: https://artifacts.apis.io/exchange-data-international/errors/exchange-data-international-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exchange-data-international-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exchange-data-international/conventions/exchange-data-international-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exchange-data-international-conventions.yml
- group: start
  href: https://artifacts.apis.io/exchange-data-international/sandbox/exchange-data-international-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/exchange-data-international-sandbox.yml
- group: design
  href: https://artifacts.apis.io/exchange-data-international/conformance/exchange-data-international-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exchange-data-international-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exchange-data-international/llms/exchange-data-international-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exchange-data-international-llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://developer.exchange-data.com/api-documentation/
- group: company
  title: ''
  type: Website
  url: https://www.exchange-data.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.exchange-data.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.exchange-data.com/api-documentation/
- group: start
  title: ''
  type: SignUp
  url: https://developer.exchange-data.com/register
- group: company
  title: ''
  type: Blog
  url: https://www.exchange-data.com/insights-edi/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exchange-data-international/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exchange-data.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exchange-data.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://developer.exchange-data.com/contact
- group: commercial
  href: https://artifacts.apis.io/exchange-data-international/terms/exchange-data-international-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exchange-data-international-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exchange-data-international/privacy/exchange-data-international-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exchange-data-international-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exchange-data-international/eligibility/exchange-data-international-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exchange-data-international-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/exchange-data-international/data-license/exchange-data-international-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exchange-data-international-data-license.yml
coverage:
  checked: '2026-12-22'
  detail: Provider documentation lists API products but no public OpenAPI or other machine‑readable specifications are available.
  evidence:
  - status: 200
    url: https://developer.exchange-data.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-21'
description: 'Exchange Data International (EDI) is an independent, privately held financial data vendor founded in 1994 by Jonathan Bloch and headquartered in London, with operations in the USA, India, and Morocco serving 450+ institutional clients. EDI sells securities reference data, worldwide equity and fixed income corporate actions, end-of-day pricing, adjustment factors, shares outstanding, derivatives reference and pricing, economic indicators and calendars, fund NAVs, and FX rates. Data is delivered as SFTP flat-file feeds and through a self-serve REST API: the EDI Developer portal (developer.exchange-data.com) documents 24 API products on a shared base at api3.exchange-data.com, with account registration, an API Playground, per-product subscriptions, and JSON or pipe-separated responses. No public OpenAPI or AsyncAPI specification is published.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exchange-data-international.png
layout: provider
modified: '2026-10-06'
name: Exchange Data International
nav: Providers
network: true
overview: 'Exchange Data International is listed with 24 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Corporate Actions, Reference Data, and End of Day Pricing.


  Exchange Data International''s developer surface includes pricing, authentication, sandbox, API reference, developer portal, documentation, signup flow, and 20 more developer resources.'
random_paper: 15
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    base: 30.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.6
  facets:
    access_clarity: 48.9
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 78.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 27.2
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exchange-data-international/exchange-data-international-2026-07-22T202401.png
security:
- kind: authentication
  name: Exchange Data International Authentication
  slug: exchange-data-international-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Exchange Data International Domain Security
  slug: exchange-data-international-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exchange-data-international
tags:
- Finance
- Market Data
- Corporate Actions
- Reference Data
- End of Day Pricing
- Fixed Income
- Derivatives
- Economic Data
- Stocks
website: https://www.exchange-data.com/
---
