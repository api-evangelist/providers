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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 1
  name: Angler Network Agentic Access
  operation_count: 77
  slug: angler-network-agentic-access
  summary_line: 77 operations · 25 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: 'Remote MCP server that connects Claude, ChatGPT, Cursor and other MCP clients to the Angler News feed: the latest headlines and a search over the last seven days with impact, sentiment, symbols, count'
  name: Angler News MCP Server
  slug: angler-news-mcp
- description: 'Open, read-only remote MCP server (Streamable HTTP, no authentication) for Angler Trade, a multi-venue perp DEX terminal: funding rates and funding arbitrage pairs across venues, perp prices, open-int'
  name: Angler Trade MCP Server
  slug: angler-trade-mcp
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The account API from Angler Network, for account.
  name: Angler Network Account API
  slug: angler-network-account-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The account-feeds API from Angler Network, for account-feeds.
  name: Angler Network Account Feeds API
  slug: angler-network-account-feeds-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The account-webhooks API from Angler Network, for account-webhooks.
  name: Angler Network Account Webhooks API
  slug: angler-network-account-webhooks-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The auth API from Angler Network, for auth.
  name: Angler Network Auth API
  slug: angler-network-auth-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The coins API from Angler Network, for coins.
  name: Angler Network Coins API
  slug: angler-network-coins-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The docs API from Angler Network, for docs.
  name: Angler Network Docs API
  slug: angler-network-docs-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The health API from Angler Network, for health.
  name: Angler Network Health API
  slug: angler-network-health-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The news API from Angler Network, for news.
  name: Angler Network News API
  slug: angler-network-news-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The prices API from Angler Network, for prices.
  name: Angler Network Prices API
  slug: angler-network-prices-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The sources API from Angler Network, for sources.
  name: Angler Network Sources API
  slug: angler-network-sources-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The subdomain-watch API from Angler Network, for subdomain-watch.
  name: Angler Network Subdomain Watch API
  slug: angler-network-subdomain-watch-api
- baseURL: https://api.angler.network
  baseurl_source: declared
  description: The ws API from Angler Network, for ws.
  name: Angler Network Ws API
  slug: angler-network-ws-api
artifact_total: 30
common:
- group: auth
  href: https://artifacts.apis.io/angler-network/scopes/angler-network-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/angler-network-scopes.yml
- group: agent
  href: https://artifacts.apis.io/angler-network/agentic-access/angler-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/angler-network-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/angler-network/rate-limits/angler-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/angler-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/angler-network/plans/angler-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/angler-network-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/angler-network/rules/angler-network-rules.yml
  title: ''
  type: Spectral
  url: rules/angler-network-rules.yml
- group: design
  href: https://artifacts.apis.io/angler-network/json-ld/angler-network-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/angler-network-context.jsonld
- group: design
  href: https://artifacts.apis.io/angler-network/vocabulary/angler-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/angler-network-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/angler-network/data-model/angler-network-data-model.yml
  title: ''
  type: DataModel
  url: data-model/angler-network-data-model.yml
- group: design
  href: https://artifacts.apis.io/angler-network/conventions/angler-network-conventions.yml
  title: ''
  type: Conventions
  url: conventions/angler-network-conventions.yml
- group: design
  href: https://artifacts.apis.io/angler-network/errors/angler-network-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/angler-network-problem-types.yml
- group: design
  href: https://artifacts.apis.io/angler-network/conformance/angler-network-conformance.yml
  title: ''
  type: Conformance
  url: conformance/angler-network-conformance.yml
- group: agent
  href: https://artifacts.apis.io/angler-network/llms/angler-network-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angler-network-llms.txt
- group: build
  href: https://artifacts.apis.io/angler-network/mcp/angler-network-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/angler-network-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/angler-network/mcp/angler-network-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/angler-network-mcp.yml
- group: agent
  href: https://artifacts.apis.io/angler-network/well-known/angler-network-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angler-network-well-known.yml
