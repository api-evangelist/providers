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
    agent_card: near-conformant
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Helius Agentic Access
  operation_count: 33
  slug: helius-agentic-access
  summary_line: 33 operations · 16 acting
api_count: 1
apis:
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Solana JSON-RPC and WebSocket endpoints with enhanced WebSockets, archival data, and staked connections.
  name: Helius Solana RPC
  slug: rpc
- description: Solana JSON-RPC API for unified asset queries (compressed NFTs, regular NFTs, tokens) including getAsset, getAssetsByOwner, searchAssets.
  name: Helius Digital Asset Standard (DAS) API
  slug: das
- description: REST API for parsed and human-readable Solana transaction history with token metadata.
  name: Helius Enhanced Transactions API
  slug: enhanced-tx
- description: REST API for managing webhook subscriptions for Solana on-chain events with parsed transaction payloads.
  name: Helius Webhooks
  slug: webhooks
- description: Low-latency gRPC streaming of Solana account, slot, transaction, and block updates (Geyser-compatible).
  name: Helius LaserStream
  slug: laserstream
- description: Parallel transaction routing through Helius and Jito for inclusion latency optimization.
  name: Helius Sender
  slug: sender
- description: Indexed RPC for Solana ZK compression (compressed accounts).
  name: Helius Photon RPC (ZK Compression)
  slug: photon
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Enhanced on-chain identity data with complete wallet activity and ownership information.
  name: Helius Addresses API
  phrasing_intents:
  - id: enhancedApi_getAddressName
    intent: Look up a Solana Naming Service name
    question: What is the Solana Naming Service name for an address?
  - id: enhancedApi_getBalances
    intent: Get native and token balances
    question: How much SOL and tokens does an address hold?
  phrasing_ops: 2
  slug: helius-addresses-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: The Admin API from Helius — 1 operation(s) for admin.
  name: Helius Admin API
  phrasing_intents:
  - id: adminApi_getProjectUsage
    intent: Get a project's credit usage and requests
    question: How many credits has my project used this billing cycle?
  phrasing_ops: 1
  slug: helius-admin-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Query token and NFT balances
  name: Helius Balances API
  phrasing_intents:
  - id: walletApi_getWalletBalances
    intent: Get a wallet's token and NFT balances
    question: How much SOL and other tokens does a wallet hold?
  phrasing_ops: 1
  slug: helius-balances-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Wallet funding information
  name: Helius Funding API
  phrasing_intents:
  - id: walletApi_getWalletFundingSource
    intent: Find where a wallet was first funded
    question: Which exchange or wallet first sent funds into this address?
  phrasing_ops: 1
  slug: helius-funding-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: The Helius API Catalog API from Helius — 1 operation(s) for helius api catalog.
  name: Helius API Catalog API
  phrasing_intents:
  - id: priorityFeeApi_getPriorityFeeEstimate
    intent: Estimate Solana priority fees
    question: What priority fee should I pay for a Solana transaction right now?
  phrasing_ops: 1
  slug: helius-helius-api-catalog-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Transaction history and balance changes
  name: Helius History API
  phrasing_intents:
  - id: walletApi_getWalletHistory
    intent: Get a wallet's transaction history
    question: How do I see every transaction a wallet made?
  phrasing_ops: 1
  slug: helius-history-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Lookup wallet identities and known addresses
  name: Helius Identity API
  phrasing_intents:
  - id: walletApi_getWalletIdentity
    intent: Look up a wallet's identity
    question: How do I get the identity of a known wallet or domain?
  - id: walletApi_batchIdentityLookup
    intent: Look up identities for many wallets at once
    question: Can I resolve several domains to addresses in one request?
  phrasing_ops: 2
  slug: helius-identity-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: The Sender API from Helius — 2 operation(s) for sender.
  name: Helius Sender API
  phrasing_intents:
  - id: senderApi_sendTransaction
    intent: Send a transaction through Sender
    question: How do I send a Solana transaction through Sender with dual routing?
  - id: senderApi_ping
    intent: Ping Sender to keep the connection warm
    question: How do I keep my Sender connection warm?
  phrasing_ops: 2
  slug: helius-sender-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Complete token account data, on-chain and off-chain metadata, and detailed information for both fungible and non-fungible Solana tokens.
  name: Helius Tokens API
  phrasing_intents:
  - id: enhancedApi_getTokenMetadata
    intent: Get token metadata for a mint address
    question: Is a given token address an NFT or a fungible token?
  - id: enhancedApi_queryMetadataV1
    intent: Query full metadata for a token account
    question: Can I include off-chain metadata when querying a token account?
  phrasing_ops: 2
  slug: helius-tokens-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Enhanced and human-readable transaction histories with decoded instruction data and detailed context.
  name: Helius Transactions API
  phrasing_intents:
  - id: enhancedApi_getEnhancedTransactions
    intent: Get human-readable transaction history for an address
    question: How do I see every transaction a wallet has made with decoded instructions?
  - id: enhancedApi_getRawTransactionHistory
    intent: Get raw transaction history for an address
    question: Can I get the raw transaction data for a wallet without decoded instructions?
  - id: enhancedApi_getEnhancedTransaction
    intent: Decode several raw transactions into human-readable form
    question: How do I decode a batch of raw Solana transactions into human-readable instructions?
  - id: enhancedApi_getRawTransactions
    intent: Get raw transactions directly from RPC
    question: Can I fetch raw transaction data straight from the RPC without decoding?
  - id: enhancedApi_queryRawTxns
    intent: Query raw transactions for accounts
    question: How do I query raw transactions for a set of accounts?
  phrasing_ops: 5
  slug: helius-transactions-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Token transfer activity
  name: Helius Transfers API
  phrasing_intents:
  - id: walletApi_getWalletTransfers
    intent: List token transfers for a wallet
    question: Which tokens did a wallet send or receive?
  phrasing_ops: 1
  slug: helius-transfers-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Configure real-time blockchain notifications for any Solana address, transaction type, or on-chain event with customizable delivery options.
  name: Helius Webhooks API
  phrasing_intents:
  - id: webhooks_getWebhooks
    intent: List all webhooks
    question: Which webhooks are configured for my API key?
  - id: webhooks_createWebhook
    intent: Create a webhook
    question: How do I get real-time Solana notifications when an address receives a token?
  - id: webhooks_getWebhook
    intent: Get a webhook
    question: What are the trigger conditions of one webhook?
  - id: webhooks_editWebhook
    intent: Update a webhook
    question: How do I change which addresses a webhook watches?
  - id: webhooks_deleteWebhook
    intent: Delete a webhook
    question: How do I permanently stop a webhook?
  - id: webhooks_toggleWebhook
    intent: Enable or disable a webhook
    question: How do I temporarily pause a webhook without deleting it?
  phrasing_ops: 6
  slug: helius-webhooks-api
