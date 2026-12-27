---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: tickdb-ai Agentic Access
  operation_count: 46
  slug: tickdb-ai-agentic-access
  summary_line: 46 operations
api_count: 1
apis:
- description: Real-time market data API for stocks, forex, metals, indices, China/HK futures, and crypto.
  name: TickDB Market Data API
  slug: tickdb-market-data-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The account API from tickdb-ai — 1 operation(s) for account.
  name: tickdb-ai Account API
  phrasing_intents:
  - id: getAPIKeyStatus
    intent: Check my API key's expiry
    question: When does my API key expire?
  phrasing_ops: 1
  slug: tickdb-ai-account-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The fundamentals-capital-actions API from tickdb-ai — 4 operation(s) for fundamentals-capital-actions.
  name: tickdb-ai Fundamentals Capital Actions API
  phrasing_intents:
  - id: getFundamentalsDividends
    intent: List a stock's dividend history
    question: What dividends has a company paid over the past year?
  - id: getFundamentalsDividendsTTM
    intent: Get a stock's trailing twelve-month dividends
    question: What is the total cash dividend per share over the last 12 months?
  - id: getFundamentalsBuyback
    intent: Get a company's stock buyback plans
    question: Has the company announced a stock buyback program?
  - id: getFundamentalsCorporateActions
    intent: List a stock's corporate actions
    question: What stock splits, reverse splits or rights issues has a company done?
  phrasing_ops: 4
  slug: tickdb-ai-fundamentals-capital-actions-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The fundamentals-company API from tickdb-ai — 2 operation(s) for fundamentals-company.
  name: tickdb-ai Fundamentals Company API
  phrasing_intents:
  - id: getFundamentalsProfile
    intent: Get a company's basic profile
    question: What is the industry and market of a listed company?
  - id: getFundamentalsExecutives
    intent: List a company's executives and directors
    question: Who are the current executives and board members of a company?
  phrasing_ops: 2
  slug: tickdb-ai-fundamentals-company-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The fundamentals-events API from tickdb-ai — 8 operation(s) for fundamentals-events.
  name: tickdb-ai Fundamentals Events API
  phrasing_intents:
  - id: getFundamentalsNews
    intent: List news for a stock
    question: What news has been published about a particular stock?
  - id: getFundamentalsNewsDetail
    intent: Get a news article's full text
    question: How do I read the full text of a news article?
  - id: getFundamentalsCalendarReport
    intent: List earnings and results events
    question: When are the next earnings announcements for a stock?
  - id: getFundamentalsCalendarDividend
    intent: List dividend events
    question: What dividends are scheduled for a stock?
  - id: getFundamentalsCalendarSplit
    intent: List stock splits and reverse splits
    question: When are stocks scheduled to split or reverse split?
  - id: getFundamentalsCalendarIPO
    intent: List new listings and IPOs
    question: Which new stocks are scheduled to list?
  - id: getFundamentalsCalendarOther
    intent: List macro, holidays and meetings
    question: What macro data, holidays or board meetings are scheduled?
  - id: getFundamentalsMarketStatus
    intent: Check market trading status
    question: Is the market open right now?
  phrasing_ops: 8
  slug: tickdb-ai-fundamentals-events-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The fundamentals-financials API from tickdb-ai — 5 operation(s) for fundamentals-financials.
  name: tickdb-ai Fundamentals Financials API
  phrasing_intents:
  - id: getFundamentalsFinancialsLatest
    intent: Get the latest financial statements
    question: What were the most recent profit, balance sheet and cash flow figures for a stock?
  - id: getFundamentalsFinancialsAnnual
    intent: Get annual financial statements
    question: What are the annual profit, balance sheet and cash flow figures for a stock?
  - id: getFundamentalsFinancialsTTM
    intent: Get trailing twelve months financials
    question: What are the trailing twelve months profit and cash flow figures for a stock?
  - id: getFundamentalsSegmentsLatest
    intent: Get the latest revenue breakdown
    question: How are a company's revenues broken down by business or region in the latest report?
  - id: getFundamentalsSegmentsHistory
    intent: Get historical revenue breakdown
    question: What has been a company's revenue breakdown over past reports?
  phrasing_ops: 5
  slug: tickdb-ai-fundamentals-financials-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The fundamentals-holders API from tickdb-ai — 4 operation(s) for fundamentals-holders.
  name: tickdb-ai Fundamentals Holders API
  phrasing_intents:
  - id: getFundamentalsShareholdersLatest
    intent: Get the latest shareholder snapshot
    question: Who are the current shareholders of a stock right now?
  - id: getFundamentalsShareholdersTop
    intent: List top shareholders and their holdings
    question: Which major shareholders hold a stock and how has their stake changed?
  - id: getFundamentalsShareholderDetail
    intent: Get one shareholder's holdings and trades
    question: What are the holdings and trades of a specific shareholder?
  - id: getFundamentalsFundHoldingsLatest
    intent: List funds holding a stock and their weights
    question: Which funds hold a particular stock and what percentage do they allocate?
  phrasing_ops: 4
  slug: tickdb-ai-fundamentals-holders-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The fundamentals-valuation-industry API from tickdb-ai — 6 operation(s) for fundamentals-valuation-industry.
  name: tickdb-ai Fundamentals Valuation Industry API
  phrasing_intents:
  - id: getFundamentalsValuationLatest
    intent: Get a stock's latest valuation
    question: What is a stock's current P/E ratio and its range over the last year?
  - id: getFundamentalsValuationTimeSeries
    intent: Get a stock's historical P/E
    question: How has a company's P/E changed day by day over time?
  - id: getFundamentalsIndustryPeers
    intent: Compare a stock to its peers
    question: Which companies are peers of a given stock, and how do their valuations compare?
  - id: getFundamentalsIndustryDistribution
    intent: Get valuation distribution in a stock's industry
    question: How is valuation distributed across a company's industry?
  - id: getFundamentalsIndustriesRank
    intent: Rank industries by an indicator
    question: Which industries rank highest on a given indicator in a market?
  - id: getFundamentalsIndustriesTree
    intent: Get the industry classification hierarchy
    question: What top-level industry does a given industry belong to?
  phrasing_ops: 6
  slug: tickdb-ai-fundamentals-valuation-industry-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The Market API from tickdb-ai — 15 operation(s) for market.
  name: tickdb-ai Market API
  phrasing_intents:
  - id: getV1MarketTicker
    intent: Get real-time market snapshots for symbols
    question: How do I get the latest price and volume for a stock or crypto?
  - id: getV1MarketTickerCnStock
    intent: Get full A-share market snapshot
    question: Can I get every A-share stock's current price and volume in one request?
  - id: getV1MarketTickerHkStock
    intent: Get full HK market snapshot
    question: Is there a full snapshot of all Hong Kong stocks right now?
  - id: getV1MarketTickerUsStock
    intent: Get full US market snapshot
    question: Can I get a full snapshot of all US stocks?
  - id: getV1MarketKline
    intent: Get K-line data for a symbol
    question: How do I get daily or hourly candles for a stock?
  - id: getV1MarketDepth
    intent: Get the order book depth
    question: What are the best bid and ask prices for a stock right now?
  - id: getV1MarketTrades
    intent: Get trade-by-trade executions
    question: What were the most recent trades for a stock?
  - id: getV1MarketKlineLatest
    intent: Get the K-line forming in the current period
    question: How do I see the K-line that is still forming in the current period?
  phrasing_ops: 15
  slug: tickdb-ai-market-api
