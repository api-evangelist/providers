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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: 1inch Agentic Access
  operation_count: 15
  slug: one-inch-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 3
apis:
- description: Quote and swap endpoints supporting classic aggregation, Fusion intent-based swaps, and cross-chain (Fusion+).
  name: 1inch Swap API
  slug: swap-api
- description: Limit-order placement, query, fill, and cancellation endpoints.
  name: 1inch Orderbook API
  slug: orderbook-api
- description: Wallet balance lookup across supported EVM chains.
  name: 1inch Balance API
  slug: balance-api
- description: On-chain spot price feeds for tokens across supported EVM chains.
  name: 1inch Spot Price API
  slug: spot-price-api
- description: Token metadata and discovery endpoints.
  name: 1inch Token API
  slug: token-api
- description: Portfolio composition, P&L, and historical valuation across supported networks.
  name: 1inch Portfolio API
  slug: portfolio-api
- description: Gas price estimates for EIP-1559 across supported EVM chains.
  name: 1inch Gas Price API
  slug: gas-price-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Balance API from 1inch — 1 operation(s) for balance.
  name: 1inch Balance API
  slug: one-inch-balance-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Orderbook API from 1inch — 2 operation(s) for orderbook.
  name: 1inch Orderbook API
  slug: one-inch-orderbook-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Portfolio API from 1inch — 1 operation(s) for portfolio.
  name: 1inch Portfolio API
  slug: one-inch-portfolio-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The SpotPrice API from 1inch — 1 operation(s) for spotprice.
  name: 1inch SpotPrice API
  slug: one-inch-spotprice-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Swap API from 1inch — 8 operation(s) for swap.
  name: 1inch Swap API
  slug: one-inch-swap-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Token API from 1inch — 1 operation(s) for token.
  name: 1inch Token API
  slug: one-inch-token-api
- baseURL: https://api.1inch.dev
  baseurl_source: declared
  description: The Gas Price API from 1inch, for gas price.
  name: 1inch Gas Price API
  slug: one-inch-gas-price-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Approve API from 1inch, for approve.
  name: 1inch Approve API
  slug: one-inch-approve-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Info API from 1inch, for info.
  name: 1inch Info API
  slug: one-inch-info-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The Limit Order V3 API from 1inch, for limit order v3.
  name: 1inch Limit Order V3 API
  slug: one-inch-limit-order-v3-api
- baseURL: https://api.1inch.dev/swap/v6.0
  baseurl_source: declared
  description: The tokens API from 1inch, for tokens.
  name: 1inch Tokens API
  slug: one-inch-tokens-api
artifact_total: 49
collections:
- collection_type: open
  name: 1inch Developer Portal APIs Balance API
  slug: open-one-inch-balance-api
- collection_type: open
  name: 1inch Developer Portal APIs Balance GasPrice API
  slug: open-one-inch-gasprice-api
- collection_type: open
  name: 1inch Developer Portal APIs Balance Orderbook API
  slug: open-one-inch-orderbook-api
- collection_type: open
  name: 1inch Developer Portal APIs Balance Portfolio API
  slug: open-one-inch-portfolio-api
- collection_type: open
  name: 1inch Developer Portal APIs Balance SpotPrice API
  slug: open-one-inch-spotprice-api
- collection_type: open
  name: 1inch Developer Portal APIs Balance Swap API
  slug: open-one-inch-swap-api
- collection_type: open
  name: 1inch Developer Portal APIs Balance Token API
  slug: open-one-inch-token-api
- collection_type: open
  name: 1inch Developer Portal APIs
  slug: open-one-inch
common:
- group: agent
  href: https://artifacts.apis.io/one-inch/mcp/one-inch-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/one-inch-mcp.yml
- group: design
  href: https://artifacts.apis.io/one-inch/json-ld/one-inch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/one-inch-context.jsonld
- group: operate
  href: https://artifacts.apis.io/one-inch/changelog/one-inch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/one-inch-changelog.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.1inch.com/portal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://business.1inch.com/portal/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://business.1inch.com/portal/login
- group: design
  href: https://artifacts.apis.io/one-inch/data-model/one-inch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/one-inch-data-model.yml
- group: design
  href: https://artifacts.apis.io/one-inch/rules/one-inch-rules.yml
  title: ''
  type: Spectral
  url: rules/one-inch-rules.yml
- group: design
  href: https://artifacts.apis.io/one-inch/vocabulary/one-inch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/one-inch-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.degensoft.com/
- group: design
  href: https://artifacts.apis.io/one-inch/errors/one-inch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/one-inch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/one-inch/conformance/one-inch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/one-inch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/one-inch/llms/one-inch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/one-inch-llms.txt
- group: other
  href: https://artifacts.apis.io/one-inch/a2a/one-inch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/one-inch-a2a.yml
- group: auth
  href: https://artifacts.apis.io/one-inch/well-known/one-inch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/one-inch-security.txt
- group: auth
  href: https://artifacts.apis.io/one-inch/well-known/one-inch-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/one-inch-help-security.txt
- group: agent
  href: https://artifacts.apis.io/one-inch/well-known/one-inch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/one-inch-well-known.yml
- group: other
  href: https://artifacts.apis.io/one-inch/hosts/one-inch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/one-inch-hosts.yml
