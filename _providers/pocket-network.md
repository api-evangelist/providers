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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Pocket Network Agentic Access
  operation_count: 29
  slug: pocket-network-agentic-access
  summary_line: 29 operations · 3 acting
api_count: 3
apis:
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket application module — applications stake POKT to consume relays
  name: Pocket Network Application API
  phrasing_intents:
  - id: listShannonApplications
    intent: List Shannon applications
    question: Which applications are staked on Shannon?
  - id: getShannonApplication
    intent: Get a Shannon application
    question: What is the status of a specific Shannon application?
  phrasing_ops: 2
  slug: pocket-network-application-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: POKT supply, balances, and burn tracking
  name: Pocket Network Bank API
  phrasing_intents:
  - id: getShannonBalances
    intent: Get Shannon coin balances
    question: How much upokt and IBC token balance does a Shannon address have?
  - id: getShannonTotalSupply
    intent: Get Shannon total supply
    question: What is the total supply of upokt and IBC tokens on Shannon?
  phrasing_ops: 2
  slug: pocket-network-bank-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Block and consensus state queries
  name: Pocket Network Blocks API
  phrasing_intents:
  - id: getLatestShannonBlock
    intent: Get the latest Shannon block
    question: What is the most recently committed block on Shannon?
  - id: getShannonBlockByHeight
    intent: Get a Shannon block by height
    question: How do I read a Shannon block at a specific height?
  phrasing_ops: 2
  slug: pocket-network-blocks-api
- baseURL: https://shannon-grove-rpc.mainnet.poktroll.com
  baseurl_source: spec
  description: Block, header, and consensus queries
  name: Pocket Network Consensus API
  phrasing_intents:
  - id: getCometbftBlock
    intent: Get a block by height
    question: How do I fetch a block at a specific height from the Pocket network?
  - id: getCometbftBlockResults
    intent: Get ABCI results for a block
    question: What were the ABCI results for a block, including events and gas used?
  - id: getCometbftCommit
    intent: Get precommit signatures for a block
    question: Which validators signed the precommit for a block?
  - id: getCometbftTransaction
    intent: Get a transaction by hash
    question: How do I look up a transaction by its hash?
  phrasing_ops: 4
  slug: pocket-network-consensus-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket gateway module — gateways stake POKT and proxy relays for applications
  name: Pocket Network Gateway API
  phrasing_intents:
  - id: listShannonGateways
    intent: List Shannon gateways
    question: Which gateways stake POKT and can sign relays on behalf of applications?
  phrasing_ops: 1
  slug: pocket-network-gateway-api
- baseURL: https://rpc.grove.city
  baseurl_source: spec
  description: PATH service liveness and readiness probes
  name: Pocket Network Health API
  phrasing_intents:
  - id: getPathLiveness
    intent: Check if PATH is running
    question: Is my self-hosted PATH instance up and running?
  - id: getPathReadiness
    intent: Check if PATH is ready to relay
    question: Has PATH loaded its session, supplier and QoS data?
  phrasing_ops: 2
  slug: pocket-network-health-api
- baseURL: https://shannon-grove-rpc.mainnet.poktroll.com
  baseurl_source: spec
  description: Mempool inspection and broadcast
  name: Pocket Network Mempool API
  phrasing_intents:
  - id: getCometbftUnconfirmedTransactions
    intent: List unconfirmed transactions in the mempool
    question: Which transactions are waiting to be included in a block right now?
  - id: broadcastCometbftTxSync
    intent: Broadcast a transaction to the network
    question: How do I send a transaction to the network and get CheckTx back before it's in a block?
  phrasing_ops: 2
  slug: pocket-network-mempool-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket proof module — claims and proofs that suppliers submit to earn POKT
  name: Pocket Network Proof API
  phrasing_intents:
  - id: getShannonProofParameters
    intent: Get Shannon on-chain proof parameters
    question: What claim and proof windows does the Shannon chain use?
  phrasing_ops: 1
  slug: pocket-network-proof-api