- baseURL: https://mainnet.helius-rpc.com/?api-key={apiKey}
  baseurl_source: declared
  description: Access comprehensive NFT data including events, collection aggregations, real-time stats, and complete historical activity on Solana.
  name: Helius NF Ts API
  phrasing_intents:
  - id: enhancedApi_getNftEvents
    intent: List NFT events for an address
    question: What NFT mints, sales and transfers has a wallet had?
  - id: enhancedApi_getTokenMetadata
    intent: Get token metadata for mint accounts
    question: How do I get metadata for a list of mint accounts?
  - id: enhancedApi_getNFTs
    intent: List NFTs held by an address
    question: Which NFTs does a wallet hold?
  - id: enhancedApi_queryNftEvents
    intent: Query NFT events with a filter
    question: Can I query NFT events with a filter and options?
  - id: enhancedApi_describeNfts
    intent: Describe a list of NFTs
    question: How do I get detailed metadata for a list of NFTs?
  - id: enhancedApi_mintlist
    intent: List mint accounts of an NFT collection
    question: Which mint accounts belong to an NFT collection?
  - id: enhancedApi_queryActiveListings
    intent: Query active NFT listings
    question: What NFTs are currently listed for sale?
  - id: enhancedApi_queryMetadataV1
    intent: Get metadata for mint accounts (v0)
    question: Can I fetch metadata for mint accounts through the v0 endpoint?
  phrasing_ops: 8
  slug: helius-nfts-api