- group: other
  href: https://artifacts.apis.io/angler-network/hosts/angler-network-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/angler-network-hosts.yml
- group: build
  href: https://artifacts.apis.io/angler-network/integrations/angler-network-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/angler-network-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/angler-network/vendors/angler-network-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/angler-network-vendors.yml
- group: auth
  href: https://artifacts.apis.io/angler-network/authentication/angler-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/angler-network-authentication.yml
- group: auth
  href: https://artifacts.apis.io/angler-network/security/angler-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angler-network-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.angler.network/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.angler.network/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.angler.network/terms
- group: start
  title: ''
  type: SignUp
  url: https://news.angler.network/signup
- group: start
  title: ''
  type: Login
  url: https://app.angler.network/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.angler.network/#pricing
- group: docs
  title: ''
  type: Documentation
  url: https://api.angler.network/docs
- group: company
  title: ''
  type: Twitter
  url: https://x.com/Angler_Network
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/fnEUnVKBUW
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.angler.network/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.angler.network/privacy
- group: agent
  href: https://artifacts.apis.io/angler-network/llms/angler-network-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/angler-network-site-llms.txt
created: '2026-12-24'
description: Angler (Angler Network) streams real-time market news for crypto, stocks, forex and commodities to people and their AI agents. It ingests wire services, company filings, exchange announcements and social sources, removes duplicates, tags each headline with the assets it moves, and scores impact and sentiment with a short AI summary. It is read in the Angler News web app, a browser extension, Telegram and Discord alerts, email briefs, over an authenticated MCP server, and through the Angler API (REST, WebSocket and webhooks). A sibling product, Angler Trade, is a multi-venue perp DEX terminal with an open read-only MCP server.
json_schemas:
- name: APIKey
  property_count: 14
  slug: angler-network-apikey
- name: ChannelFilter
  property_count: 7
  slug: angler-network-channel-filter
- name: ExposureAccuracy
  property_count: 9
  slug: angler-network-exposure-accuracy
- name: NewsItem
  property_count: 21
  slug: angler-network-news-item
- name: Price
  property_count: 21
  slug: angler-network-price
- name: TicketRequest
  property_count: 3
  slug: angler-network-ticket-request
jsonld:
- class_count: 51
  name: Angler Network Context
  property_count: 228
  slug: angler-network-context
layout: provider
mcp_servers:
- description: Remote MCP server at news.angler.network requiring an API key; 3 tools listed.
  name: Angler News MCP
  slug: angler-news-mcp
- description: Remote MCP server at trade.angler.network; 7 tools listed.
  name: Angler Network MCP Server
  slug: angler
modified: '2026-12-24'
name: Angler Network
nav: Providers
network: true
overview: 'Angler Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Account API, Account Feeds API, Account Webhooks API, and 11 more. Tagged areas include Company, News, Financial Data, Cryptocurrency, and Market Data.


  The Angler Network catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Angler Network''s developer surface includes authentication, signup flow, pricing, documentation, and 28 more developer resources.'
plans:
- name: Angler Network Plans Pricing
  plan_count: 3
  slug: angler-network-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 4
  name: Angler Network Rate Limits
  slug: angler-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Angler Network API Rules
  rule_count: 51
  severity_counts:
    error: 32
    hint: 0
    info: 3
    warn: 16
  slug: angler-network-rules
scopes:
- name: Angler Network Scopes
  scope_count: 12
  slug: angler-network-scopes
  summary_line: 12 scopes
score:
  band: developing
  composite: 52.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 20.6
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.64
  coverage:
    artifact_dirs: 23
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.9
    developer_ergonomics: 25.6
    discoverability: 71.7
    operational_transparency: 28.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Angler Network Authentication
  slug: angler-network-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Angler Network Domain Security
  slug: angler-network-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: angler-network
tags:
- Company
- News
- Financial Data
- Cryptocurrency
- Market Data
- Sentiment Analysis
- MCP
- WebSocket
- Webhook
website: https://www.angler.network/
---
