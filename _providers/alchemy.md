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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Alchemy Agentic Access
  operation_count: 23
  slug: alchemy-agentic-access
  summary_line: 23 operations · 5 acting
api_count: 1
apis:
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Multi-chain JSON-RPC over HTTPS and WebSockets covering standard eth_*, solana, and other chain methods, plus Alchemy-enhanced subscriptions (alchemy_minedTransactions, alchemy_pendingTransactions).
  name: Alchemy Node API (JSON-RPC)
  slug: node-rpc
- description: REST endpoints for NFT ownership, metadata, floor price, sales, contract metadata, and transfers across EVM chains and Solana.
  name: Alchemy NFT API
  slug: nft-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: REST endpoints for paginated address-level transfer history (external, internal, ERC-20, ERC-721, ERC-1155).
  name: Alchemy Transfers API
  phrasing_intents:
  - id: getAssetTransfers
    intent: Get asset transfers
    question: How do I pull ETH, ERC-20, ERC-721 and ERC-1155 transfers from a wallet?
  phrasing_ops: 1
  slug: transfers-api
- description: REST endpoints aggregating multi-chain wallet balances, NFTs, and tokens in a single call.
  name: Alchemy Portfolio API
  slug: portfolio-api
- description: REST endpoints for token spot and historical pricing.
  name: Alchemy Prices API
  slug: prices-api
- description: REST API for managing webhook subscriptions (mined / dropped transactions, address activity, NFT activity, custom).
  name: Alchemy Webhooks (Notify)
  slug: webhooks-notify
- description: JSON-RPC bundler endpoints for ERC-4337 user operations (eth_sendUserOperation, eth_estimateUserOperationGas, alchemy_*).
  name: Alchemy Bundler API (ERC-4337)
  slug: bundler
- description: REST/JSON-RPC API for simulating transactions and asset changes before broadcasting.
  name: Alchemy Simulation API
  slug: simulation-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Sponsor user operations via ERC-4337 paymaster endpoints.
  name: Alchemy Paymaster API
  phrasing_intents:
  - id: sponsorUserOperation
    intent: Sponsor gas for a user operation
    question: How do I let users pay for gas with ERC-20 tokens?
  phrasing_ops: 1
  slug: alchemy-paymaster-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Create and manage gas sponsorship policies.
  name: Alchemy Policies API
  phrasing_intents:
  - id: listPolicies
    intent: List gas sponsorship policies
    question: Which gas sponsorship policies are set up for my app?
  - id: createPolicy
    intent: Create a gas sponsorship policy
    question: How do I sponsor gas fees for users on a specific network?
  - id: getPolicy
    intent: Get a gas sponsorship policy
    question: What are the spend limits and status of one gas policy?
  phrasing_ops: 3
  slug: alchemy-policies-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Retrieve ERC-20 token balances for wallet addresses.
  name: Alchemy Token Balances API
  phrasing_intents:
  - id: getTokenBalances
    intent: Get a wallet's ERC-20 token balances
    question: What token balances does a wallet hold across all chains?
  phrasing_ops: 1
  slug: alchemy-token-balances-api
- baseURL: https://{network}.g.alchemy.com/v2/{apiKey}
  baseurl_source: declared
  description: Retrieve metadata for ERC-20 tokens.
  name: Alchemy Token Metadata API
  phrasing_intents:
  - id: getTokenMetadata
    intent: Get ERC-20 token metadata
    question: What name, symbol and decimals does a token contract have?
  phrasing_ops: 1
  slug: alchemy-token-metadata-api
artifact_total: 80
asyncapis:
- description: AsyncAPI definition for Alchemy's JSON-RPC WebSocket subscription API. Clients open a `wss://` connection to a per-network Alchemy endpoint and use the standard Ethereum `eth_subscribe` / `eth_unsubsc
  name: Alchemy WebSocket Subscription API
  slug: alchemy-asyncapi
collections:
- collection_type: open
  name: Alchemy Gas Manager API
  slug: open-alchemy-gas-manager-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster API
  slug: open-alchemy-paymaster-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Policies API
  slug: open-alchemy-policies-api
- collection_type: open
  name: Alchemy Token API
  slug: open-alchemy-token-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Token Balances API
  slug: open-alchemy-token-balances-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Token Metadata API
  slug: open-alchemy-token-metadata-api
- collection_type: open
  name: Alchemy Gas Manager Paymaster Transfers API
  slug: open-alchemy-transfers-api