- baseURL: https://api.tickdb.ai
  baseurl_source: declared
  description: The Symbols API from tickdb-ai — 1 operation(s) for symbols.
  name: tickdb-ai Symbols API
  phrasing_intents:
  - id: getV1SymbolsAvailable
    intent: List products TickDB supports
    question: Which forex, stock, index and crypto products does TickDB support?
  phrasing_ops: 1
  slug: tickdb-ai-symbols-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/tickdb-ai/capabilities/tickdb-ai-capability-edges.yml
  title: tickdb-ai Business Capability Map
  type: CapabilityMap
  url: capabilities/tickdb-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tickdb-ai/agentic-access/tickdb-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickdb-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tickdb-ai/rate-limits/tickdb-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tickdb-ai-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/tickdb-ai/rules/tickdb-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/tickdb-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/tickdb-ai/json-ld/tickdb-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickdb-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickdb-ai/vocabulary/tickdb-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickdb-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tickdb-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tickdb-ai/data-model/tickdb-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickdb-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/tickdb-ai/cli/tickdb-ai-cli.yml
  title: ''
  type: CLI
  url: cli/tickdb-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/tickdb-ai/changelog/tickdb-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tickdb-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/tickdb-ai/conventions/tickdb-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tickdb-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://tickdb.ai/security
