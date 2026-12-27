---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  band_gated_from: agent-native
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
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 46.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: CryptoCoinStat Agentic Access
  operation_count: 28
  slug: cryptocoinstat-io-agentic-access
  summary_line: 28 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Public remote MCP server (streamable HTTP) with read-only tools for checking crypto tokens, contracts, addresses, signals and market gauges; no key needed within per-address limits, a data key adds da
  name: CryptoCoinStat MCP Server
  slug: cryptocoinstat-mcp-server
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: 'Who’s who: firms behind labelled addresses, exchanges’ reserves and flows, and whose an address is.'
  name: CryptoCoinStat Addresses API
  slug: cryptocoinstat-io-addresses-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: Sectors, chains, venues and backers.
  name: CryptoCoinStat Categories API
  slug: cryptocoinstat-io-categories-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: Whether an address is a token’s own contract or a copy.
  name: CryptoCoinStat Contracts API
  slug: cryptocoinstat-io-contracts-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: 'Exchanges summed across the top 1000: reported volume, what their books carry, trade tests.'
  name: CryptoCoinStat Exchanges API
  slug: cryptocoinstat-io-exchanges-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: The compact index, most searched, newly listed, most looked at, and currency rates.
  name: CryptoCoinStat Lists API
  slug: cryptocoinstat-io-lists-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: Market-wide gauges.
  name: CryptoCoinStat Market API
  slug: cryptocoinstat-io-market-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: On-chain changes, sized against the token’s market.
  name: CryptoCoinStat Signals API
  slug: cryptocoinstat-io-signals-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: Every token both market lists carry, one token’s full record and its history.
  name: CryptoCoinStat Tokens API
  slug: cryptocoinstat-io-tokens-api
- baseURL: https://cryptocoinstat.io/api/v1
  baseurl_source: declared
  description: The tokens the key’s account watches.
  name: CryptoCoinStat Watchlist API
  slug: cryptocoinstat-io-watchlist-api
artifact_total: 28
asyncapis:
- description: ''
  name: Cryptocoinstat Io Webhooks
  slug: cryptocoinstat-io-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/cryptocoinstat-io/agentic-access/cryptocoinstat-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cryptocoinstat-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/cryptocoinstat-io/rate-limits/cryptocoinstat-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cryptocoinstat-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cryptocoinstat-io/plans/cryptocoinstat-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cryptocoinstat-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/rules/cryptocoinstat-io-rules.yml
  title: ''
  type: Spectral
  url: rules/cryptocoinstat-io-rules.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/json-ld/cryptocoinstat-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cryptocoinstat-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/vocabulary/cryptocoinstat-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cryptocoinstat-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cryptocoinstat-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/asyncapi/cryptocoinstat-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cryptocoinstat-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/data-model/cryptocoinstat-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cryptocoinstat-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/cryptocoinstat-io/changelog/cryptocoinstat-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cryptocoinstat-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/conventions/cryptocoinstat-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cryptocoinstat-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/conventions/cryptocoinstat-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cryptocoinstat-io-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://cryptocoinstat.io/en/developers#changelog
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/lifecycle/cryptocoinstat-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cryptocoinstat-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/errors/cryptocoinstat-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cryptocoinstat-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cryptocoinstat-io/conformance/cryptocoinstat-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cryptocoinstat-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cryptocoinstat-io/llms/cryptocoinstat-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cryptocoinstat-io-llms.txt
- group: build
  href: https://artifacts.apis.io/cryptocoinstat-io/mcp/cryptocoinstat-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/cryptocoinstat-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cryptocoinstat-io/well-known/cryptocoinstat-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cryptocoinstat-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cryptocoinstat-io/hosts/cryptocoinstat-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cryptocoinstat-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cryptocoinstat-io/integrations/cryptocoinstat-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cryptocoinstat-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cryptocoinstat-io/vendors/cryptocoinstat-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cryptocoinstat-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cryptocoinstat-io/authentication/cryptocoinstat-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cryptocoinstat-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cryptocoinstat-io/security/cryptocoinstat-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cryptocoinstat-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cryptocoinstat.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cryptocoinstat.io/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://cryptocoinstat.io/en/agents
