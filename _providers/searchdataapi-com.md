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
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 62.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SearchData API Agentic Access
  operation_count: 16
  slug: searchdataapi-com-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: Official public Bluesky XRPC trending topics, hashtag post search, and custom feed/list streams (1 Credit / call; 0 Credits on empty/404).
  name: SearchData API Bluesky Public XRPC API
  slug: searchdataapi-com-bluesky-public-xrpc-api
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: Real-time DuckDuckGo Instant Answer summaries, autocomplete suggestions, and news articles (1 Credit / call; 0 Credits on empty).
  name: SearchData API DuckDuckGo Direct API
  slug: searchdataapi-com-duckduckgo-direct-api
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: The Google Trends API from SearchData API, for google trends.
  name: SearchData API Google Trends API
  slug: searchdataapi-com-google-trends-api
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: Keyword news search with freshness filters and live topic headlines (TECHNOLOGY, BUSINESS, WORLD, SCIENCE, HEALTH, SPORTS).
  name: SearchData API Real-Time News Wire API
  slug: searchdataapi-com-real-time-news-wire-api
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: Real-time daily trending breakout queries and 54-week historical search interest curves (normalized 0–100 scale).
  name: SearchData API Search Trends & Velocity API
  slug: searchdataapi-com-search-trends-velocity-api
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: Ultra-low-latency (<80ms) search query completions for keyword research, programmatic SEO, and RAG query expansion.
  name: SearchData API Typeahead Autocomplete API
  slug: searchdataapi-com-typeahead-autocomplete-api
- baseURL: https://api.searchdataapi.com
  baseurl_source: declared
  description: Real-time organic search rankings, snippets, People Also Ask Q&A, Knowledge Graph entities, and related searches across 195 countries.
  name: SearchData API Web Search & SERP API
  slug: searchdataapi-com-web-search-serp-api
artifact_total: 24
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.searchdataapi.com<!--
- group: agent
  href: https://artifacts.apis.io/searchdataapi-com/agentic-access/searchdataapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/searchdataapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/searchdataapi-com/rate-limits/searchdataapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/searchdataapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/searchdataapi-com/plans/searchdataapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/searchdataapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/rules/searchdataapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/searchdataapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/json-ld/searchdataapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searchdataapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/vocabulary/searchdataapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searchdataapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/searchdataapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/data-model/searchdataapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searchdataapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/conventions/searchdataapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/searchdataapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/searchdataapi-com/authentication/searchdataapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searchdataapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/searchdataapi-com/scopes/searchdataapi-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/searchdataapi-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/lifecycle/searchdataapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/searchdataapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/errors/searchdataapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/searchdataapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/searchdataapi-com/conformance/searchdataapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searchdataapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searchdataapi-com/llms/searchdataapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searchdataapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/searchdataapi-com/a2a/searchdataapi-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/searchdataapi-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/searchdataapi-com/mcp/searchdataapi-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/searchdataapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/searchdataapi-com/mcp/searchdataapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/searchdataapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/searchdataapi-com/well-known/searchdataapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searchdataapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/searchdataapi-com/hosts/searchdataapi-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/searchdataapi-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/searchdataapi-com/integrations/searchdataapi-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/searchdataapi-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/searchdataapi-com/vendors/searchdataapi-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/searchdataapi-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://searchdataapi.com/status
- group: auth
  href: https://artifacts.apis.io/searchdataapi-com/security/searchdataapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchdataapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searchdataapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://searchdataapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://searchdataapi.com/docs/search
- group: commercial
  title: ''
  type: Pricing
  url: https://searchdataapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://searchdataapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://searchdataapi.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://searchdataapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://searchdataapi.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://searchdataapi.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://searchdataapi.com/privacy
created: '2026-12-23'
description: SearchData API is a real-time search data API for AI agents, RAG pipelines and SEO tools. It returns normalized JSON for Google web search results with People Also Ask, Google AI Overview answers with grounding citations, Google Shopping listings, Google Trends realtime breakouts, interest curves, regional and related queries, Google News search and top headlines, Google Suggest autocomplete, DuckDuckGo instant answers and news, and Bluesky public trending feeds. Access is by API key (x-api-key or Bearer), by OAuth 2.1 for its remote Model Context Protocol server, or keyless through x402 USDC pay-per-call on Base Mainnet. Billing is credit-based with a free trial, pay-as-you-go packs and monthly subscriptions.
image: https://searchdataapi.com/opengraph-image?faca057ce069c239
json_schemas:
- name: AutocompleteResponse
  property_count: 6
  slug: searchdataapi-com-autocomplete-response
- name: NewsResponse
  property_count: 6
  slug: searchdataapi-com-news-response
- name: SearchResponse
  property_count: 6
  slug: searchdataapi-com-search-response
- name: TrendsInterestResponse
  property_count: 6
  slug: searchdataapi-com-trends-interest-response
- name: TrendsRealtimeResponse
  property_count: 6
  slug: searchdataapi-com-trends-realtime-response
jsonld:
- class_count: 12
  name: Searchdataapi Com Context
  property_count: 37
  slug: searchdataapi-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.searchdataapi.com requiring OAuth; 17 tools listed.
  name: SearchData API Remote MCP Server
  slug: searchdata-api-remote-mcp-server
modified: '2026-12-23'
name: SearchData API
nav: Providers
network: true
overview: 'SearchData API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bluesky Public XRPC API, DuckDuckGo Direct API, Google Trends API, and 4 more. Tagged areas include Search, SERP, Google Trends, News, and Autocomplete.


  The SearchData API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SearchData API''s developer surface includes authentication, documentation, API reference, pricing, signup flow, and 30 more developer resources.'
plans:
- name: SearchData API Plans Pricing
  plan_count: 7
  slug: searchdataapi-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 5
  name: SearchData API Rate Limits
  slug: searchdataapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: SearchData API API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: searchdataapi-com-rules
scopes:
- name: SearchData API Scopes
  scope_count: 1
  slug: searchdataapi-com-scopes
  summary_line: 1 scope
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 57.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.64
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 79.6
    developer_ergonomics: 39.0
    discoverability: 91.7
    operational_transparency: 42.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SearchData API Authentication
  slug: searchdataapi-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: SearchData API Domain Security
  slug: searchdataapi-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: news-monitoring
  slug: searchdataapi-com-news-monitoring
  url: https://artifacts.apis.io/searchdataapi-com/skills/searchdataapi-com-news-monitoring.md
- name: serp-research
  slug: searchdataapi-com-serp-research
  url: https://artifacts.apis.io/searchdataapi-com/skills/searchdataapi-com-serp-research.md
- name: trend-detection
  slug: searchdataapi-com-trend-detection
  url: https://artifacts.apis.io/searchdataapi-com/skills/searchdataapi-com-trend-detection.md
slug: searchdataapi-com
tags:
- Search
- SERP
- Google Trends
- News
- Autocomplete
- MCP
- AI Agents
- RAG
- SEO
- x402
website: https://searchdataapi.com/
---
