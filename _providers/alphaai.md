---
access_model:
  confidence: high
  label: Freemium, self-service
  onboarding: unknown
  pricing: freemium
  public: true
  source:
  - https://alphai.io/pricing
  - https://alphai.io/account/api-keys
  - https://alphai.io/developers
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: true
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AlphAI Agentic Access
  operation_count: 26
  slug: alphaai-agentic-access
  summary_line: 26 operations
api_count: 3
apis:
- description: Hosted MCP server over Streamable HTTP exposing fifteen tools for news search, ticker news, trending, actionable-now, macro, economic calendar, insider news, pair analysis, article retrieval, ticker d
  name: AlphAI MCP Server
  slug: alphaai-mcp-server
- description: 'Provider-published open-source pack of five Claude Code agent skills wrapping the MCP tools into ready-made workflows: one-ticker brief, market pulse, insider-activity scan, two-ticker read-across, an'
  name: AlphAI Claude Code Skills
  slug: alphaai-claude-code-skills
- baseURL: https://api.alphai.io
  baseurl_source: declared
  description: Scheduled US macro releases (FOMC, CPI, jobs, GDP, PCE…).
  name: AlphAI Calendar API
  phrasing_intents:
  - id: getApiCalendar
    intent: Get the US economic calendar
    question: When are the next FOMC decisions and minutes?
  phrasing_ops: 1
  slug: alphaai-calendar-api
- baseURL: https://api.alphai.io
  baseurl_source: declared
  description: Relevance-scored, ticker-linked news.
  name: AlphAI News API
  phrasing_intents:
  - id: getApiNews
    intent: List enriched financial news
    question: What is the most relevant news about NVDA right now?
  - id: getApiNewsSearch
    intent: Search the news feed
    question: Can I search the news for a specific word or phrase?
  - id: getApiNewsTrending
    intent: Get trending stories from the last 48 hours
    question: What are the top trending stories from the past 48 hours?
  - id: getApiNewsInsider
    intent: List insider transactions
    question: Which insiders of a company have been buying or selling recently?
  - id: getApiNewsInsiderClusters
    intent: Find episodes of several insiders buying together
    question: Are there episodes where several insiders of one company bought together?
  - id: getApiNewsMacro
    intent: List macro, commodities and geopolitics news
    question: What are the latest central bank decisions and inflation prints?
  - id: getApiNewsBrief
    intent: Get a compact news brief across tickers
    question: Can I get a compact news brief covering several tickers?
  - id: getApiNewsByUid
    intent: Get one news article by UID
    question: Can I fetch a single enriched news article by its UID?
  phrasing_ops: 9
  slug: alphaai-news-api
- baseURL: https://api.alphai.io
  baseurl_source: declared
  description: Active equity, crypto, and foreign symbols (tickers).
  name: AlphAI Symbols API
  phrasing_intents:
  - id: getApiSymbols
    intent: List active tickers
    question: Which US equities, ETFs and crypto tickers are active?
  - id: getApiSymbolsByTicker
    intent: Get a ticker's details
    question: What is the full name and description of a ticker?
  - id: getApiSymbolsByTickerSentimentSummary
    intent: Get a ticker's 7-day sentiment rollup
    question: How bullish or bearish is the press coverage of a stock over the last week?
  - id: getApiSymbolsByTickerInsiderSummary
    intent: Get a ticker's 30-day insider activity
    question: How much have insiders bought or sold of a company in the last 30 days?
  - id: getApiSymbolsByTickerEarnings
    intent: List a ticker's AlphAI earnings reads
    question: What did AlphAI's earnings read find in a company's latest earnings filing?
  - id: getApiSymbolsByTickerEarningsLatest
    intent: Get the most recent earnings read for a ticker
    question: What did AlphAI's newest earnings read say about a company?
  - id: getApiSymbolsByTickerInsiderTrades
    intent: List insider trades for a ticker
    question: Who are the insiders buying or selling a company right now?
  - id: getApiSymbolsByTickerPeers
    intent: List related tickers for a stock
    question: Which companies are in the same industry as a given stock?
  phrasing_ops: 10
  slug: alphaai-symbols-api
