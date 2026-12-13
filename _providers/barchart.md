---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: derived
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.4
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Barchart Agentic Access
  operation_count: 95
  slug: barchart-agentic-access
  summary_line: 95 operations
api_count: 4
apis:
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Charts and Analytics API from Barchart — 5 operation(s) for charts and analytics.
  name: Barchart Charts and Analytics API
  slug: barchart-charts-and-analytics-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Leaderboards and Lists API from Barchart — 3 operation(s) for leaderboards and lists.
  name: Barchart Leaderboards and Lists API
  slug: barchart-leaderboards-and-lists-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Metadata API from Barchart — 8 operation(s) for metadata.
  name: Barchart Metadata API
  slug: barchart-metadata-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The News and Filings API from Barchart — 4 operation(s) for news and filings.
  name: Barchart News and Filings API
  slug: barchart-news-and-filings-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Other Data API from Barchart — 12 operation(s) for other data.
  name: Barchart Other Data API
  slug: barchart-other-data-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Price Data API from Barchart — 18 operation(s) for price data.
  name: Barchart Price Data API
  slug: barchart-price-data-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Profiles and Financial Data API from Barchart — 9 operation(s) for profiles and financial data.
  name: Barchart Profiles and Financial Data API
  slug: barchart-profiles-and-financial-data-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Splits, Dividends, and Earnings API from Barchart — 8 operation(s) for splits, dividends, and earnings.
  name: Barchart Splits, Dividends, and Earnings API
  slug: barchart-splits-dividends-and-earnings-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The ETFs API from Barchart — 2 operation(s) for etfs.
  name: Barchart ET Fs API
  slug: barchart-etfs-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: The Cryptocurrency Data API from Barchart — 2 operation(s) for cryptocurrency data.
  name: Barchart Cryptocurrency Data API
  slug: barchart-cryptocurrency-data-api
- description: The Connect API is Barchart's GraphQL API for commodity origination and grain merchandising workflows (cmdty). Grain elevators and their software partners use it to manage offers (create, accept, ackn
  name: Barchart Connect API
  slug: barchart-connect-api
- baseURL: https://gos.agricharts.com/api/v3
  baseurl_source: declared
  description: cmdtyMatch is Barchart's physical grain trading API, which lets producers and grain buyers exchange commodities online. Partners integrate it into producer-facing software to list elevators and delive
  name: Barchart cmdtyMatch API
  slug: barchart-cmdtymatch-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Grain bids, commodity statistics, fuel, and crop data.
  name: Barchart Commodities & Agriculture API
  slug: barchart-commodities-agriculture-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Splits, dividends, earnings, and calendars.
  name: Barchart Corporate Actions & Earnings API
  slug: barchart-corporate-actions-earnings-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Spot crypto quotes and history.
  name: Barchart Cryptocurrency API
  slug: barchart-cryptocurrency-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Company profiles and financial statements.
  name: Barchart Fundamentals API
  slug: barchart-fundamentals-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Futures and options market data and analytics.
  name: Barchart Futures & Options API
  slug: barchart-futures-options-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Historical tick, minute, and end-of-day time series.
  name: Barchart History API
  slug: barchart-history-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Financial news and SEC filings.
  name: Barchart News & Filings API
  slug: barchart-news-filings-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Real-time, delayed, and end-of-day price quotes.
  name: Barchart Quotes API
  slug: barchart-quotes-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Instrument metadata and bulk equities by exchange.
  name: Barchart Reference & Equities API
  slug: barchart-reference-equities-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Technical studies, signals, and chart images.
  name: Barchart Technicals & Charts API
  slug: barchart-technicals-charts-api
- baseURL: https://ondemand.websol.barchart.com
  baseurl_source: declared
  description: Current conditions and forecasts.
  name: Barchart Weather API
  slug: barchart-weather-api