- group: build
  href: https://artifacts.apis.io/one-inch/integrations/one-inch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/one-inch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/one-inch/vendors/one-inch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/one-inch-vendors.yml
- group: build
  href: https://artifacts.apis.io/one-inch/packages/one-inch-packages.yml
  title: ''
  type: SDKs
  url: packages/one-inch-packages.yml
- group: build
  href: https://artifacts.apis.io/one-inch/packages/one-inch-packages.yml
  title: ''
  type: Packages
  url: packages/one-inch-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://help.1inch.com/en/
- group: auth
  title: ''
  type: Security
  url: https://1inch.com/security
- group: start
  title: ''
  type: GettingStarted
  url: https://business.1inch.com/whats-new/simpler-onboarding
- group: auth
  href: https://artifacts.apis.io/one-inch/security/one-inch-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/one-inch-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/one-inch/security/one-inch-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/one-inch-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://1inch.com/blog
- group: company
  title: ''
  type: Website
  url: https://www.1inch.com/
- group: agent
  href: https://artifacts.apis.io/one-inch/agentic-access/one-inch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/one-inch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/one-inch/security/one-inch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/one-inch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/one-inch/authentication/one-inch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/one-inch-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://business.1inch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://business.1inch.com/portal/documentation/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://business.1inch.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/1inch
- group: commercial
  href: https://artifacts.apis.io/one-inch/plans/one-inch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/one-inch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/one-inch/rate-limits/one-inch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/one-inch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/one-inch/finops/one-inch-finops.yml
  title: ''
  type: FinOps
  url: finops/one-inch-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://1inch.com/llms.txt
created: '2026-05-08'
description: 1inch is the leading DEX aggregator. The 1inch Developer Portal exposes 13+ APIs covering Swap (classic, Fusion intent, cross-chain), Orderbook, Balance, Spot Price, Token, Token Details, Portfolio, Gas Price, NFT, Traces, History, Transaction Gateway, Web3 RPC, Charts, and Domains. APIs serve 12+ EVM chains. Authentication via Authorization Bearer header.
finops:
- has_sources: true
  method: generated
  name: 1inch Finops
  primary_unit: ''
  service_category: DeFi Infrastructure
  slug: one-inch-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/one-inch.png
json_schemas:
- name: ApproveCallDataResponse
  property_count: 4
  slug: one-inch-approve-call-data-response
- name: LimitOrderV3Request
  property_count: 3
  slug: one-inch-limit-order-v3-request
- name: ProtocolsResponse
  property_count: 1
  slug: one-inch-protocols-response
- name: ProviderTokenDto
  property_count: 11
  slug: one-inch-provider-token-dto
- name: QuoteResponse
  property_count: 5
  slug: one-inch-quote-response
- name: SpenderResponse
  property_count: 1
  slug: one-inch-spender-response
- name: SwapResponse
  property_count: 5
  slug: one-inch-swap-response
- name: TokenDto
  property_count: 11
  slug: one-inch-token-dto
- name: TokenInfoDto
  property_count: 8
  slug: one-inch-token-info-dto
- name: TokenInfo
  property_count: 9
  slug: one-inch-token-info
- name: TokenListResponseDto
  property_count: 8
  slug: one-inch-token-list-response-dto
jsonld:
- class_count: 25
  name: One Inch Context
  property_count: 64
  slug: one-inch-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.1inch.com over HTTP; 11 tools listed.
  name: 1inch MCP Server
  slug: 1inch-business
modified: '2026-10-06'
name: 1inch
nav: Providers
network: true
overview: '1inch publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Balance API, Orderbook API, Portfolio API, and 15 more. Tagged areas include Web3, DeFi, Decentralized Exchange, Aggregator, and Swap.


  The 1inch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  1inch''s developer surface includes changelog, support, getting-started guide, engineering blog, authentication, developer portal, documentation, and 33 more developer resources.'
plans:
- name: 1inch Plans Pricing
  plan_count: 4
  slug: one-inch-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 4
  name: 1inch Rate Limits
  slug: one-inch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: 1inch API Rules
  rule_count: 40
  severity_counts:
    error: 28
    hint: 0
    info: 3
    warn: 9
  slug: one-inch-rules
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.91
      facet: regulatory
      mean: 20.6
      score: 40.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.39
  coverage:
    artifact_dirs: 32
    catalog_earned: 71.8
    catalog_earned_first_party: 0.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 63.0
    developer_ergonomics: 55.8
    discoverability: 90.0
    operational_transparency: 35.7
  previous_composite: 56.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 63.6
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 40.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/one-inch/one-inch-2026-06-20T190708.png
security:
- kind: authentication
  name: 1inch Authentication
  slug: one-inch-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: 1inch Domain Security
  slug: one-inch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: 1inch Vulnerability Disclosure
  slug: one-inch-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: 1inch Trust Center
  slug: one-inch-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 1
skills:
- name: one-inch-orderbook-submit-and-list
  slug: one-inch-orderbook-submit-and-list
  url: https://artifacts.apis.io/one-inch/skills/one-inch-orderbook-submit-and-list.md
slug: one-inch
tags:
- Web3
- DeFi
- Decentralized Exchange
- Aggregator
- Swap
- Multi-Chain
- Limit Orders
- Fusion
- Cross-Chain
website: https://www.1inch.com/
---