common:
- group: other
  href: https://artifacts.apis.io/alchemy/capabilities/alchemy-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/alchemy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/alchemy/agentic-access/alchemy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/alchemy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/security/alchemy-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/alchemy-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/security/alchemy-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/alchemy-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/security/alchemy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alchemy-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/alchemy/authentication/alchemy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alchemy-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.alchemy.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alchemyplatform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/alchemyinc
- group: company
  title: ''
  type: Website
  url: https://www.alchemy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alchemy.com/
- group: commercial
  href: https://artifacts.apis.io/alchemy/plans/alchemy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/alchemy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/alchemy/rate-limits/alchemy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/alchemy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/alchemy/finops/alchemy-finops.yml
  title: ''
  type: FinOps
  url: finops/alchemy-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://alchemy.com/llms.txt
created: '2026-05-08'
description: Alchemy is a Web3 developer platform offering blockchain JSON-RPC, Data APIs (NFT, Token, Transfers, Portfolio, Prices, Webhooks/Notify, Simulation), Smart Wallets / Account Abstraction (Bundler, Gas Manager), and dedicated Rollup infrastructure across 50+ chains including Ethereum, Polygon, Arbitrum, Optimism, Base, and Solana.
examples:
- key_count: 4
  name: Alchemy Gas Manager Api Create Policy Request Example
  slug: alchemy-gas-manager-api-create-policy-request-example
- key_count: 6
  name: Alchemy Gas Manager Api Policy Example
  slug: alchemy-gas-manager-api-policy-example
- key_count: 1
  name: Alchemy Gas Manager Api Policy List Response Example
  slug: alchemy-gas-manager-api-policy-list-response-example
- key_count: 4
  name: Alchemy Gas Manager Api Sponsor User Operation Request Example
  slug: alchemy-gas-manager-api-sponsor-user-operation-request-example
- key_count: 3
  name: Alchemy Gas Manager Api Sponsor User Operation Response Example
  slug: alchemy-gas-manager-api-sponsor-user-operation-response-example
- key_count: 4
  name: Alchemy Gas Manager Api Sponsor User Operation Result Example
  slug: alchemy-gas-manager-api-sponsor-user-operation-result-example
- key_count: 3
  name: Alchemy Token Api Token Balance Example
  slug: alchemy-token-api-token-balance-example
- key_count: 3
  name: Alchemy Token Api Token Balances Response Example
  slug: alchemy-token-api-token-balances-response-example
- key_count: 3
  name: Alchemy Token Api Token Balances Result Example
  slug: alchemy-token-api-token-balances-result-example
- key_count: 4
  name: Alchemy Token Api Token Metadata Example
  slug: alchemy-token-api-token-metadata-example
- key_count: 3
  name: Alchemy Token Api Token Metadata Response Example
  slug: alchemy-token-api-token-metadata-response-example
- key_count: 8
  name: Alchemy Transfers Api Asset Transfer Example
  slug: alchemy-transfers-api-asset-transfer-example
- key_count: 3
  name: Alchemy Transfers Api Asset Transfers Response Example
  slug: alchemy-transfers-api-asset-transfers-response-example
- key_count: 2
  name: Alchemy Transfers Api Asset Transfers Result Example
  slug: alchemy-transfers-api-asset-transfers-result-example
- key_count: 1
  name: Alchemy Transfers Api Transfer Metadata Example
  slug: alchemy-transfers-api-transfer-metadata-example
finops:
- has_sources: true
  method: generated
  name: Alchemy Finops
  primary_unit: ''
  service_category: Web3
  slug: alchemy-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/alchemy.png
json_schemas:
- name: Create Policy Request
  property_count: 4
  slug: alchemy-gas-manager-api-create-policy-request
- name: Policy List Response
  property_count: 1
  slug: alchemy-gas-manager-api-policy-list-response
- name: Gas Manager Policy
  property_count: 6
  slug: alchemy-gas-manager-api-policy
- name: Sponsor User Operation Request
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-request
- name: Sponsor User Operation Response
  property_count: 3
  slug: alchemy-gas-manager-api-sponsor-user-operation-response
- name: Sponsor User Operation Result
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-result
- name: Token Balance
  property_count: 3
  slug: alchemy-token-api-token-balance
- name: Token Balances Response
  property_count: 3
  slug: alchemy-token-api-token-balances-response
- name: Token Balances Result
  property_count: 3
  slug: alchemy-token-api-token-balances-result
- name: Token Metadata Response
  property_count: 3
  slug: alchemy-token-api-token-metadata-response
- name: Token Metadata
  property_count: 4
  slug: alchemy-token-api-token-metadata
- name: Asset Transfer
  property_count: 8
  slug: alchemy-transfers-api-asset-transfer
