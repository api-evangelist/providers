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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tapetide Agentic Access
  operation_count: 153
  slug: tapetide-com-agentic-access
  summary_line: 153 operations
api_count: 1
apis:
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Your plan and quota position. Free: never charged.'
  name: Tapetide Account API
  slug: tapetide-com-account-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Futures and options by underlying: contracts, expiries, daily and 1-minute bars, implied volatility and Greeks by strike, volatility summaries, position limits and the ban list.'
  name: Tapetide Derivatives API
  slug: tapetide-com-derivatives-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: A company's exchange filings and digests of its earnings calls.
  name: Tapetide Filings API
  slug: tapetide-com-filings-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Point-in-time financial statement metrics by fiscal period, each with the date it became public, and the catalogue of metrics.
  name: Tapetide Fundamentals API
  slug: tapetide-com-fundamentals-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Indian mutual funds: fund houses, scheme search, NAV history, returns, expense ratios, assets, risk figures, month-end portfolios and their changes, the funds holding a security, categories and the fu'
  name: Tapetide Funds API
  slug: tapetide-com-funds-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Index catalogue, daily and intraday levels, returns ranking, constituents on a date, and the indices a stock belongs to.
  name: Tapetide Indices API
  slug: tapetide-com-indices-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Main-board and SME IPOs: timetable, pricing, subscription build-up, grey market premium and listing-day performance.'
  name: Tapetide Ipos API
  slug: tapetide-com-ipos-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Live market data during the session: market status, live quotes, top movers, and index constituents with live returns.'
  name: Tapetide Live API
  slug: tapetide-com-live-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Macroeconomic series (policy rates, inflation, GDP, reserves, credit, INR reference rates, international commodity closes) with their observations, daily commodity prices, and global equity index leve
  name: Tapetide Macro API
  slug: tapetide-com-macro-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Market-wide data: FII/DII and FPI flows, participant open interest, bulk and block deals, delivery, margin trading and securities lending, the F&O ban list, India VIX, index valuations, end-of-day sig'
  name: Tapetide Market API
  slug: tapetide-com-market-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Company and market news, each item with a sentiment label, a topic and the related stock symbols.
  name: Tapetide News API
  slug: tapetide-com-news-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Index option chains, implied-volatility history, and per-expiry options analytics for indices and stocks.
  name: Tapetide Options API
  slug: tapetide-com-options-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Who owns and trades a company: mutual fund holdings, insider trades, bulk and block deals, substantial acquisitions and promoter pledges. Also credit ratings and corporate actions, per stock and as a '
  name: Tapetide Ownership API
  slug: tapetide-com-ownership-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Daily and intraday price bars, daily market capitalisation, and the split, bonus and rights adjustment factors behind adjusted prices.
  name: Tapetide Prices API
  slug: tapetide-com-prices-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'Reference lists: the stock master, symbol and ISIN history, identifier resolution as of a date, market holidays and surveillance lists.'
  name: Tapetide Reference API
  slug: tapetide-com-reference-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'The Tapetide Score: the latest ranking across stocks, one stock''s score with its pillars, and its daily history.'
  name: Tapetide Scores API
  slug: tapetide-com-scores-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Stock screens on fundamental ratios or technical indicators, each with its field catalogue. The mutual fund screen is under funds.
  name: Tapetide Screens API
  slug: tapetide-com-screens-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: Named shareholders of a company with their quarterly changes and history, and investor search with each investor's holdings across companies. Enterprise and custom plans.
  name: Tapetide Shareholders API
  slug: tapetide-com-shareholders-api
- baseURL: https://api.tapetide.com
  baseurl_source: declared
  description: 'One company at a time: search, profile, quotes, price history, financial statements, shareholding, forecasts, deals, events and company documents. Most routes take the NSE symbol in the path.'
  name: Tapetide Stocks API
  slug: tapetide-com-stocks-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/tapetide-com/agentic-access/tapetide-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tapetide-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tapetide-com/plans/tapetide-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tapetide-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tapetide-com/rules/tapetide-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tapetide-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tapetide-com/json-ld/tapetide-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tapetide-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tapetide-com/vocabulary/tapetide-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tapetide-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tapetide-com/data-model/tapetide-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tapetide-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tapetide-com/errors/tapetide-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tapetide-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tapetide-com/conformance/tapetide-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tapetide-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tapetide-com/llms/tapetide-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tapetide-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tapetide-com/well-known/tapetide-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tapetide-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tapetide-com/hosts/tapetide-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tapetide-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tapetide-com/vendors/tapetide-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tapetide-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://tapetide.com/mcp/claude-ai
- group: docs
  title: ''
  type: APIReference
  url: https://tapetide.com/mcp/llms-full.txt
- group: auth
  href: https://artifacts.apis.io/tapetide-com/authentication/tapetide-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tapetide-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tapetide-com/security/tapetide-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tapetide-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tapetide.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tapetide.com/mcp/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Tapetide-hq
- group: commercial
  title: ''
  type: Pricing
  url: https://tapetide.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tapetide.com/privacy
- group: operate
  title: ''
  type: Roadmap
  url: https://tapetide.com/feedback/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tapetide.com/terms
created: '2026-11-26'
description: Tapetide provides AI-driven research and analytics for Indian stock market investors. Their platform offers real-time stock data, technical analysis, portfolio scoring, and AI-powered insights. Users can query financials, market flows, and receive personalized recommendations via the MCP (Machine Call Protocol) interface. The service includes a free tier with basic data and paid plans for advanced analytics, pricing details, and enterprise integrations.
image: https://og.tapetide.com/page.png?path=%2F&v=3
json_schemas:
- name: FundDebtSecurity
  property_count: 26
  slug: tapetide-com-fund-debt-security
- name: FundPortfolioHoldingsMeta
  property_count: 13
  slug: tapetide-com-fund-portfolio-holdings-meta
- name: FundSchemeDebtFiguresItem
  property_count: 9
  slug: tapetide-com-fund-scheme-debt-figures-item
- name: FundSchemePortfolioMeta
  property_count: 33
  slug: tapetide-com-fund-scheme-portfolio-meta
- name: Ipo
  property_count: 41
  slug: tapetide-com-ipo
- name: StockValuationHistoryItem
  property_count: 22
  slug: tapetide-com-stock-valuation-history-item
jsonld:
- class_count: 120
  name: Tapetide Com Context
  property_count: 460
  slug: tapetide-com-context
layout: provider
modified: '2026-11-26'
name: Tapetide
nav: Providers
network: true
overview: 'Tapetide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Derivatives API, Filings API, and 16 more. Tagged areas include Artificial Intelligence, Finance, Stock Market, Analytics, and Indian-Market.


  The Tapetide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tapetide''s developer surface includes getting-started guide, API reference, authentication, documentation, pricing, and 18 more developer resources.'
plans:
- name: Tapetide Plans Pricing
  plan_count: 4
  slug: tapetide-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Tapetide API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 6
  slug: tapetide-com-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 49.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.75
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 9.5
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 5.3
      total: 19
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Tapetide Authentication
  slug: tapetide-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Tapetide Domain Security
  slug: tapetide-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tapetide-com
tags:
- Artificial Intelligence
- Finance
- Stock Market
- Analytics
- Indian-Market
website: https://tapetide.com/
---