- baseURL: https://mcp.alphai.io/mcp
  baseurl_source: declared
  description: What each data source holds — from when, how dense, with which caveats.
  name: AlphAI Coverage API
  phrasing_intents:
  - id: getApiCoverage
    intent: Read the coverage passport
    question: Which data sources does the coverage passport list?
  phrasing_ops: 1
  slug: alphaai-coverage-api
- baseURL: https://mcp.alphai.io/mcp
  baseurl_source: declared
  description: Descriptive news activity and supporting headlines.
  name: AlphAI Radar API
  phrasing_intents:
  - id: getRadarSnapshot
    intent: Rank news activity for a watchlist or market
    question: Which stocks are showing the most news activity right now?
  phrasing_ops: 1
  slug: alphaai-radar-api
- baseURL: https://mcp.alphai.io/mcp
  baseurl_source: declared
  description: Market events covered by two or more publishers, summarised from their sources.
  name: AlphAI Stories API
  phrasing_intents:
  - id: getApiStoriesTop
    intent: Get the top stories of the last 48 hours
    question: What are the strongest stories from the past two days?
  - id: getApiStories
    intent: List the latest stories
    question: What is the newest story on the feed?
  - id: getApiStoriesByStoryId
    intent: Get a story by its id
    question: What summary and key facts does a story have?
  - id: getApiStoriesByStoryIdMaterials
    intent: List the articles behind a story
    question: Which articles went into a story's summary?
  phrasing_ops: 4
  slug: alphaai-stories-api
- baseURL: https://mcp.alphai.io/mcp
  baseurl_source: declared
  description: The Oauth API from AlphAI — 8 operation(s) for oauth.
  name: AlphAI OAuth API
  slug: alphaai-oauth-api
- baseURL: https://mcp.alphai.io/mcp
  baseurl_source: declared
  description: The .well Known API from AlphAI — 4 operation(s) for .well known.
  name: AlphAI .well Known API
  slug: alphaai-well-known-api
artifact_total: 51
asyncapis:
- description: ''
  name: Alphaai Webhooks
  slug: alphaai-webhooks
collections:
- collection_type: open
  name: alphai REST API
  slug: open-alphaai-rest-api
common:
- group: company
  title: ''
  type: Website
  url: https://alphai.io
- group: commercial
  href: https://artifacts.apis.io/alphaai/finops/alphaai-finops.yml
  title: ''
  type: FinOps
  url: finops/alphaai-finops.yml
- group: design
  href: https://artifacts.apis.io/alphaai/rules/alphaai-rules.yml
  title: ''
  type: Spectral
  url: rules/alphaai-rules.yml
- group: design
  href: https://artifacts.apis.io/alphaai/json-ld/alphaai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alphaai-context.jsonld
- group: design
  href: https://artifacts.apis.io/alphaai/vocabulary/alphaai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alphaai-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/alphaai/hosts/alphaai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alphaai-hosts.yml
- group: other
  href: https://artifacts.apis.io/alphaai/vendors/alphaai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alphaai-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://alphai.io
- group: start
  title: ''
  type: APIOnboarding
  url: https://api.alphai.io/.well-known/api-onboarding
- group: other
  href: https://artifacts.apis.io/alphaai/capabilities/alphaai-capability-edges.yml
  title: AlphAI Business Capability Map
  type: CapabilityMap
  url: capabilities/alphaai-capability-edges.yml
- group: commercial
  title: MIT
  type: License
  url: https://github.com/makeev/alphai-claude-skills/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/alphaai/overlays/alphaai-rest-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/alphaai-rest-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://alphai.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://alphai.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.alphai.io/api/schema/swagger-ui/
- group: start
  title: ''
  type: GettingStarted
  url: https://alphai.io/getting-started
- group: operate
  title: ''
  type: Support
  url: https://alphai.io/contact
- group: company
  title: ''
  type: Blog
  url: https://alphai.io/research
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeev
- group: operate
  title: ''
  type: Roadmap
  url: https://alphai.io/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://alphai.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alphai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alphai.io/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/mmakeevs-team/alphaai-financial-news-api
- group: start
  title: ''
  type: GettingStarted
  url: https://alphai.io/developers
- group: build
  title: ''
  type: Examples
  url: https://alphai.io/examples
- group: operate
  title: ''
  type: Support
  url: https://alphai.io/contact