- baseURL: https://rpc.grove.city
  baseurl_source: spec
  description: JSON-RPC, REST, and WebSocket relays proxied to Shannon suppliers
  name: Pocket Network Relays API
  phrasing_intents:
  - id: sendAuthenticatedRelay
    intent: Send a JSON-RPC request through a Grove portal
    question: How do I send a JSON-RPC call to a chain through my Grove portal app?
  - id: sendPublicRelay
    intent: Send a JSON-RPC request to a public Grove endpoint
    question: Can I call a chain's JSON-RPC method through a Grove public endpoint without an app ID?
  phrasing_ops: 2
  slug: pocket-network-relays-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket service module — services represent the data sources (EVM chains, Solana, etc.) the network serves
  name: Pocket Network Service API
  phrasing_intents:
  - id: listShannonServices
    intent: List Shannon services
    question: Which external data sources can Pocket serve relays for on Shannon?
  - id: getShannonService
    intent: Get a Shannon service
    question: How do I look up one Shannon service by its id?
  phrasing_ops: 2
  slug: pocket-network-service-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket session module — sessions group applications, suppliers, and services for a given block window
  name: Pocket Network Session API
  phrasing_intents:
  - id: getShannonSession
    intent: Get an application's active session
    question: Which session is my application in right now?
  phrasing_ops: 1
  slug: pocket-network-session-api
- baseURL: https://shannon-grove-rpc.mainnet.poktroll.com
  baseurl_source: spec
  description: Node status and network info
  name: Pocket Network Status API
  phrasing_intents:
  - id: getCometbftStatus
    intent: Get the CometBFT node status
    question: Is the node synced and how far behind is it?
  - id: getCometbftNetInfo
    intent: Get CometBFT network info
    question: How many peers is the node connected to?
  phrasing_ops: 2
  slug: pocket-network-status-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket supplier module — suppliers stake POKT and serve relays via RelayMiner
  name: Pocket Network Supplier API
  phrasing_intents:
  - id: listShannonSuppliers
    intent: List Shannon relay suppliers
    question: Which nodes stake POKT and run relay miners on Shannon?
  - id: getShannonSupplier
    intent: Get a Shannon supplier by address
    question: How do I look up one Shannon supplier by operator address?
  phrasing_ops: 2
  slug: pocket-network-supplier-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Pocket tokenomics module — global mint, burn, and reward parameters
  name: Pocket Network Tokenomics API
  phrasing_intents:
  - id: getShannonTokenomicsParameters
    intent: Get Shannon tokenomics parameters
    question: What are the mint ratio and DAO allocations on Shannon?
  phrasing_ops: 1
  slug: pocket-network-tokenomics-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Transaction lookup and broadcast
  name: Pocket Network Transactions API
  phrasing_intents:
  - id: getShannonTransaction
    intent: Look up a Shannon transaction by hash
    question: How do I check whether a Shannon transaction was included in a block?
  - id: broadcastShannonTransaction
    intent: Broadcast a signed Shannon transaction
    question: How do I send a signed transaction to the Shannon chain?
  phrasing_ops: 2
  slug: pocket-network-transactions-api
- baseURL: https://shannon-grove-api.mainnet.poktroll.com
  baseurl_source: spec
  description: Staking and validator queries
  name: Pocket Network Validators API
  phrasing_intents:
  - id: listShannonValidators
    intent: List Shannon staking validators
    question: Which validators are staking on the Shannon chain?
  phrasing_ops: 1
  slug: pocket-network-validators-api
arazzos:
- description: Read node status for the latest height, fetch that block, then its ABCI results.
  name: Pocket Network CometBFT Node Block Inspect
  slug: pocket-network-cometbft-node-block-inspect-workflow
- description: Confirm the PATH gateway is ready, then send an authenticated JSON-RPC relay through it.
  name: Pocket Network PATH Relay Readiness
  slug: pocket-network-path-relay-readiness-workflow
- description: Look up a Shannon application, then read the on-chain balances of its address.
  name: Pocket Network Shannon Application Balance
  slug: pocket-network-shannon-application-balance-workflow
- description: Resolve an application, confirm the target service exists, then fetch its active session.
  name: Pocket Network Shannon Application Session
  slug: pocket-network-shannon-application-session-workflow
- description: Read the latest Shannon block height, then fetch that exact block by height.
  name: Pocket Network Shannon Block Explorer
  slug: pocket-network-shannon-block-explorer-workflow
- description: Read a service definition, the network tokenomics parameters, and total supply.
  name: Pocket Network Shannon Service Economics
  slug: pocket-network-shannon-service-economics-workflow
- description: List suppliers, drill into the first supplier, then list gateways for network context.
  name: Pocket Network Shannon Supplier and Gateway Survey
  slug: pocket-network-shannon-supplier-gateway-survey-workflow