artifact_total: 64
collections:
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture API
  slug: postman-barchart-commodities-agriculture-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Corporate Actions & Earnings API
  slug: postman-barchart-corporate-actions-earnings-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Cryptocurrency API
  slug: postman-barchart-cryptocurrency-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Fundamentals API
  slug: postman-barchart-fundamentals-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Futures & Options API
  slug: postman-barchart-futures-options-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture History API
  slug: postman-barchart-history-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture News & Filings API
  slug: postman-barchart-news-filings-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Quotes API
  slug: postman-barchart-quotes-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Reference & Equities API
  slug: postman-barchart-reference-equities-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Technicals & Charts API
  slug: postman-barchart-technicals-charts-api
- collection_type: postman
  name: Barchart OnDemand Commodities & Agriculture Weather API
  slug: postman-barchart-weather-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture API
  slug: open-barchart-commodities-agriculture-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Corporate Actions & Earnings API
  slug: open-barchart-corporate-actions-earnings-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Cryptocurrency API
  slug: open-barchart-cryptocurrency-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Fundamentals API
  slug: open-barchart-fundamentals-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Futures & Options API
  slug: open-barchart-futures-options-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture History API
  slug: open-barchart-history-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture News & Filings API
  slug: open-barchart-news-filings-api
- collection_type: open
  name: OnDemand APIs
  slug: open-barchart-ondemand-official
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Quotes API
  slug: open-barchart-quotes-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Reference & Equities API
  slug: open-barchart-reference-equities-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Technicals & Charts API
  slug: open-barchart-technicals-charts-api
- collection_type: open
  name: Barchart OnDemand Commodities & Agriculture Weather API
  slug: open-barchart-weather-api
- collection_type: open
  name: Barchart OnDemand API
  slug: open-barchart
common:
- group: other
  href: https://artifacts.apis.io/barchart/capabilities/barchart-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/barchart-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/barchart/overview
- group: agent
  href: https://artifacts.apis.io/barchart/agentic-access/barchart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/barchart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/barchart/authentication/barchart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/barchart-authentication.yml
- group: auth
  href: https://artifacts.apis.io/barchart/security/barchart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barchart-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/barchart-com
- group: company
  title: ''
  type: Website
  url: https://www.barchart.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.barchart.com/ondemand/api
- group: start
  title: ''
  type: SignUp
  url: https://www.barchart.com/solutions/services/ondemand
- group: commercial
  href: https://artifacts.apis.io/barchart/plans/barchart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/barchart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/barchart/rate-limits/barchart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/barchart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/barchart/finops/barchart-finops.yml
  title: ''
  type: FinOps
  url: finops/barchart-finops.yml
- group: docs
  href: https://artifacts.apis.io/barchart/openapi/barchart-openapi.yaml
  title: ''
  type: OpenAPI
  url: openapi/barchart-openapi.yaml
- group: build
  href: https://artifacts.apis.io/barchart/packages/barchart-packages.yml
  title: ''
  type: Packages
  url: packages/barchart-packages.yml
- group: build
  href: https://artifacts.apis.io/barchart/packages/barchart-packages.yml
  title: ''
  type: SDKs
  url: packages/barchart-packages.yml
- group: agent
  href: https://artifacts.apis.io/barchart/mcp/barchart-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/barchart-mcp.yml
- group: agent
  href: https://artifacts.apis.io/barchart/llms/barchart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/barchart-llms.txt
- group: other
  href: https://artifacts.apis.io/barchart/overlays/barchart-ondemand-official-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barchart-ondemand-official-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barchart/grpc/barchart-openfeed.proto
  title: ''
  type: Protobuf
  url: grpc/barchart-openfeed.proto
- group: design
  href: https://artifacts.apis.io/barchart/conformance/barchart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/barchart-conformance.yml
- group: design
  href: https://artifacts.apis.io/barchart/errors/barchart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/barchart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/barchart/lifecycle/barchart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/barchart-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.barchart.com
- group: design
  href: https://artifacts.apis.io/barchart/conventions/barchart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/barchart-conventions.yml
- group: design
  href: https://artifacts.apis.io/barchart/conventions/barchart-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/barchart-conventions.yml
- group: design
  href: https://artifacts.apis.io/barchart/components/barchart-components.yml
  title: ''
  type: Components
  url: components/barchart-components.yml
- group: design
  href: https://artifacts.apis.io/barchart/data-model/barchart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/barchart-data-model.yml
