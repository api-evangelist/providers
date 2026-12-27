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
  dimensions:
    agent_card: false
    agent_skills: false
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
    idempotency: false
    markdown_negotiation: na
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
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Uniblock Agentic Access
  operation_count: 27
  slug: uniblock-agentic-access
  summary_line: 27 operations · 3 acting
api_count: 2
apis:
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  description: The Uniblock JSON-RPC API provides a single endpoint for standard JSON-RPC calls across hundreds of blockchain networks. Rather than managing individual node provider connections for each chain, devel
  name: Uniblock JSON-RPC API
  slug: json-rpc-api
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  description: Pass-through endpoints that proxy requests directly to upstream blockchain data providers such as Alchemy, SimpleHash, TonAPI, Moralis, Covalent, Helius, Solscan, and others.
  name: Uniblock Direct Pass-Through API
  slug: uniblock-direct-pass-through-api
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for real-time and historical market data including token prices, market capitalization, trading volume, trending tokens, and charting data from multiple exchanges.
  name: Uniblock Market Data API
  slug: uniblock-market-data-api
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  description: Endpoints for scanning blockchain networks for transactions, transfers, native supply, and block-level data similar to block explorers.
  name: Uniblock Scan API
  slug: uniblock-scan-api
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  description: Endpoints for retrieving fungible token data including metadata, balances, prices, transfers, and allowances across multiple blockchain networks.
  name: Uniblock Tokens API
  slug: uniblock-tokens-api
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  description: Endpoints for looking up transaction data by address or transaction hash, including detailed transaction information.
  name: Uniblock Transactions API
  slug: uniblock-transactions-api
- baseURL: https://api.uniblock.dev
  baseurl_source: declared
  description: Endpoints for retrieving non-fungible token data including balances, metadata, transfers, and collection information.
  name: Uniblock NF Ts API
  slug: uniblock-nfts-api
artifact_total: 33
asyncapis:
- description: Uniblock webhooks enable real-time notifications for blockchain events without the need to poll endpoints. By configuring webhooks through the Uniblock dashboard or API, developers can receive HTTP ca
  name: Uniblock Webhook Events
  slug: uniblock-webhooks-asyncapi
collections:
- collection_type: open
  name: Uniblock Direct API
  slug: open-uniblock-direct-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through API
  slug: open-uniblock-direct-pass-through-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through JSON-RPC API
  slug: open-uniblock-json-rpc-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through Market Data API
  slug: open-uniblock-market-data-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through NFTs API
  slug: open-uniblock-nfts-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through Scan API
  slug: open-uniblock-scan-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through Tokens API
  slug: open-uniblock-tokens-api
- collection_type: open
  name: Uniblock Direct Direct Pass-Through Transactions API
  slug: open-uniblock-transactions-api
- collection_type: open
  name: Uniblock Unified API
  slug: open-uniblock-unified-api
common:
- group: commercial
  href: https://artifacts.apis.io/uniblock/plans/uniblock-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/uniblock-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/uniblock/rate-limits/uniblock-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uniblock-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/uniblock/finops/uniblock-finops.yml
  title: ''
  type: FinOps
  url: finops/uniblock-finops.yml
- group: agent
  href: https://artifacts.apis.io/uniblock/agentic-access/uniblock-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uniblock-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uniblock/security/uniblock-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uniblock-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/uniblock/authentication/uniblock-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uniblock-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/uniblock-dapp
- group: design
  href: https://artifacts.apis.io/uniblock/json-ld/uniblock-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uniblock-context.jsonld
- group: docs
  href: https://artifacts.apis.io/uniblock/json-schema/uniblock-token-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/uniblock-token-schema.json
- group: docs
  href: https://artifacts.apis.io/uniblock/json-schema/uniblock-nft-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/uniblock-nft-schema.json
- group: docs
  href: https://artifacts.apis.io/uniblock/json-schema/uniblock-transaction-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/uniblock-transaction-schema.json
- group: docs
  href: https://artifacts.apis.io/uniblock/json-schema/uniblock-webhook-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/uniblock-webhook-event-schema.json
- group: company
  title: ''
  type: Website
  url: https://uniblock.dev/
- group: start
  title: ''
  type: Portal
  url: https://docs.uniblock.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.uniblock.dev/docs/welcome-to-uniblock
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.uniblock.dev/docs/uniblock-quickstart-guide
- group: company
  title: ''
  type: Blog
  url: https://www.uniblock.dev/blog
- group: other
  title: ''
  type: Features
  url: https://www.uniblock.dev/features
- group: build
  title: ''
  type: Integrations
  url: https://www.uniblock.dev/integrations
- group: other
  title: ''
  type: Chains
  url: https://www.uniblock.dev/chains
- group: start
  title: ''
  type: Login
  url: https://app.uniblock.dev/
- group: design
  href: https://artifacts.apis.io/uniblock/rules/uniblock-rules.yml
  title: ''
  type: SpectralRules
  url: rules/uniblock-rules.yml
- group: design
  href: https://artifacts.apis.io/uniblock/vocabulary/uniblock-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uniblock-vocabulary.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.uniblock.dev/llms.txt
created: '2025-02-08'
description: Uniblock is a Web3 infrastructure platform that provides a standardized API aggregating data from hundreds of DEXs and cross-chain bridges, abstracting the complexity of multi-chain development into a single endpoint. The platform completed $5.2 million in financing with $7.5 million in total funding.
examples:
- key_count: 3
  name: Uniblock Get Token Metadata Example
  slug: uniblock-get-token-metadata-example
finops:
- has_sources: true
  method: generated
  name: Uniblock Finops
  primary_unit: ''
  service_category: Web3 Infrastructure
  slug: uniblock-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/uniblock.png
json_schemas:
- name: Uniblock NFT
  property_count: 9
  slug: uniblock-nft
- name: Uniblock Token
  property_count: 7
  slug: uniblock-token
- name: Uniblock Transaction
  property_count: 12
  slug: uniblock-transaction
- name: Uniblock Webhook Event
  property_count: 2
  slug: uniblock-webhook-event
json_structures:
- name: Uniblock Token Structure
  property_count: 0
  slug: uniblock-token-structure
jsonld:
- class_count: 0
  name: Uniblock Context
  property_count: 7
  slug: uniblock-context
layout: provider
modified: '2026-05-19'
name: Uniblock
nav: Providers
network: true
overview: 'Uniblock publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including JSON-RPC API, Direct Pass-Through API, Market Data API, and 4 more. Tagged areas include Blockchain and Web3.


  The Uniblock catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Uniblock''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, and 19 more developer resources.'
plans:
- name: Uniblock Plans Pricing
  plan_count: 5
  slug: uniblock-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Uniblock Rate Limits
  slug: uniblock-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Uniblock — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: uniblock-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Uniblock — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: uniblock-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Uniblock API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 4
  slug: uniblock-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.43
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.0
    catalog_earned_first_party: 0.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 67.4
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 7.1
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uniblock/uniblock-2026-06-20T200030.png
security:
- kind: authentication
  name: Uniblock Authentication
  slug: uniblock-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Uniblock Domain Security
  slug: uniblock-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: uniblock
tags:
- Blockchain
- Web3
website: https://uniblock.dev/
---