- description: Find the latest block, then look up a supplied transaction hash on Shannon.
  name: Pocket Network Shannon Transaction Lookup
  slug: pocket-network-shannon-transaction-lookup-workflow
artifact_total: 79
collections:
- collection_type: postman
  name: Pocket Network CometBFT RPC API
  slug: postman-pocket-network-cometbft-rpc-api
- collection_type: postman
  name: Pocket Network PATH Gateway API
  slug: postman-pocket-network-path-gateway-api
- collection_type: postman
  name: Pocket Network Shannon RPC API
  slug: postman-pocket-network-shannon-rpc-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application API
  slug: open-pocket-network-application-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Bank API
  slug: open-pocket-network-bank-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Blocks API
  slug: open-pocket-network-blocks-api
- collection_type: open
  name: Pocket Network CometBFT RPC API
  slug: open-pocket-network-cometbft-rpc-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Consensus API
  slug: open-pocket-network-consensus-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Gateway API
  slug: open-pocket-network-gateway-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Health API
  slug: open-pocket-network-health-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Mempool API
  slug: open-pocket-network-mempool-api
- collection_type: open
  name: Pocket Network PATH Gateway API
  slug: open-pocket-network-path-gateway-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Proof API
  slug: open-pocket-network-proof-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Relays API
  slug: open-pocket-network-relays-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Service API
  slug: open-pocket-network-service-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Session API
  slug: open-pocket-network-session-api
- collection_type: open
  name: Pocket Network Shannon RPC API
  slug: open-pocket-network-shannon-rpc-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Status API
  slug: open-pocket-network-status-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Supplier API
  slug: open-pocket-network-supplier-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Tokenomics API
  slug: open-pocket-network-tokenomics-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Transactions API
  slug: open-pocket-network-transactions-api
- collection_type: open
  name: Pocket Network CometBFT RPC Application Validators API
  slug: open-pocket-network-validators-api
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/buildwithgrove/path/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/buildwithgrove/path/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/buildwithgrove/path/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/pocket-network/agentic-access/pocket-network-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pocket-network-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pocket-network/security/pocket-network-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pocket-network-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pocket-network/authentication/pocket-network-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pocket-network-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/pocket-network/overview
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-cometbft-node-block-inspect-workflow.yml
  title: Pocket Network CometBFT Node Block Inspect
  type: Arazzo
  url: arazzo/pocket-network-cometbft-node-block-inspect-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-path-relay-readiness-workflow.yml
  title: Pocket Network PATH Relay Readiness
  type: Arazzo
  url: arazzo/pocket-network-path-relay-readiness-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-shannon-application-balance-workflow.yml
  title: Pocket Network Shannon Application Balance
  type: Arazzo
  url: arazzo/pocket-network-shannon-application-balance-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-shannon-application-session-workflow.yml
  title: Pocket Network Shannon Application Session
  type: Arazzo
  url: arazzo/pocket-network-shannon-application-session-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-shannon-block-explorer-workflow.yml
  title: Pocket Network Shannon Block Explorer
  type: Arazzo
  url: arazzo/pocket-network-shannon-block-explorer-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-shannon-service-economics-workflow.yml
  title: Pocket Network Shannon Service Economics
  type: Arazzo
  url: arazzo/pocket-network-shannon-service-economics-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-shannon-supplier-gateway-survey-workflow.yml
  title: Pocket Network Shannon Supplier and Gateway Survey
  type: Arazzo
  url: arazzo/pocket-network-shannon-supplier-gateway-survey-workflow.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/arazzo/pocket-network-shannon-transaction-lookup-workflow.yml
  title: Pocket Network Shannon Transaction Lookup
  type: Arazzo
  url: arazzo/pocket-network-shannon-transaction-lookup-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://pocket.network
- group: start
  title: Grove
  type: Portal
  url: https://grove.city
- group: docs
  title: PATH by Grove
  type: Documentation
  url: https://path.grove.city/
- group: docs
  title: Pocket Network Documentation
  type: Documentation
  url: https://docs.pokt.network/
- group: docs
  title: Grove Documentation
  type: Documentation
  url: https://docs.grove.city/
- group: docs
  title: Shannon Developer Docs
  type: Documentation
  url: https://dev.poktroll.com/
- group: operate
  title: Pocket Network Status
  type: StatusPage
  url: https://status.pocket.network/
- group: operate
  title: Grove Status
  type: StatusPage
  url: https://status.grove.city/
