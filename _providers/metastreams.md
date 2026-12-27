---
access_model:
  confidence: high
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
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
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Metastreams Agentic Access
  operation_count: 14
  slug: metastreams-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The discovery API from Metastreams — 1 operation(s) for discovery.
  name: Metastreams Discovery API
  slug: metastreams-discovery-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The ohlcv API from Metastreams — 1 operation(s) for ohlcv.
  name: Metastreams Ohlcv API
  slug: metastreams-ohlcv-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The prices API from Metastreams — 1 operation(s) for prices.
  name: Metastreams Prices API
  slug: metastreams-prices-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The search API from Metastreams — 1 operation(s) for search.
  name: Metastreams Search API
  slug: metastreams-search-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The sessionTokens API from Metastreams — 1 operation(s) for sessiontokens.
  name: Metastreams Session Tokens API
  slug: metastreams-sessiontokens-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The stream API from Metastreams — 1 operation(s) for stream.
  name: Metastreams Stream API
  slug: metastreams-stream-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The tokens API from Metastreams — 2 operation(s) for tokens.
  name: Metastreams Tokens API
  slug: metastreams-tokens-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The trades API from Metastreams — 1 operation(s) for trades.
  name: Metastreams Trades API
  slug: metastreams-trades-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The trending API from Metastreams — 1 operation(s) for trending.
  name: Metastreams Trending API
  slug: metastreams-trending-api
- baseURL: https://api.metastreams.io
  baseurl_source: declared
  description: The wallets API from Metastreams — 3 operation(s) for wallets.
  name: Metastreams Wallets API
  slug: metastreams-wallets-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/metastreams/capabilities/metastreams-capability-edges.yml
  title: Metastreams Business Capability Map
  type: CapabilityMap
  url: capabilities/metastreams-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/metastreams/agentic-access/metastreams-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metastreams-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/metastreams/rate-limits/metastreams-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metastreams-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metastreams/plans/metastreams-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metastreams-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/metastreams/rules/metastreams-rules.yml
  title: ''
  type: Spectral
  url: rules/metastreams-rules.yml
- group: design
  href: https://artifacts.apis.io/metastreams/json-ld/metastreams-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/metastreams-context.jsonld
- group: design
  href: https://artifacts.apis.io/metastreams/vocabulary/metastreams-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/metastreams-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/metastreams/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/metastreams/data-model/metastreams-data-model.yml
  title: ''
  type: DataModel
  url: data-model/metastreams-data-model.yml
- group: operate
  href: https://artifacts.apis.io/metastreams/changelog/metastreams-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/metastreams-changelog.yml
- group: auth
  href: https://artifacts.apis.io/metastreams/authentication/metastreams-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metastreams-authentication.yml
- group: design
  href: https://artifacts.apis.io/metastreams/errors/metastreams-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/metastreams-problem-types.yml
- group: design
  href: https://artifacts.apis.io/metastreams/conformance/metastreams-conformance.yml
  title: ''
  type: Conformance
  url: conformance/metastreams-conformance.yml
- group: agent
  href: https://artifacts.apis.io/metastreams/llms/metastreams-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/metastreams-llms.txt
- group: other
  href: https://artifacts.apis.io/metastreams/a2a/metastreams-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/metastreams-a2a.yml
- group: other
  href: https://artifacts.apis.io/metastreams/hosts/metastreams-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metastreams-hosts.yml
- group: other
  href: https://artifacts.apis.io/metastreams/vendors/metastreams-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metastreams-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://metastreams.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.metastreams.io/resources/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.metastreams.io/reference/rest/token-details
- group: auth
  href: https://artifacts.apis.io/metastreams/security/metastreams-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metastreams-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://metastreams.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metastreams.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://metastreams.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://metastreams.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://metastreams.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://docs.metastreams.io/resources/support
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.metastreams.io/get-started/quickstart
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.metastreams.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.metastreams.io/.well-known/skills/index.json
created: '2026-11-24'
description: Metastreams provides real-time crypto market data via API, covering spot trading, perpetual futures, and prediction markets. Developers can access high‑frequency data streams over WebSocket or REST, enabling trading bots, analytics platforms, and AI agents to build sophisticated crypto applications.
image: https://metastreams.io/opengraph-image-12o0cb?84ed89df1dd7648c
json_schemas:
- name: SpotPulseSubscriptionConfig
  property_count: 4
  slug: metastreams-spot-pulse-subscription-config
- name: SpotTrendingFilter
  property_count: 4
  slug: metastreams-spot-trending-filter
- name: TradeSearch
  property_count: 7
  slug: metastreams-trade-search
- name: UiAssetSearchHit
  property_count: 0
  slug: metastreams-ui-asset-search-hit
- name: UiHolderSeries
  property_count: 7
  slug: metastreams-ui-holder-series
- name: UiPortfolioResponse
  property_count: 5
  slug: metastreams-ui-portfolio-response
jsonld:
- class_count: 98
  name: Metastreams Context
  property_count: 305
  slug: metastreams-context
layout: provider
modified: '2026-11-24'
name: Metastreams
nav: Providers
network: true
overview: 'Metastreams publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Discovery API, Ohlcv API, Prices API, and 7 more. Tagged areas include Company, Cryptocurrency, Real-Time Data, and Market Data.


  The Metastreams catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Metastreams'' developer surface includes changelog, authentication, API reference, documentation, pricing, support, getting-started guide, and 23 more developer resources.'
plans:
- name: Metastreams Plans Pricing
  plan_count: 4
  slug: metastreams-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 15
  name: Metastreams Rate Limits
  slug: metastreams-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Metastreams API Rules
  rule_count: 63
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 5
  slug: metastreams-rules
score:
  band: strong
  composite: 54.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.71
  coverage:
    artifact_dirs: 26
    catalog_earned: 78.2
    catalog_earned_first_party: 24.0
    catalog_gap: 36.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 45.9
    discoverability: 71.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metastreams/metastreams-2026-12-08T231123.png
security:
- kind: authentication
  name: Metastreams Authentication
  slug: metastreams-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Metastreams Domain Security
  slug: metastreams-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: token-list
  slug: metastreams-token-list
  url: https://artifacts.apis.io/metastreams/skills/metastreams-token-list.md
slug: metastreams
tags:
- Company
- Cryptocurrency
- Real-Time Data
- Market Data
website: https://metastreams.io/
---