artifact_total: 43
asyncapis:
- description: 'AsyncAPI 2.6 description of Helius''s real-time WebSocket interfaces for Solana. Coverage: * Standard Solana JSON-RPC PubSub subscriptions exposed by Helius RPC. * Helius enhanced subscriptions (transa'
  name: Helius WebSocket APIs
  slug: helius-asyncapi
collections:
- collection_type: open
  name: Helius API Catalog Addresses API
  slug: open-helius-addresses-api
- collection_type: open
  name: Helius API Catalog Addresses Admin API
  slug: open-helius-admin-api
- collection_type: open
  name: Helius API Catalog Addresses Balances API
  slug: open-helius-balances-api
- collection_type: open
  name: Helius API Catalog Addresses Funding API
  slug: open-helius-funding-api
- collection_type: open
  name: Addresses Helius API Catalog API
  slug: open-helius-helius-api-catalog-api
- collection_type: open
  name: Helius API Catalog Addresses History API
  slug: open-helius-history-api
- collection_type: open
  name: Helius API Catalog Addresses Identity API
  slug: open-helius-identity-api
- collection_type: open
  name: Helius API Catalog Addresses NFTs API
  slug: open-helius-nfts-api
- collection_type: open
  name: Helius API Catalog Addresses Sender API
  slug: open-helius-sender-api
- collection_type: open
  name: Helius API Catalog Addresses Tokens API
  slug: open-helius-tokens-api
- collection_type: open
  name: Helius API Catalog Addresses Transactions API
  slug: open-helius-transactions-api
- collection_type: open
  name: Helius API Catalog Addresses Transfers API
  slug: open-helius-transfers-api
- collection_type: open
  name: Helius API Catalog Addresses Webhooks API
  slug: open-helius-webhooks-api
- collection_type: open
  name: Helius API Catalog
  slug: open-helius
common:
- group: company
  title: ''
  type: Blog
  url: https://www.helius.dev/blog
- group: other
  href: https://artifacts.apis.io/helius/capabilities/helius-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/helius-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/helius/a2a/helius-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/helius-a2a.yml
- group: agent
  href: https://artifacts.apis.io/helius/agentic-access/helius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/helius-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/helius/security/helius-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/helius-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/helius/security/helius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/helius/authentication/helius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/helius-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/helius-labs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/heliusapi
- group: company
  title: ''
  type: Website
  url: https://www.helius.dev/
- group: commercial
  href: https://artifacts.apis.io/helius/plans/helius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/helius/rate-limits/helius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/helius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/helius/finops/helius-finops.yml
  title: ''
  type: FinOps
  url: finops/helius-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://www.helius.dev/contact
created: '2026-05-08'
description: Helius is a Solana developer platform offering Solana JSON-RPC, the Digital Asset Standard (DAS) API for NFTs/tokens, Enhanced Transactions, Webhooks, LaserStream gRPC streaming, Sender (transaction routing), Photon RPC, and Dedicated Nodes.
finops:
- has_sources: true
  method: generated
  name: Helius Finops
  primary_unit: ''
  service_category: Web3
  slug: helius-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-10-06'
name: Helius
nav: Providers
network: true
overview: 'Helius publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Solana RPC, Addresses API, Admin API, and 17 more. Tagged areas include Web3, Blockchain, Solana, RPC, and DAS.


  The Helius catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Helius'' developer surface includes engineering blog, authentication, support, and 11 more developer resources.'
plans:
- name: Helius Plans Pricing
  plan_count: 5
  slug: helius-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: Helius Rate Limits
  slug: helius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Helius — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 6
  slug: helius-asyncapi-spectral-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.78
  coverage:
    artifact_dirs: 20
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 65.5
    developer_ergonomics: 28.6
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/helius/helius-2026-06-20T182630.png
security:
- kind: authentication
  name: Helius Authentication
  slug: helius-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Helius Domain Security
  slug: helius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Helius Vulnerability Disclosure
  slug: helius-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: helius
tags:
- Web3
- Blockchain
- Solana
- RPC
- DAS
- Streams
- Real-Time
- A2A
website: https://www.helius.dev/
---
