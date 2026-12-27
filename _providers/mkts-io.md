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
  band: agent-ready
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: mkts Agentic Access
  operation_count: 38
  slug: mkts-io-agentic-access
  summary_line: 38 operations · 7 acting
api_count: 1
apis:
- description: 'Hosted, read-only remote MCP server (Streamable HTTP) exposing mkts market tools: quotes, asset profiles, comparisons, screening, fundamentals, SEC filings, news, macro and market snapshots, price his'
  name: mkts Market Data MCP Server
  slug: mkts-mcp-server
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Archive API from mkts, for archive.
  name: mkts Archive API
  slug: mkts-io-archive-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Ask API from mkts, for ask.
  name: mkts Ask API
  slug: mkts-io-ask-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Asset API from mkts, for asset.
  name: mkts Asset API
  slug: mkts-io-asset-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Assets API from mkts, for assets.
  name: mkts Assets API
  slug: mkts-io-assets-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Brief API from mkts, for brief.
  name: mkts Brief API
  slug: mkts-io-brief-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Changelog API from mkts, for changelog.
  name: mkts Changelog API
  slug: mkts-io-changelog-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Compare API from mkts, for compare.
  name: mkts Compare API
  slug: mkts-io-compare-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Earnings API from mkts, for earnings.
  name: mkts Earnings API
  slug: mkts-io-earnings-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Filings API from mkts, for filings.
  name: mkts Filings API
  slug: mkts-io-filings-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Fundamentals API from mkts, for fundamentals.
  name: mkts Fundamentals API
  slug: mkts-io-fundamentals-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Journal API from mkts, for journal.
  name: mkts Journal API
  slug: mkts-io-journal-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Macro API from mkts, for macro.
  name: mkts Macro API
  slug: mkts-io-macro-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Market API from mkts, for market.
  name: mkts Market API
  slug: mkts-io-market-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Movers API from mkts, for movers.
  name: mkts Movers API
  slug: mkts-io-movers-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The News API from mkts, for news.
  name: mkts News API
  slug: mkts-io-news-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Ping API from mkts, for ping.
  name: mkts Ping API
  slug: mkts-io-ping-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Portfolio API from mkts, for portfolio.
  name: mkts Portfolio API
  slug: mkts-io-portfolio-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Register API from mkts, for register.
  name: mkts Register API
  slug: mkts-io-register-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Screen API from mkts, for screen.
  name: mkts Screen API
  slug: mkts-io-screen-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Sectors API from mkts, for sectors.
  name: mkts Sectors API
  slug: mkts-io-sectors-api
- baseURL: https://mkts.io/api/v1
  baseurl_source: declared
  description: The Trending API from mkts, for trending.
  name: mkts Trending API
  slug: mkts-io-trending-api
artifact_total: 40
common:
- group: agent
  href: https://artifacts.apis.io/mkts-io/agentic-access/mkts-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mkts-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/mkts-io/rate-limits/mkts-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mkts-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mkts-io/plans/mkts-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mkts-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/rules/mkts-io-rules.yml
  title: ''
  type: Spectral
  url: rules/mkts-io-rules.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/json-ld/mkts-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/mkts-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/mkts-io/vocabulary/mkts-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mkts-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mkts-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/data-model/mkts-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mkts-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/mkts-io/changelog/mkts-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mkts-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/conventions/mkts-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mkts-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/lifecycle/mkts-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mkts-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/errors/mkts-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mkts-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mkts-io/conformance/mkts-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mkts-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mkts-io/llms/mkts-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mkts-io-llms.txt
- group: other
  href: https://artifacts.apis.io/mkts-io/a2a/mkts-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mkts-io-a2a.yml
- group: build
  href: https://artifacts.apis.io/mkts-io/mcp/mkts-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/mkts-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/mkts-io/mcp/mkts-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mkts-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mkts-io/well-known/mkts-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mkts-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mkts-io/hosts/mkts-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mkts-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mkts-io/integrations/mkts-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mkts-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mkts-io/vendors/mkts-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mkts-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mkts-io/authentication/mkts-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mkts-io-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://mkts.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mkts.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://mkts.io/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://mkts.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://mkts.io/signup