- group: operate
  title: ''
  type: ChangeLog
  url: https://cryptocoinstat.io/en/developers#changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cryptocoinstat.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cryptocoinstat.io/en/privacy
- group: start
  title: ''
  type: Login
  url: https://cryptocoinstat.io/en/account
- group: operate
  title: ''
  type: Support
  url: https://cryptocoinstat.io/en/corrections
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://cryptocoinstat.io/en/privacy
created: '2026-12-24'
description: 'CryptoCoinStat checks what can be verified about crypto tokens: whether a project''s code is moving, whether it earns fees, where CoinGecko and CoinMarketCap disagree, real versus paper market cap, contract owner powers, holders, unlocks, leverage, and which copies of a token on other chains are fakes. It publishes a keyed JSON data API described by an OpenAPI 3.1 document, a public remote MCP server for AI agents, llms.txt and markdown versions of its pages. Every figure carries its source and read time, and it gives no buy or sell opinions.'
image: https://cryptocoinstat.io/og/en/brand.png
json_schemas:
- name: ListEntitiesResponse
  property_count: 2
  slug: cryptocoinstat-io-list-entities-response
- name: ListExchangesResponse
  property_count: 2
  slug: cryptocoinstat-io-list-exchanges-response
- name: ListSignalsResponse
  property_count: 2
  slug: cryptocoinstat-io-list-signals-response
- name: PopularTokensResponse
  property_count: 2
  slug: cryptocoinstat-io-popular-tokens-response
- name: TokenIndexResponse
  property_count: 2
  slug: cryptocoinstat-io-token-index-response
- name: TrendingTokensResponse
  property_count: 2
  slug: cryptocoinstat-io-trending-tokens-response
jsonld:
- class_count: 120
  name: Cryptocoinstat Io Context
  property_count: 289
  slug: cryptocoinstat-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at cryptocoinstat.io over streamable HTTP; 14 tools listed.
  name: CryptoCoinStat MCP server
  slug: cryptocoinstat
modified: '2026-12-24'
name: CryptoCoinStat
nav: Providers
network: true
overview: 'CryptoCoinStat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Addresses API, Categories API, Contracts API, and 7 more. Tagged areas include Company, Cryptocurrency, Market Data, Blockchain, and On-Chain Analytics.


  The CryptoCoinStat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CryptoCoinStat''s developer surface includes changelog, authentication, documentation, support, and 29 more developer resources.'
plans:
- name: CryptoCoinStat Plans Pricing
  plan_count: 1
  slug: cryptocoinstat-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: CryptoCoinStat Rate Limits
  slug: cryptocoinstat-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: CryptoCoinStat API Rules
  rule_count: 68
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 7
  slug: cryptocoinstat-io-rules
score:
  band: strong
  composite: 55.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 20.6
      score: 28.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.47
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 84.6
    developer_ergonomics: 36.6
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CryptoCoinStat Authentication
  slug: cryptocoinstat-io-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CryptoCoinStat Domain Security
  slug: cryptocoinstat-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: address-attribution
  slug: cryptocoinstat-io-address-attribution
  url: https://artifacts.apis.io/cryptocoinstat-io/skills/cryptocoinstat-io-address-attribution.md
- name: token-due-diligence
  slug: cryptocoinstat-io-token-due-diligence
  url: https://artifacts.apis.io/cryptocoinstat-io/skills/cryptocoinstat-io-token-due-diligence.md
- name: watchlist-signals
  slug: cryptocoinstat-io-watchlist-signals
  url: https://artifacts.apis.io/cryptocoinstat-io/skills/cryptocoinstat-io-watchlist-signals.md
slug: cryptocoinstat-io
tags:
- Company
- Cryptocurrency
- Market Data
- Blockchain
- On-Chain Analytics
- MCP
- Tokens
website: https://cryptocoinstat.io/
---
