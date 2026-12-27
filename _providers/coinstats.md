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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: CoinStats Agentic Access
  operation_count: 111
  slug: coinstats-agentic-access
  summary_line: 111 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.coinstats.app
  baseurl_source: declared
  description: REST API for crypto prices and market data, wallet balances on 120+ blockchains, wallet transactions, DeFi positions and portfolio data, plus exchange connections, NFTs, news, insights, prediction mar
  name: CoinStats Public API
  slug: coinstats-api
- description: Hosted remote MCP server (Streamable HTTP, OAuth 2.1 with Dynamic Client Registration) giving AI agents CoinStats coin prices, wallets, exchanges, DeFi positions, news and portfolio tools.
  name: CoinStats MCP Server
  slug: coinstats-mcp
artifact_total: 19
common:
- group: auth
  href: https://artifacts.apis.io/coinstats/well-known/coinstats-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinstats-help-security.txt
- group: agent
  href: https://artifacts.apis.io/coinstats/agentic-access/coinstats-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinstats-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/coinstats/rate-limits/coinstats-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coinstats-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coinstats/json-ld/coinstats-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/coinstats-context.jsonld
- group: agent
  href: https://artifacts.apis.io/coinstats/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/coinstats/data-model/coinstats-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinstats-data-model.yml
- group: build
  href: https://artifacts.apis.io/coinstats/cli/coinstats-cli.yml
  title: ''
  type: CLI
  url: cli/coinstats-cli.yml
- group: operate
  href: https://artifacts.apis.io/coinstats/changelog/coinstats-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coinstats-changelog.yml
- group: design
  href: https://artifacts.apis.io/coinstats/conventions/coinstats-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinstats-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://health.coinstats.app
- group: design
  href: https://artifacts.apis.io/coinstats/lifecycle/coinstats-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinstats-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinstats/errors/coinstats-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinstats-problem-types.yml
- group: build
  href: https://artifacts.apis.io/coinstats/mcp/coinstats-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coinstats-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/coinstats/authentication/coinstats-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinstats-authentication.yml
- group: design
  href: https://artifacts.apis.io/coinstats/rules/coinstats-rules.yml
  title: ''
  type: Spectral
  url: rules/coinstats-rules.yml
- group: design
  href: https://artifacts.apis.io/coinstats/vocabulary/coinstats-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/coinstats-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/coinstats/conformance/coinstats-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinstats-conformance.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://coinstats.app/api
- group: commercial
  href: https://artifacts.apis.io/coinstats/plans/coinstats-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coinstats-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/coinstats/llms/coinstats-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinstats-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinstats/well-known/coinstats-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinstats-well-known.yml
- group: other
  href: https://artifacts.apis.io/coinstats/hosts/coinstats-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coinstats-hosts.yml
- group: build
  href: https://artifacts.apis.io/coinstats/integrations/coinstats-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coinstats-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coinstats/vendors/coinstats-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coinstats-vendors.yml
- group: build
  href: https://artifacts.apis.io/coinstats/packages/coinstats-packages.yml
  title: ''
  type: SDKs
  url: packages/coinstats-packages.yml
- group: build
  href: https://artifacts.apis.io/coinstats/packages/coinstats-packages.yml
  title: ''
  type: Packages
  url: packages/coinstats-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://coinstats.app/connect/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openapi.coinstats.app/terms
- group: operate
  title: ''
  type: Support
  url: https://help.coinstats.app/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinstats.app/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://coinstats.app/news/
- group: start
  title: ''
  type: GettingStarted
  url: http://help.coinstats.app/en/collections/763377-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://coinstats.app/api-docs
- group: auth
  href: https://artifacts.apis.io/coinstats/security/coinstats-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinstats-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coinstats.app
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://coinstats.app/blog/feed/
- group: docs
  title: ''
  type: APIReference
  url: https://coinstats.app/api-docs/api-reference/openapi.json
- group: operate
  title: ''
  type: ChangeLog
  url: https://coinstats.app/api-docs/changelog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://openapi.coinstats.app
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/5734027/RzZ6Hzr3?version=latest
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.coinstats.app/en/
created: '2026-05-28'
description: CoinStats is a crypto portfolio tracker whose CoinStats Public API is a REST API for crypto prices and market data, wallet balances on 120+ blockchains, wallet transactions, DeFi positions and portfolio data, plus exchange connections, NFTs, news, prediction markets and real-world-asset data. Requests authenticate with an API key in the X-API-KEY header (or an OAuth 2.1 bearer token), usage is metered in credits across Free to Enterprise plans, and a hosted remote MCP server at mcp.coinstats.app exposes the same data to AI agents over OAuth.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/coinstats.png
json_schemas:
- name: CoinListResponseItemDto
  property_count: 33
  slug: coinstats-coin-list-response-item-dto
- name: NewsFeedResponseItemDto
  property_count: 17
  slug: coinstats-news-feed-response-item-dto
- name: NftAssetItemResponseDto
  property_count: 16
  slug: coinstats-nft-asset-item-response-dto
- name: NftCollectionItemResponseDto
  property_count: 58
  slug: coinstats-nft-collection-item-response-dto
- name: WalletBalanceResponseCoinDto
  property_count: 14
  slug: coinstats-wallet-balance-response-coin-dto
- name: WalletTransactionsResponseDto
  property_count: 3
  slug: coinstats-wallet-transactions-response-dto
jsonld:
- class_count: 120
  name: Coinstats Context
  property_count: 324
  slug: coinstats-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.coinstats.app requiring OAuth; 40 tools listed.
  name: CoinStats MCP Server
  slug: coinstats-mcp-server
modified: '2026-12-19'
name: CoinStats
nav: Providers
network: true
overview: 'CoinStats publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API, and 1 more. Tagged areas include Cryptocurrency, Public APIs, Crypto Tracker, DeFi, and NFT.


  The CoinStats catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CoinStats'' developer surface includes CLI, changelog, authentication, pricing, support, getting-started guide, documentation, and 35 more developer resources.'
plans:
- name: CoinStats Plans Pricing
  plan_count: 5
  slug: coinstats-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 9
  name: CoinStats Rate Limits
  slug: coinstats-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: CoinStats API Rules
  rule_count: 64
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 11
  slug: coinstats-rules
score:
  band: strong
  composite: 65.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 19.5
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.44
  coverage:
    artifact_dirs: 31
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 78.5
    discoverability: 86.7
    operational_transparency: 66.7
  previous_composite: 65.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coinstats/coinstats-2026-06-20T174742.png
security:
- kind: authentication
  name: CoinStats Authentication
  slug: coinstats-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: CoinStats Domain Security
  slug: coinstats-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: CoinStats Vulnerability Disclosure
  slug: coinstats-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
skill_count: 2
skills:
- name: coinstats-market-data
  slug: coinstats-market-data
  url: https://artifacts.apis.io/coinstats/skills/coinstats-market-data.md
- name: coinstats-wallet-balances
  slug: coinstats-wallet-balances
  url: https://artifacts.apis.io/coinstats/skills/coinstats-wallet-balances.md
slug: coinstats
tags:
- Cryptocurrency
- Public APIs
- Crypto Tracker
- DeFi
- NFT
- Exchange Integration
- Market Data
- Wallets
- MCP
website: https://coinstats.app
---