- group: auth
  href: https://artifacts.apis.io/tickdb-ai/authentication/tickdb-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickdb-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/tickdb-ai/errors/tickdb-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickdb-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickdb-ai/conformance/tickdb-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickdb-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tickdb-ai/llms/tickdb-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickdb-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/tickdb-ai/a2a/tickdb-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tickdb-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/tickdb-ai/mcp/tickdb-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/tickdb-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tickdb-ai/mcp/tickdb-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tickdb-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tickdb-ai/well-known/tickdb-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickdb-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickdb-ai/hosts/tickdb-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tickdb-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/tickdb-ai/vendors/tickdb-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tickdb-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/tickdb-ai/packages/tickdb-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/tickdb-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/tickdb-ai/packages/tickdb-ai-packages.yml
  title: ''
  type: Packages
  url: packages/tickdb-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/tickdb-ai/security/tickdb-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tickdb-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tickdb-ai/security/tickdb-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickdb-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tickdb.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.tickdb.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tickdb.ai/zh-Hans/index
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tickdb.ai/zh-Hans/quick-start
- group: company
  title: ''
  type: Blog
  url: https://blog.tickdb.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TickDB/tickdb-unified-realtime-marketdata-api
- group: start
  title: ''
  type: Login
  url: https://tickdb.ai/login
- group: commercial
  title: ''
  type: Pricing
  url: https://tickdb.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tickdb.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://tickdb.ai/security
- group: operate
  title: ''
  type: Support
  url: https://tickdb.ai/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tickdb.ai/terms
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.tickdb.ai/zh-Hans/release-notes
- group: commercial
  href: https://artifacts.apis.io/tickdb-ai/terms/tickdb-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tickdb-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tickdb-ai/privacy/tickdb-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tickdb-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tickdb-ai/compliance/tickdb-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tickdb-ai-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/tickdb/tickdb-unified-realtime-marketdata-api
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.tickdb.ai/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.tickdb.ai/.well-known/skills/index.json
created: '2026-10-31'
description: TickDB provides real-time market data via REST and WebSocket APIs for stocks, forex, metals, indices, China and Hong Kong futures, and crypto. The platform offers comprehensive documentation, pricing plans, and developer resources, including a quick‑start guide, API reference, changelog, and support channels. Users can access data through the production API at https://api.tickdb.ai and explore detailed specs in OpenAPI and AsyncAPI formats. TickDB emphasizes security with a dedicated security page and privacy policy, and maintains an active blog and GitHub repository for community engagement.
image: https://tickdb.ai/logo.svg
json_schemas:
- name: FullMarketTickerResponse
  property_count: 3
  slug: tickdb-ai-full-market-ticker-response
- name: SuccessEnvelope
  property_count: 1
  slug: tickdb-ai-success-envelope
jsonld:
- class_count: 58
  name: Tickdb Ai Context
  property_count: 200
  slug: tickdb-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.tickdb.ai.
  name: tickdb-ai MCP Server
  slug: tickdb-ai-mcp-yml
modified: '2026-10-31'
name: tickdb-ai
nav: Providers
network: true
overview: 'tickdb-ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Fundamentals Capital Actions API, Fundamentals Company API, and 7 more. Tagged areas include Company, Finance, Market Data, and Real-Time.


  The tickdb-ai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  tickdb-ai''s developer surface includes CLI, changelog, authentication, API reference, documentation, getting-started guide, engineering blog, and 38 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 4
  name: tickdb-ai Rate Limits
  slug: tickdb-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: tickdb-ai API Rules
  rule_count: 52
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 3
  slug: tickdb-ai-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.17
      facet: regulatory
      mean: 20.6
      score: 28.4
      weight: 0.15
    base: 58.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.69
  coverage:
    artifact_dirs: 43
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.5
    developer_ergonomics: 69.1
    discoverability: 66.7
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tickdb-ai/tickdb-ai-2026-11-03T144718.png
security:
- kind: authentication
  name: tickdb-ai Authentication
  slug: tickdb-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: tickdb-ai Domain Security
  slug: tickdb-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: tickdb-ai Trust Center
  slug: tickdb-ai-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 1
skills:
- name: get-api-key-status
  slug: tickdb-ai-get-api-key-status
  url: https://artifacts.apis.io/tickdb-ai/skills/tickdb-ai-get-api-key-status.md
slug: tickdb-ai
tags:
- Company
- Finance
- Market Data
- Real-Time
website: https://tickdb.ai/
---