- name: Asset Transfers Response
  property_count: 3
  slug: alchemy-transfers-api-asset-transfers-response
- name: Asset Transfers Result
  property_count: 2
  slug: alchemy-transfers-api-asset-transfers-result
- name: Transfer Metadata
  property_count: 1
  slug: alchemy-transfers-api-transfer-metadata
json_structures:
- name: Alchemy Gas Manager Api Create Policy Request Structure
  property_count: 4
  slug: alchemy-gas-manager-api-create-policy-request-structure
- name: Alchemy Gas Manager Api Policy List Response Structure
  property_count: 1
  slug: alchemy-gas-manager-api-policy-list-response-structure
- name: Alchemy Gas Manager Api Policy Structure
  property_count: 6
  slug: alchemy-gas-manager-api-policy-structure
- name: Alchemy Gas Manager Api Sponsor User Operation Request Structure
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-request-structure
- name: Alchemy Gas Manager Api Sponsor User Operation Response Structure
  property_count: 3
  slug: alchemy-gas-manager-api-sponsor-user-operation-response-structure
- name: Alchemy Gas Manager Api Sponsor User Operation Result Structure
  property_count: 4
  slug: alchemy-gas-manager-api-sponsor-user-operation-result-structure
- name: Alchemy Token Api Token Balance Structure
  property_count: 3
  slug: alchemy-token-api-token-balance-structure
- name: Alchemy Token Api Token Balances Response Structure
  property_count: 3
  slug: alchemy-token-api-token-balances-response-structure
- name: Alchemy Token Api Token Balances Result Structure
  property_count: 3
  slug: alchemy-token-api-token-balances-result-structure
- name: Alchemy Token Api Token Metadata Response Structure
  property_count: 3
  slug: alchemy-token-api-token-metadata-response-structure
- name: Alchemy Token Api Token Metadata Structure
  property_count: 4
  slug: alchemy-token-api-token-metadata-structure
- name: Alchemy Transfers Api Asset Transfer Structure
  property_count: 8
  slug: alchemy-transfers-api-asset-transfer-structure
- name: Alchemy Transfers Api Asset Transfers Response Structure
  property_count: 3
  slug: alchemy-transfers-api-asset-transfers-response-structure
- name: Alchemy Transfers Api Asset Transfers Result Structure
  property_count: 2
  slug: alchemy-transfers-api-asset-transfers-result-structure
- name: Alchemy Transfers Api Transfer Metadata Structure
  property_count: 1
  slug: alchemy-transfers-api-transfer-metadata-structure
jsonld:
- class_count: 7
  name: Alchemy Gas Manager Api Context
  property_count: 15
  slug: alchemy-gas-manager-api-context
- class_count: 6
  name: Alchemy Token Api Context
  property_count: 12
  slug: alchemy-token-api-context
- class_count: 4
  name: Alchemy Transfers Api Context
  property_count: 14
  slug: alchemy-transfers-api-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.alchemy.com over HTTP.
  name: Alchemy MCP Server
  slug: alchemy
modified: '2026-08-07'
name: Alchemy
nav: Providers
network: true
overview: 'Alchemy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Node API (JSON-RPC), Transfers API, Paymaster API, and 9 more. Tagged areas include Web3, Blockchain, RPC, NFT, and Indexing.


  The Alchemy catalog on APIs.io includes 1 event-driven AsyncAPI specification, 3 JSON-LD contexts, and 3 Spectral governance rulesets.


  Alchemy''s developer surface includes authentication, engineering blog, documentation, and 12 more developer resources.'
plans:
- name: Alchemy Plans Pricing
  plan_count: 4
  slug: alchemy-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 4
  name: Alchemy Rate Limits
  slug: alchemy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Alchemy — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: alchemy-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Alchemy — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: alchemy-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Alchemy API Rules
  rule_count: 37
  severity_counts:
    error: 13
    hint: 0
    info: 5
    warn: 19
  slug: alchemy-spectral-rules
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.69
  coverage:
    artifact_dirs: 25
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 45.2
    developer_ergonomics: 23.8
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 31.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 70.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/alchemy/alchemy-2026-06-20T171514.png
security:
- kind: authentication
  name: Alchemy Authentication
  slug: alchemy-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Alchemy Domain Security
  slug: alchemy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Alchemy Vulnerability Disclosure
  slug: alchemy-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Alchemy Trust Center
  slug: alchemy-trust-center
  summary_line: SOC 2
slug: alchemy
tags:
- Web3
- Blockchain
- RPC
- NFT
- Indexing
- Account Abstraction
- Real-Time
- Ethereum
website: https://www.alchemy.com/
---