- group: company
  title: ''
  type: Blog
  url: https://alphai.io/research
- group: company
  title: ''
  type: BlogRSS
  url: https://alphai.io/research/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makeev
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/mmakeevs-team/alphaai-financial-news-api
- group: commercial
  title: ''
  type: Pricing
  url: https://alphai.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://alphai.io/account/api-keys
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alphai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alphai.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.alphai.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://alphai.io/changelog
- group: operate
  href: https://artifacts.apis.io/alphaai/changelog/alphaai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alphaai-changelog.yml
- group: design
  href: https://artifacts.apis.io/alphaai/lifecycle/alphaai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alphaai-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/alphaai/authentication/alphaai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alphaai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alphaai/scopes/alphaai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alphaai-scopes.yml
- group: auth
  title: ''
  type: Security
  url: https://api.alphai.io/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/alphaai/well-known/alphaai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/alphaai-security.txt
- group: auth
  href: https://artifacts.apis.io/alphaai/security/alphaai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alphaai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alphaai/security/alphaai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alphaai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/alphaai/well-known/alphaai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alphaai-well-known.yml
- group: design
  href: https://artifacts.apis.io/alphaai/conformance/alphaai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alphaai-conformance.yml
- group: design
  href: https://artifacts.apis.io/alphaai/conventions/alphaai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alphaai-conventions.yml
- group: design
  href: https://artifacts.apis.io/alphaai/errors/alphaai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alphaai-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/alphaai/rate-limits/alphaai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alphaai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alphaai/plans/alphaai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alphaai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/alphaai/data-model/alphaai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alphaai-data-model.yml
- group: design
  href: https://artifacts.apis.io/alphaai/asyncapi/alphaai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/alphaai-webhooks.yml
- group: build
  href: https://artifacts.apis.io/alphaai/packages/alphaai-packages.yml
  title: ''
  type: Packages
  url: packages/alphaai-packages.yml
- group: build
  href: https://artifacts.apis.io/alphaai/packages/alphaai-packages.yml
  title: ''
  type: SDKs
  url: packages/alphaai-packages.yml
- group: start
  href: https://artifacts.apis.io/alphaai/sandbox/alphaai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/alphaai-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/alphaai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/alphaai/agentic-access/alphaai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alphaai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/alphaai/terms/alphaai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alphaai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alphaai/privacy/alphaai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alphaai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alphaai/eligibility/alphaai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alphaai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alphaai/ai-preferences/alphaai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alphaai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alphaai/data-license/alphaai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alphaai-data-license.yml
created: '2026-07-05'
description: A REST API and agent-native platform for relevance-scored, ticker-linked financial news, built for trading bots, agent backends, and dashboards. Every article is enriched at ingest with a 1-10 relevance score, one of fourteen categories, validated ticker links, and per-ticker sentiment with an impact analysis and confidence rating, plus structured SEC Form 4 insider data sourced from EDGAR. The same data core is served three ways — an OpenAPI 3.1 REST API at api.alphai.io, a hosted MCP server with OAuth 2.1 and dynamic client registration at mcp.alphai.io, and HMAC-signed webhooks on the Pro tier — alongside first-party Python, TypeScript and Rust clients and a provider-published pack of Claude Code agent skills.
finops:
- has_sources: true
  method: derived
  name: AlphAI Finops
  primary_unit: subscription
  service_category: ''
  slug: alphaai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alphaai.png
json_schemas:
- name: Body_oauth_authorize_consent_oauth_authorize_consent_post
  property_count: 3
  slug: alphaai-body-oauth-authorize-consent-oauth-authorize-consent-post
- name: Body_oauth_introspect_oauth_introspect_post
  property_count: 1
  slug: alphaai-body-oauth-introspect-oauth-introspect-post
- name: Body_oauth_revoke_oauth_revoke_post
  property_count: 2
  slug: alphaai-body-oauth-revoke-oauth-revoke-post
- name: Body_oauth_token_oauth_token_post
  property_count: 6
  slug: alphaai-body-oauth-token-oauth-token-post
- name: CalendarEvents
  property_count: 1
  slug: alphaai-calendar-events
- name: Coverage
  property_count: 4
  slug: alphaai-coverage
