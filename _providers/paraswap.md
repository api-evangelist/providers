---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: ParaSwap Agentic Access
  operation_count: 4
  slug: paraswap-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- description: The Velora Delta API is an intent-based protocol that enables gas-less token swaps where multiple agents compete to execute trades on behalf of users. Users sign a Delta Order (EIP-712 off-chain signa
  name: ParaSwap Delta API
  slug: paraswap-delta-api
- description: 'The AugustusRFQ API enables market makers to integrate with ParaSwap''s on-chain limit order and Request-for-Quote system, supporting fungible token (ERC-20) and NFT trading. Market makers implement a '
  name: ParaSwap AugustusRFQ API
  slug: paraswap-augustusrfq-api
- description: ParaSwap exposes TheGraph subgraphs for historical swap data and limit order/RFQ activity across multiple networks. Augustus v5 subgraphs cover standard DEX swaps on Ethereum, Arbitrum, Avalanche, Bas
  name: ParaSwap Subgraphs (GraphQL)
  slug: paraswap-subgraphs
- baseURL: https://api.paraswap.io
  baseurl_source: declared
  description: Get swap path and pricing.
  name: ParaSwap Prices API
  slug: paraswap-prices-api
- baseURL: https://api.paraswap.io
  baseurl_source: declared
  description: 'Retrieves the curated list of tokens supported across all ParaSwap-integrated networks. Returns token metadata including symbol, contract address, decimals, and icon image URL. Supports all 12 active '
  name: ParaSwap Tokens API
  slug: paraswap-tokens-api
- baseURL: https://api.paraswap.io
  baseurl_source: declared
  description: Build parameters for a transaction
  name: ParaSwap Transactions API
  slug: paraswap-transactions-api
artifact_total: 24
collections:
- collection_type: open
  name: ParaSwap Market API v5 prices API
  slug: open-paraswap-prices-api
- collection_type: open
  name: ParaSwap Market API v5 prices tokens API
  slug: open-paraswap-tokens-api
- collection_type: open
  name: ParaSwap Market API v5 prices transactions API
  slug: open-paraswap-transactions-api
common:
- group: design
  href: https://artifacts.apis.io/paraswap/rules/paraswap-rules.yml
  title: ''
  type: Spectral
  url: rules/paraswap-rules.yml
- group: design
  href: https://artifacts.apis.io/paraswap/rules/paraswap-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paraswap-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paraswap/json-ld/paraswap-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paraswap-context.jsonld
- group: design
  href: https://artifacts.apis.io/paraswap/vocabulary/paraswap-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paraswap-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paraswap/data-model/paraswap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paraswap-data-model.yml
- group: design
  href: https://artifacts.apis.io/paraswap/errors/paraswap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paraswap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paraswap/conformance/paraswap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paraswap-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paraswap/llms/paraswap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paraswap-llms.txt
- group: other
  href: https://artifacts.apis.io/paraswap/a2a/paraswap-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/paraswap-a2a.yml
- group: agent
  href: https://artifacts.apis.io/paraswap/mcp/paraswap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paraswap-mcp.yml
- group: auth
  href: https://artifacts.apis.io/paraswap/well-known/paraswap-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/paraswap-help-security.txt
- group: agent
  href: https://artifacts.apis.io/paraswap/well-known/paraswap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paraswap-well-known.yml
- group: other
  href: https://artifacts.apis.io/paraswap/hosts/paraswap-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paraswap-hosts.yml
- group: other
  href: https://artifacts.apis.io/paraswap/vendors/paraswap-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paraswap-vendors.yml
- group: build
  href: https://artifacts.apis.io/paraswap/packages/paraswap-packages.yml
  title: ''
  type: Packages
  url: packages/paraswap-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.velora.xyz/terms/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.velora.xyz/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.velora.xyz/terms/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://www.velora.xyz/docs/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://www.velora.xyz/docs/overview/quickstart
- group: agent
  href: https://artifacts.apis.io/paraswap/agentic-access/paraswap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paraswap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paraswap/security/paraswap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paraswap-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.velora.xyz/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.velora.xyz/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VeloraDEX
- group: build
  title: ''
  type: SDKs
  url: https://github.com/VeloraDEX/sdk
- group: build
  title: ''
  type: npm Package
  url: https://www.npmjs.com/package/@paraswap/sdk
- group: auth
  title: ''
  type: Security Audits
  url: https://developers.velora.xyz/security
- group: other
  title: ''
  type: Subgraphs
  url: https://developers.velora.xyz/subgraphs
- group: company
  title: ''
  type: Blog
  url: https://velora.xyz/blog
- group: other
  title: ''
  type: App
  url: https://app.velora.xyz/
created: '2026-06-14'
description: ParaSwap (now Velora) is a DEX aggregator that enables dApps and traders to get the best swap rates by aggregating liquidity across 170+ DEXes and liquidity pools on 12 EVM-compatible chains. The platform offers two core APIs — the Market API for optimal route discovery and transaction building, and the Delta API for intent-based, gas-less swaps with MEV protection — plus an AugustusRFQ API for market makers to provide on-chain limit orders and peer-to-peer trading.
examples:
- key_count: 3
  name: Build Transaction
  slug: build-transaction
- key_count: 3
  name: Get Prices Eth Usdc
  slug: get-prices-eth-usdc
- key_count: 3
  name: Get Tokens
  slug: get-tokens
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
graphqls:
- description: ParaSwap (now Velora) exposes historical on-chain data through The Graph protocol subgraphs. The Augustus v5 subgraph tracks all token swaps executed through the ParaSwap Augustus smart contract acros
  name: ParaSwap GraphQL API
  slug: paraswap-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paraswap.png
json_schemas:
- name: ParaSwap PriceRoute
  property_count: 22
  slug: price-route
- name: ParaSwap Token
  property_count: 9
  slug: token
jsonld:
- class_count: 16
  name: Paraswap Context
  property_count: 53
  slug: paraswap-context
layout: provider
mcp_servers:
- description: Remote MCP server at ai.velora.xyz over HTTP; 18 tools listed.
  name: ParaSwap MCP Server
  slug: paraswap
modified: '2026-06-14'
name: ParaSwap
nav: Providers
network: true
overview: 'ParaSwap publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Prices API, Tokens API, Transactions API, and 3 more. Tagged areas include DeFi, DEX Aggregator, Token Swaps, Blockchain, and EVM.


  The ParaSwap catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  ParaSwap''s developer surface includes support, API reference, getting-started guide, engineering blog, and 27 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 23
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: ParaSwap — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: paraswap-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: ParaSwap API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: paraswap-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 51.2
    discoverability: 85.0
    operational_transparency: 14.3
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paraswap/paraswap-2026-06-20T191402.png
security:
- kind: domain-security
  name: ParaSwap Domain Security
  slug: paraswap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paraswap
tags:
- DeFi
- DEX Aggregator
- Token Swaps
- Blockchain
- EVM
- Cryptocurrency
- Liquidity
- Smart Contracts
website: https://www.velora.xyz/
---