- group: docs
  title: Pocket Network Explorer
  type: Documentation
  url: https://explorer.pocket.network/pocket-mainnet
- group: docs
  title: Pocket Network Wallet
  type: Documentation
  url: https://wallet.pocket.network/
- group: operate
  title: Pocket Network Forum
  type: Forums
  url: https://forum.pokt.network/
- group: operate
  title: Pocket Network Discord
  type: Forums
  url: https://discord.gg/pocket-network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pokt-network
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildwithgrove
- group: build
  title: Shannon Protocol (poktroll)
  type: SourceCode
  url: https://github.com/pokt-network/poktroll
- group: build
  title: PATH Gateway
  type: SourceCode
  url: https://github.com/buildwithgrove/path
- group: build
  title: PATH (pokt-network mirror)
  type: SourceCode
  url: https://github.com/pokt-network/path
- group: build
  title: Shannon SDK (Go)
  type: SDKs
  url: https://github.com/pokt-network/shannon-sdk
- group: build
  title: poktroll Clients (Python)
  type: SDKs
  url: https://github.com/pokt-network/poktroll-clients-py
- group: build
  title: Shannon Transaction Builder (Python)
  type: SDKs
  url: https://github.com/pokt-network/shannon-tx-builder
- group: build
  title: pocket-js (JavaScript Protocol Library)
  type: SDKs
  url: https://github.com/pokt-network/pocket-js
- group: build
  title: Homebrew tap (poktrolld)
  type: Tools
  url: https://github.com/pokt-network/homebrew-pocketd
- group: build
  title: Pocketdex (SubQuery indexer)
  type: Tools
  url: https://github.com/pokt-network/pocketdex
- group: build
  title: Pocket Explorer
  type: Tools
  url: https://github.com/pokt-network/pocket-explorer
- group: operate
  title: poktroll Releases
  type: ChangeLog
  url: https://github.com/pokt-network/poktroll/releases
- group: company
  title: Grove Blog (Decentralized Infrastructure on Medium)
  type: Blog
  url: https://medium.com/decentralized-infrastructure
- group: company
  title: Pocket Network Blog
  type: Blog
  url: https://pocket.network/blog/
- group: start
  title: Shannon Developer Guide
  type: GettingStarted
  url: https://pocket.network/pocket-developer-guide/
- group: docs
  title: Shannon Upgrade FAQ
  type: Documentation
  url: https://pocket.network/shannon-upgrade-faq/
- group: docs
  title: Decentralized Data Stack
  type: Documentation
  url: https://pocket.network/decentralized-data-stack/
- group: docs
  title: Supported Chains
  type: Documentation
  url: https://grove.city/chains
- group: docs
  title: Grove Partners
  type: Documentation
  url: https://grove.city/partners
- group: commercial
  title: Grove Pricing
  type: Pricing
  url: https://grove.city/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pocket.network/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pocket.network/legal/terms-of-service/
- group: commercial
  href: https://artifacts.apis.io/pocket-network/plans/pocket-network-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pocket-network-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pocket-network/rate-limits/pocket-network-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pocket-network-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pocket-network/finops/pocket-network-finops.yml
  title: ''
  type: FinOps
  url: finops/pocket-network-finops.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/rules/pocket-network-rules.yml
  title: ''
  type: SpectralRules
  url: rules/pocket-network-rules.yml
- group: design
  href: https://artifacts.apis.io/pocket-network/vocabulary/pocket-network-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pocket-network-vocabulary.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pocket.network/
- group: other
  href: https://artifacts.apis.io/pocket-network/privacy/pocket-network-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pocket-network-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/pocket-network/data-license/pocket-network-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pocket-network-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pokt-network/pocket-scribe
created: '2026-05-25'
description: Pocket Network is the decentralized RPC layer of Web3 — a permissionless, fully open data delivery protocol built on Cosmos SDK and CometBFT (the Shannon upgrade, June 2025). 5,000+ independent supplier nodes serve relays across 60-69+ blockchains, metered in compute units at $1/billion and settled on-chain in POKT under deflationary tokenomics (PIP-41, 97.5% mint ratio). Grove (grove.city) is the for-profit infrastructure company that operates the largest gateway on the network — rpc.grove.city — and maintains PATH, the open-source Go gateway any operator can run to expose Pocket Network as a single HTTP endpoint. Grove offers free no-API-key per-IP public endpoints per chain (eth.rpc.grove.city, solana.rpc.grove.city, etc.) plus paid portal applications with relay analytics and SLAs. Together they form the canonical decentralized alternative to Alchemy / Infura / QuickNode for serving JSON-RPC, REST, and WebSocket traffic to any public blockchain.
examples:
- key_count: 5
  name: Pocket Network Eth Block Number Example
  slug: pocket-network-eth-block-number-example