- name: InsiderClustersPage
  property_count: 3
  slug: alphaai-insider-clusters-page
- name: LatestEarningsPointer
  property_count: 6
  slug: alphaai-latest-earnings-pointer
- name: NewsPagination
  property_count: 3
  slug: alphaai-news-pagination
- name: NewsSearchPage
  property_count: 5
  slug: alphaai-news-search-page
- name: SnapshotPreviewDTO
  property_count: 22
  slug: alphaai-radar-snapshot
- name: RichNewsArticle
  property_count: 9
  slug: alphaai-rich-news-article
- name: SectorSymbols
  property_count: 8
  slug: alphaai-sector-symbols
- name: StoriesPage
  property_count: 2
  slug: alphaai-stories-page
- name: StoryLookup
  property_count: 4
  slug: alphaai-story-lookup
- name: StoryMaterials
  property_count: 3
  slug: alphaai-story-materials
- name: Symbol
  property_count: 19
  slug: alphaai-symbol
- name: TickerEarningsHistory
  property_count: 3
  slug: alphaai-ticker-earnings-history
- name: TickerInsiderSummary
  property_count: 9
  slug: alphaai-ticker-insider-summary
- name: TickerInsiderTrades
  property_count: 8
  slug: alphaai-ticker-insider-trades
- name: TopStories
  property_count: 3
  slug: alphaai-top-stories
- name: WatchlistBriefDTO
  property_count: 11
  slug: alphaai-watchlist-brief-dto
jsonld:
- class_count: 99
  name: Alphaai Context
  property_count: 386
  slug: alphaai-context
layout: provider
mcp_servers:
- description: ''
  name: AlphAI MCP Server
  slug: mcp
modified: '2026-08-11'
name: AlphAI
nav: Providers
network: true
overview: 'AlphAI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Calendar API, News API, Symbols API, and 7 more. Tagged areas include Financial News, Stock Market, SEC Filings, Insider Trading, and Fintech.


  The AlphAI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  AlphAI''s developer surface includes signup flow, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 56 more developer resources.'
plans:
- name: AlphAI Plans Pricing
  plan_count: 4
  slug: alphaai-plans-pricing
- name: AlphAI Price Estimates
  plan_count: 0
  slug: alphaai-price-estimates
random_paper: 0
rate_limits:
- limit_count: 6
  name: AlphAI Rate Limits
  slug: alphaai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: AlphAI API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 4
    warn: 9
  slug: alphaai-rules
scopes:
- name: AlphAI Scopes
  scope_count: 2
  slug: alphaai-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: exemplar
  composite: 77.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.83
      facet: regulatory
      mean: 20.6
      score: 39.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 75.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 77.43
  coverage:
    artifact_dirs: 47
    catalog_earned: 92.8
    catalog_earned_first_party: 24.0
    catalog_gap: 22.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 79.1
    discoverability: 90.0
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - bulgaria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 77.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 75.0
      derived: 0
      marker_coverage: 87.5
      total: 8
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alphaai/alphaai-2026-08-17T080047.png
security:
- kind: authentication
  name: AlphAI Authentication
  slug: alphaai-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: AlphAI Domain Security
  slug: alphaai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AlphAI Vulnerability Disclosure
  slug: alphaai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: insider-radar
  slug: alphaai-insider-radar
  url: https://artifacts.apis.io/alphaai/skills/alphaai-insider-radar.md
- name: manage-alerts
  slug: alphaai-manage-alerts
  url: https://artifacts.apis.io/alphaai/skills/alphaai-manage-alerts.md
- name: market-pulse
  slug: alphaai-market-pulse
  url: https://artifacts.apis.io/alphaai/skills/alphaai-market-pulse.md
- name: peer-readacross
  slug: alphaai-peer-readacross
  url: https://artifacts.apis.io/alphaai/skills/alphaai-peer-readacross.md
- name: stock-brief
  slug: alphaai-stock-brief
  url: https://artifacts.apis.io/alphaai/skills/alphaai-stock-brief.md
slug: alphaai
tags:
- Financial News
- Stock Market
- SEC Filings
- Insider Trading
- Fintech
- Market Data
- Sentiment
- AI Agents
- MCP
- LLM
- Trading
website: https://alphai.io
---