- group: start
  title: ''
  type: Login
  url: https://mkts.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mkts.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mkts.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://mkts.io/status
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mkts-io
- group: build
  title: ''
  type: Examples
  url: https://github.com/mkts-io/mkts-examples
- group: auth
  href: https://artifacts.apis.io/mkts-io/security/mkts-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mkts-io-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mkts.io/privacy
created: '2026-12-25'
description: mkts is a market data service for stocks, crypto, ETFs, commodities and forex built for developers and AI agents. Its REST API (v1) returns normalized quotes, live prices, historical OHLCV, fundamentals built from SEC XBRL filings, SEC filing search, options chains, earnings, news, screeners and a macro snapshot, plus a point-in-time archive that excludes later revisions so backtests cannot see hindsight. Every response carries provenance (asOf, dataAgeMs, freshness, sources, requestId). Public data works keyless; a free API key raises limits and unlocks portfolio, journal and watchlist workflows, and a hosted read-only remote MCP server exposes the market tools to agents.
image: https://mkts.io/opengraph-image?f11d5b3f80061fa9
json_schemas:
- name: Asset
  property_count: 12
  slug: mkts-io-asset
- name: FundamentalsPeriod
  property_count: 21
  slug: mkts-io-fundamentals-period
- name: FundamentalsScreenRow
  property_count: 34
  slug: mkts-io-fundamentals-screen-row
- name: Meta
  property_count: 9
  slug: mkts-io-meta
- name: OptionContract
  property_count: 12
  slug: mkts-io-option-contract
- name: SecFiling
  property_count: 7
  slug: mkts-io-sec-filing
jsonld:
- class_count: 13
  name: Mkts Io Context
  property_count: 101
  slug: mkts-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mkts.io; 15 tools listed.
  name: mkts Market Data MCP
  slug: mkts-market-data-mcp
modified: '2026-12-25'
name: mkts
nav: Providers
network: true
overview: 'mkts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Archive API, Ask API, Asset API, and 19 more. Tagged areas include Company, Market Data, Financial Data, Stocks, and Cryptocurrency.


  The mkts catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  mkts'' developer surface includes changelog, authentication, documentation, pricing, signup flow, code examples, and 29 more developer resources.'
plans:
- name: mkts Plans Pricing
  plan_count: 2
  slug: mkts-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 6
  name: mkts Rate Limits
  slug: mkts-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: mkts API Rules
  rule_count: 51
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 4
  slug: mkts-io-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.03
      facet: regulatory
      mean: 20.6
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.51
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 75.8
    developer_ergonomics: 32.0
    discoverability: 75.0
    operational_transparency: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.2
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: mkts Authentication
  slug: mkts-io-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: mkts Domain Security
  slug: mkts-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: mkts-io-market-snapshot
  slug: mkts-io-market-snapshot
  url: https://artifacts.apis.io/mkts-io/skills/mkts-io-market-snapshot.md
- name: mkts-io-point-in-time-backtest
  slug: mkts-io-point-in-time-backtest
  url: https://artifacts.apis.io/mkts-io/skills/mkts-io-point-in-time-backtest.md
- name: mkts-io-quote-lookup
  slug: mkts-io-quote-lookup
  url: https://artifacts.apis.io/mkts-io/skills/mkts-io-quote-lookup.md
- name: mkts-io-sec-filings-research
  slug: mkts-io-sec-filings-research
  url: https://artifacts.apis.io/mkts-io/skills/mkts-io-sec-filings-research.md
slug: mkts-io
tags:
- Company
- Market Data
- Financial Data
- Stocks
- Cryptocurrency
- ETFs
- SEC Filings
- MCP
- AI Agents
website: https://mkts.io/
---
