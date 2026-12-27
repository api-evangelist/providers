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
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: signal
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Aries Financial Agentic Access
  operation_count: 160
  slug: finance-dev-agentic-access
  summary_line: 160 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Account management endpoints for positions, orders, and balances
  name: Aries Financial Accounts API
  slug: finance-dev-accounts-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Analytics endpoints for market data analysis including top gainers, losers, volume leaders, sector analysis, analyst ratings, market breadth, and net inflow
  name: Aries Financial Analytics API
  slug: finance-dev-analytics-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Calendar and mergers/acquisitions endpoints
  name: Aries Financial Calendar API
  slug: finance-dev-calendar-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Chart endpoints for config, symbols, history, quotes, and server time
  name: Aries Financial Chart API
  slug: finance-dev-chart-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Company profile, executives, peers, and financial metrics
  name: Aries Financial Company API
  slug: finance-dev-company-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: 'Corporate actions: spinoffs, tender offers, IPO calendar, dividends'
  name: Aries Financial Corporate Actions API
  slug: finance-dev-corporate-actions-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: 'Economy endpoints: inflation, inflation expectations, treasury yields'
  name: Aries Financial Economy API
  slug: finance-dev-economy-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: ETF profile, holdings, sector allocation, and country allocation
  name: Aries Financial ETF API
  slug: finance-dev-etf-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: SEC filings and filing similarity index
  name: Aries Financial Filings API
  slug: finance-dev-filings-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: 'Financials: reported, statements, revenue breakdown, short volume, ratios, short interest'
  name: Aries Financial Financials API
  slug: finance-dev-financials-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Indices endpoints for groups, list, search, bar, bars, chart-bars, realtime values
  name: Aries Financial Indices API
  slug: finance-dev-indices-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Logos search and sync endpoints
  name: Aries Financial Logos API
  slug: finance-dev-logos-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Market status and market holidays by exchange
  name: Aries Financial Market API
  slug: finance-dev-market-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Market data endpoints for symbol search, real-time data access, and equity details
  name: Aries Financial Market Data API
  slug: finance-dev-market-data-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: News and news sentiment endpoints
  name: Aries Financial News API
  slug: finance-dev-news-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: 'OAuth2 token issuance: exchange authorization codes, refresh tokens, or client credentials for access tokens'
  name: Aries Financial O Auth2 API
  slug: finance-dev-oauth2-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: 'Options endpoints: expiry dates, contracts, activity, trades, quotes, unusual activity'
  name: Aries Financial Options API
  slug: finance-dev-options-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Order management endpoints for placing, updating, canceling, and previewing orders
  name: Aries Financial Orders API
  slug: finance-dev-orders-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Company, fund, insider, and institutional ownership data
  name: Aries Financial Ownership API
  slug: finance-dev-ownership-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Historical YES/NO tick data for prediction-market contracts
  name: Aries Financial Prediction Historical Data API
  slug: finance-dev-prediction-historical-data-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Prediction-market reference data and full-text search over base events, events, and contracts
  name: Aries Financial Prediction Market Data API
  slug: finance-dev-prediction-market-data-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Closed beta. Place prediction-market orders and read back the authenticated user's order history.
  name: Aries Financial Prediction Orders API
  slug: finance-dev-prediction-orders-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Signals and bull-bear cases
  name: Aries Financial Signals API
  slug: finance-dev-signals-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Transcripts, company presentation, social sentiment, investment themes, supply chain, and ESG data
  name: Aries Financial Stock Alternative API
  slug: finance-dev-stock-alternative-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Analyst price targets, upgrades and downgrades, revenue, EBITDA, EBIT, and EPS estimates, and earnings surprises
  name: Aries Financial Stock Estimates API
  slug: finance-dev-stock-estimates-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Stock aggregate bars, daily summaries, snapshots, trades, and quotes
  name: Aries Financial Stocks API
  slug: finance-dev-stocks-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Technical patterns, support and resistance levels, aggregate technical indicators, and indicator time series
  name: Aries Financial Technical Analysis API
  slug: finance-dev-technical-analysis-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Basic information about the authenticated user.
  name: Aries Financial Users API
  slug: finance-dev-users-api
- baseURL: https://api.aries.com
  baseurl_source: declared
  description: Watchlist endpoints for listing, creating, updating, and deleting watchlists
  name: Aries Financial Watchlist API
  slug: finance-dev-watchlist-api
