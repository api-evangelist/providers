---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: End-of-day equity analytics for Canadian and US markets - basic, daily, and advanced daily stats plus liquidity analytics and liquidity summaries - via POST endpoints such as /v1/ca/dailystats, /v1/us
  name: TMX Essential Analytics for Equities API
  slug: tmx-equity-analytics-api
- description: One-minute and one-second trade and quote bars for Canadian and US equities via /v1/ca/tradebar1min, /v1/ca/tradebar1sec, /v1/ca/quotesbar1min, /v1/ca/quotesbar1sec and US equivalents.
  name: TMX Equity Intraday Trades and Quotes API
  slug: tmx-equity-intraday-api
- description: Historical trade-and-quote tick data with national best bid and offer for Canadian and US listings via /v1/ca/taqnbbo and /v1/us/taqnbbo.
  name: TMX Trades and Quotes Tick Data (TAQ NBBO) API
  slug: tmx-taq-nbbo-api
- description: Broker-level trading activity for Canadian markets - broker daily stats, broker liquidity, and broker summaries - via /v1/ca/brokerdailystats, /v1/ca/brokerliquidity, and /v1/ca/brokersummary, with GE
  name: TMX Broker Analytics API
  slug: tmx-broker-analytics-api
- description: Issuer profiles, global symbol directories and deltas, and global corporate actions via /v1/ca/issuers, /v1/globalsymbols, and /v1/globalsymbolsdelta, with V2 additions covering TSX reference data (CR
  name: TMX Corporate Actions and Reference Data API
  slug: tmx-reference-data-api
- description: Montreal Exchange derivatives analytics - MX daily stats for options and futures via /v1/ca/mxdailystats, with instrument, order book, and trade datasets documented alongside.
  name: TMX Options and Futures Analytics API
  slug: tmx-options-futures-analytics-api
- description: Short interest analytics for Canadian listings including days to cover (/v1/daystocover) and percent of float (/v1/percentfloat).
  name: TMX Short Interest Analytics API
  slug: tmx-short-interest-api
- description: North American share buyback activity via /v1/northamericanbuybacks.
  name: TMX Buybacks API
  slug: tmx-buybacks-api
- description: Price adjustment curves for historical price series via /v1/pac, /v1/pacexplain, /v1/original, and /v1/smoothened.
  name: TMX Price Adjustment Curve API
  slug: tmx-price-adjustment-curve-api
- description: Market-on-close imbalance analytics for the Toronto Stock Exchange closing auction via /v1/ca/moci.
  name: TMX MOC Imbalance Analytics API
  slug: tmx-moc-imbalance-api
- description: 'Second-generation GET-based REST surface on insightapi.tmxanalytics.com/v2 covering broker analytics, issuers, global symbols, TSX reference data (CRV bulletins, entitlements, FITC, SMF), and S&P/TSX '
  name: TMX Data Science API V2 (Insight API)
  slug: tmx-insight-api-v2
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/tmx-group/hosts/tmx-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tmx-group-hosts.yml
- group: build
  href: https://artifacts.apis.io/tmx-group/integrations/tmx-group-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/tmx-group-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tmx-group/vendors/tmx-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tmx-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.tmx.com/en/newsroom/press-releases
- group: auth
  href: https://artifacts.apis.io/tmx-group/security/tmx-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tmx-group-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/tmx-group/plans/tmx-group-plans.yml
  title: ''
  type: Plans
  url: plans/tmx-group-plans.yml
- group: operate
  href: https://artifacts.apis.io/tmx-group/rate-limits/tmx-group-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tmx-group-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/tmx-group/well-known/tmx-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tmx-group-well-known.yml
- group: design
  href: https://artifacts.apis.io/tmx-group/errors/tmx-group-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tmx-group-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tmx-group/lifecycle/tmx-group-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tmx-group-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.tmxanalytics.com/#api-versioning
- group: auth
  href: https://artifacts.apis.io/tmx-group/authentication/tmx-group-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tmx-group-authentication.yml
- group: design
  href: https://artifacts.apis.io/tmx-group/conventions/tmx-group-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tmx-group-conventions.yml
- group: design
  href: https://artifacts.apis.io/tmx-group/conformance/tmx-group-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tmx-group-conformance.yml
- group: design
  href: https://artifacts.apis.io/tmx-group/components/tmx-group-components.yml
  title: ''
  type: Components
  url: components/tmx-group-components.yml
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tmxanalytics.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tmxanalytics.com/#steps-to-access-apis
- group: company
  title: ''
  type: Website
  url: https://www.tmx.com
- group: start
  title: ''
  type: Portal
  url: https://hub.tmxanalytics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tmxanalytics.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TMXGroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tmx-group
- group: company
  title: ''
  type: Blog
  url: https://www.tmx.com/newsroom
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tmxinfoservices.com/market-data/pricing-and-contract-documents
- group: start
  title: ''
  type: SignUp
  url: https://hub.tmxanalytics.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tmx.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tmx.com/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://docs.tmxanalytics.com/#tmx-api-support
- group: commercial
  href: https://artifacts.apis.io/tmx-group/terms/tmx-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tmx-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tmx-group/privacy/tmx-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tmx-group-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/tmx-group/deprecation/tmx-group-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/tmx-group-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/tmx-group/eligibility/tmx-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tmx-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tmx-group/data-license/tmx-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tmx-group-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: OpenAPI spec endpoint requires authentication (HTTP 403)
  evidence:
  - status: 403
    url: https://analyticsapi.tmxanalytics.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-07-21'
description: TMX Group operates Canadian capital-markets infrastructure - Toronto Stock Exchange, TSX Venture Exchange, TSX Alpha, and the Montreal Exchange - and sells market data through its TMX Datalinx arm. Alongside sales-gated real-time broadcast feeds (TL1/TL2, QuantumFeed, MX Order Book Feed) it offers a self-serve TMX Analytics platform (hub.tmxanalytics.com) whose REST Data Science APIs deliver Canadian and US equity daily stats, intraday trade/quote bars, TAQ NBBO tick data, broker analytics, short interest, buybacks, corporate actions and reference data, and Montreal Exchange options and futures analytics, plus cloud/S3 flat-file and notebook delivery.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tmx-group.png
layout: provider
modified: '2026-07-22'
name: TMX Group
nav: Providers
network: true
overview: 'TMX Group is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Market Data, Stocks, Exchange, and Derivatives.


  TMX Group''s developer surface includes authentication, API reference, getting-started guide, developer portal, documentation, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: TMX Group Plans
  plan_count: 10
  slug: tmx-group-plans
random_paper: 27
rate_limits:
- limit_count: 11
  name: TMX Group Rate Limits
  slug: tmx-group-rate-limits
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 20.6
      score: 32.1
      weight: 0.15
    base: 35.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.31
  coverage:
    artifact_dirs: 25
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 47.7
    discoverability: 73.2
    operational_transparency: 41.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 37.3
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tmx-group/tmx-group-2026-07-22T202645.png
security:
- kind: authentication
  name: TMX Group Authentication
  slug: tmx-group-authentication
  summary_line: apiKey/http-bearer · 2 schemes
- kind: domain-security
  name: TMX Group Domain Security
  slug: tmx-group-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tmx-group
tags:
- Finance
- Market Data
- Stocks
- Exchange
- Derivatives
- Analytics
- Reference Data
- Canada
website: https://www.tmx.com
---