- group: agent
  href: https://artifacts.apis.io/barchart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/barchart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.barchart.com/ondemand
- group: start
  title: ''
  type: GettingStarted
  url: https://www.barchart.com/ondemand/free-market-data-api
- group: operate
  title: ''
  type: Support
  url: https://help.barchart.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.barchart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.barchart.com/terms#privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.barchart.com/solutions/services/ondemand
- group: company
  title: ''
  type: Blog
  url: https://www.barchart.com/news
- group: commercial
  href: https://artifacts.apis.io/barchart/terms/barchart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barchart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barchart/privacy/barchart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barchart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barchart/eligibility/barchart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barchart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/barchart/ai-preferences/barchart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/barchart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/barchart/data-license/barchart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/barchart-data-license.yml
created: '2026-07-11'
description: Barchart is a leading provider of market data and commodity data, delivering real-time, delayed, and historical financial and reference data across equities, futures, options, forex, cryptocurrencies, ETFs, mutual funds, indexes, and physical commodities. The Barchart OnDemand API is a commercially licensed REST/JSON (also XML and CSV) service hosted at ondemand.websol.barchart.com, authenticated with an apikey and packaged into subscription and enterprise plans. It exposes a broad documented endpoint catalog - getQuote, getHistory, getEquitiesByExchange, getFuturesOptions, getProfile, getCrypto, getGrainBids, getNews, and dozens more - covering quotes, historical time series, fundamentals, corporate actions, options analytics, agricultural and energy commodity data, technicals, and news.
finops:
- has_sources: true
  method: generated
  name: Barchart Finops
  primary_unit: ''
  service_category: Market Data and Financial Data
  slug: barchart-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barchart.png
json_schemas:
- name: Create user object
  property_count: 23
  slug: barchart-create-user-object
- name: Request 'user' object
  property_count: 17
  slug: barchart-request-user-object
- name: Response '200 Success'
  property_count: 2
  slug: barchart-response-200
- name: Response 'elevator-locations' object
  property_count: 2
  slug: barchart-response-elevator-locations-object
- name: Response 'elevators' object
  property_count: 2
  slug: barchart-response-elevators-object
- name: Response 'user' object
  property_count: 34
  slug: barchart-response-user-object
jsonld:
- class_count: 3
  name: Barchart Context
  property_count: 17
  slug: barchart-context
layout: provider
modified: '2026-09-16'
name: Barchart
nav: Providers
network: true
overview: 'Barchart publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Charts and Analytics API, Leaderboards and Lists API, Metadata API, and 20 more. Tagged areas include Market Data, Financial Data, Commodities, Futures, and Options.


  The Barchart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Barchart''s developer surface includes authentication, documentation, signup flow, getting-started guide, support, pricing, engineering blog, and 34 more developer resources.'
plans:
- name: Barchart Plans Pricing
  plan_count: 3
  slug: barchart-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 4
  name: Barchart Rate Limits
  slug: barchart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Barchart API Rules
  rule_count: 64
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 9
  slug: barchart-rules
score:
  band: developing
  composite: 42.4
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
    base: 43.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.39
  coverage:
    artifact_dirs: 46
    catalog_earned: 67.5
    catalog_earned_first_party: 0.0
    catalog_gap: 47.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -14.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 68.8
    developer_ergonomics: 40.0
    discoverability: 78.6
    operational_transparency: 33.3
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.5
      total: 22
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.7
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: falling
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/barchart/barchart-2026-08-17T122638.png
security:
- kind: authentication
  name: Barchart Authentication
  slug: barchart-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Barchart Domain Security
  slug: barchart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Run a commodity grain desk lookup
  slug: barchart-commodity-grain-desk
- name: Build a company fundamentals snapshot
  slug: barchart-company-fundamentals-snapshot
- name: Look up a quote and its price history
  slug: barchart-quote-and-history
slug: barchart
tags:
- Market Data
- Financial Data
- Commodities
- Futures
- Options
- Reference Data
- Stocks
- Historical Data
- Cryptocurrency
- Agriculture
website: https://www.barchart.com
---