artifact_total: 45
common:
- group: other
  href: https://artifacts.apis.io/finance-dev/capabilities/finance-dev-capability-edges.yml
  title: Aries Financial Business Capability Map
  type: CapabilityMap
  url: capabilities/finance-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/finance-dev/agentic-access/finance-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/finance-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/finance-dev/plans/finance-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finance-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/rules/finance-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/finance-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/json-ld/finance-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/finance-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/finance-dev/vocabulary/finance-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/finance-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/finance-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/data-model/finance-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finance-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/finance-dev/changelog/finance-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finance-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/conventions/finance-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/finance-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/conventions/finance-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finance-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/finance-dev/authentication/finance-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finance-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/errors/finance-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finance-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finance-dev/conformance/finance-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finance-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finance-dev/llms/finance-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finance-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/finance-dev/a2a/finance-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/finance-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/finance-dev/well-known/finance-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/finance-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/finance-dev/hosts/finance-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finance-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/finance-dev/vendors/finance-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finance-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/finance-dev/packages/finance-dev-packages.yml
  title: ''
  type: Packages
  url: packages/finance-dev-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://finance.dev/sdks/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://finance.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://finance.dev/api-reference/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://finance.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/finance-dev/scopes/finance-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/finance-dev-scopes.yml
- group: auth
  href: https://artifacts.apis.io/finance-dev/security/finance-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finance-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finance.dev
- group: docs
  title: ''
  type: Documentation
  url: https://finance.dev/api-reference
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://finance.dev/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://finance.dev/.well-known/skills/index.json
created: '2026-12-02'
description: Aries Financial provides a brokerage API platform called Finance.dev, enabling developers and AI agents to trade stocks, ETFs, options, and prediction markets. The service offers real‑time market data, research data, and a hosted MCP server for automated trading workflows. It is aimed at fintech applications, algorithmic traders, and AI‑driven investment tools, with comprehensive documentation and SDKs.
image: https://ariesfinancialinc.mintlify.site/_mintlify/api/og/v2?division=Documentation&title=Aries+API%3A+Stock+Market+API+and+MCP+Server&description=Finance.dev+by+Aries%3A+a+stock+market+API+for+trading%2C+real-time+market+data+and+options%2C+with+SDKs%2C+plus+Aries+MCP+for+Claude%2C+ChatGPT+and+Cursor.&theme=ee60a00d22459cbc9960cbdc&signature=63cc0a08ed771d4070b77d4d994c7069ba89e6ed0b7ef78fa0467737b727439b
json_schemas:
- name: AccountBalanceV2
  property_count: 41
  slug: finance-dev-account-balance-v2
- name: CompanyEsgResponse
  property_count: 6
  slug: finance-dev-company-esg-response
- name: HistoricalEsgResponse
  property_count: 2
  slug: finance-dev-historical-esg-response
- name: PredOrdersOrder
  property_count: 34
  slug: finance-dev-pred-orders-order
- name: StockSnapshotsResponse
  property_count: 3
  slug: finance-dev-stock-snapshots-response
- name: TenderOffersResponse
  property_count: 2
  slug: finance-dev-tender-offers-response
jsonld:
- class_count: 120
  name: Finance Dev Context
  property_count: 444
  slug: finance-dev-context
layout: provider
modified: '2026-12-02'
name: Aries Financial
nav: Providers
network: true
overview: 'Aries Financial publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, Analytics API, Calendar API, and 26 more. Tagged areas include Finance, Brokerage, Trading, and Artificial Intelligence.


  The Aries Financial catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aries Financial''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, and 25 more developer resources.'
plans:
- name: Aries Financial Plans Pricing
  plan_count: 12
  slug: finance-dev-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Aries Financial API Rules
  rule_count: 72
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 22
  slug: finance-dev-rules
scopes:
- name: Aries Financial Scopes
  scope_count: 13
  slug: finance-dev-scopes
  summary_line: 13 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 20.6
      score: 22.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.58
  coverage:
    artifact_dirs: 27
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 81.5
    developer_ergonomics: 48.3
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 22.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Aries Financial Authentication
  slug: finance-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aries Financial Domain Security
  slug: finance-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: finance-dev-market-data-retrieve
  slug: finance-dev-market-data-retrieve
  url: https://artifacts.apis.io/finance-dev/skills/finance-dev-market-data-retrieve.md
- name: finance-dev-place-and-retrieve-prediction-order
  slug: finance-dev-place-and-retrieve-prediction-order
  url: https://artifacts.apis.io/finance-dev/skills/finance-dev-place-and-retrieve-prediction-order.md
- name: finance-dev-watchlist-create-and-retrieve
  slug: finance-dev-watchlist-create-and-retrieve
  url: https://artifacts.apis.io/finance-dev/skills/finance-dev-watchlist-create-and-retrieve.md
slug: finance-dev
tags:
- Finance
- Brokerage
- Trading
- Artificial Intelligence
website: https://finance.dev
---