- key_count: 5
  name: Pocket Network List Shannon Services Example
  slug: pocket-network-list-shannon-services-example
- key_count: 5
  name: Pocket Network Shannon Latest Block Example
  slug: pocket-network-shannon-latest-block-example
features:
- Shannon protocol — Cosmos SDK + CometBFT chain replacing Morse in June 2025
- 5,000+ independent nodes serving 60-69+ blockchains (EVM, Layer-2s, Cosmos, Solana)
- PATH gateway (Go, MIT) — open-source single-binary gateway for any operator to run
- Grove hosted endpoints — rpc.grove.city per-chain subdomains for portal and public traffic
- Compute-unit metering — $1 = 1B CU, deflationary via POKT burn on every relay (PIP-41)
- On-chain actors — Application, Supplier, Gateway, Validator, Source Owner
- RelayMiner — supplier-side daemon proxying relays with revenue-share splits
- Quality-of-Service scoring inside PATH routes around degraded suppliers automatically
- Public free per-IP endpoints across every supported chain for development
- 99.9% uptime target on Grove public endpoints
- Authenticated portal applications via opaque Application IDs in URL path
- Permissionless service registration — anyone can add a new chain by staking a service
- F-Chains public-data program for non-profit/public-goods consumers
- $1 per billion compute units wholesale, $1 per million relays Grove pay-as-you-go (RELAY2025)
- poktrolld CLI (homebrew-pocketd) for full Cosmos SDK tx/query/keys operations
- Shannon SDK (Go), poktroll-clients-py (Python), shannon-tx-builder (Python)
- Pocketdex (SubQuery) indexer powering Pocket Explorer
- Pocket Network Foundation governance with on-chain PIP proposals
- Available as decentralized RPC backend for Cosmos Keplr chain registry integrations
finops:
- has_sources: true
  method: generated
  name: Pocket Network Finops
  primary_unit: relay
  service_category: Infrastructure (Web3 / RPC)
  slug: pocket-network-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pocket-network.png
json_schemas:
- name: Pocket Network Relay
  property_count: 3
  slug: pocket-network-relay
- name: Pocket Network Shannon Actor
  property_count: 0
  slug: pocket-network-shannon-actor
jsonld:
- class_count: 0
  name: Pocket Network Context
  property_count: 7
  slug: pocket-network-context
layout: provider
modified: '2026-05-25'
name: Pocket Network
nav: Providers
network: true
overview: 'Pocket Network publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Application API, Bank API, Blocks API, and 13 more. Tagged areas include Web3, Blockchain, RPC, Decentralized Infrastructure, and Pocket Network.


  The Pocket Network catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Pocket Network''s developer surface includes authentication, developer portal, documentation, tooling, changelog, engineering blog, getting-started guide, and 52 more developer resources.'
plans:
- name: Pocket Network Plans Pricing
  plan_count: 4
  slug: pocket-network-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Pocket Network Rate Limits
  slug: pocket-network-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Pocket Network — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: pocket-network-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 76
  extends:
  - spectral:oas
  - spectral:asyncapi
  name: Pocket Network API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: pocket-network-rules
score:
  band: developing
  composite: 52.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: base
      contribution: -0.72
      facet: open_source
      score: 45.7
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 67.0
    catalog_earned_first_party: 0.0
    catalog_gap: 48.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 44.7
    contract_governance: 27.3
    contract_quality: 58.5
    developer_ergonomics: 72.6
    discoverability: 62.5
    operational_transparency: 40.5
  open_source:
    applies: true
    score: 45.7
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pocket-network/pocket-network-2026-06-20T191825.png
security:
- kind: authentication
  name: Pocket Network Authentication
  slug: pocket-network-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Pocket Network Domain Security
  slug: pocket-network-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pocket-network
tags:
- Web3
- Blockchain
- RPC
- Decentralized Infrastructure
- Pocket Network
- Grove
- Path
- Shannon
- Cosmos
- POKT
- Decentralized
- Ethereum
- EVM
- Infrastructure
website: https://pocket.network
---
