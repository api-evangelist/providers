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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Zerion Agentic Access
  operation_count: 39
  slug: zerion-agentic-access
  summary_line: 39 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to chains, such as list all chains.
  name: Zerion Chains API
  phrasing_intents:
  - id: listChains
    intent: List all supported chains
    question: Which blockchains does Zerion support?
  - id: getChainById
    intent: Get a chain by ID
    question: How do I look up a single blockchain by its ID?
  phrasing_ops: 2
  slug: zerion-chains-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to decentralized applications, such as list them all, search or get by ID.
  name: Zerion Dapps API
  phrasing_intents:
  - id: listDApps
    intent: List DeFi and NFT dApps
    question: Which DeFi and NFT dApps are available on Zerion?
  - id: getDAppByID
    intent: Get a dApp by ID
    question: How do I look up one dApp by its ID?
  phrasing_ops: 2
  slug: zerion-dapps-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to fungible assets, such as list them all, search or get by ID.
  name: Zerion Fungibles API
  phrasing_intents:
  - id: listFungibles
    intent: List fungible assets
    question: Which ERC-20 tokens are supported on Zerion?
  - id: getFungibleById
    intent: Get a fungible asset
    question: What is the price and decimals of a specific token?
  - id: getFungibleChart
    intent: Get a price chart for a fungible
    question: Can I see a token's price history over a period?
  - id: getFungibleByImplementation
    intent: Get a fungible by its contract
    question: Can I find a token by its contract address on a chain?
  - id: getFungibleChartByImplementation
    intent: Get a price chart for a fungible
    question: How has a token's price changed over time on Zerion?
  phrasing_ops: 5
  slug: zerion-fungibles-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to gas.
  name: Zerion Gas API
  phrasing_intents:
  - id: listGasPrices
    intent: Get real-time gas prices across chains
    question: How much is gas right now on each supported blockchain?
  phrasing_ops: 1
  slug: zerion-gas-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to subscriptions to transactions.
  name: Zerion subscriptions to transactions API
  phrasing_intents:
  - id: findWalletTransactionsSubscription
    intent: List transaction subscriptions
    question: Which wallet transaction subscriptions do I have set up?
  - id: createSubscriptionWalletTransactions
    intent: Subscribe to wallet transactions
    question: How do I get notified of new transactions on a wallet?
  - id: GetWalletTransactionsSubscription
    intent: Get a transaction subscription
    question: What addresses and chains does a transaction subscription cover?
  - id: DeleteWalletTransactionsSubscription
    intent: Delete a transaction subscription
    question: How do I stop a transaction subscription?
  - id: GetSubscribedWalletsInSubscription
    intent: List wallets in a transaction subscription
    question: Which wallets are covered by a transaction subscription?
  - id: PatchSubscribedWalletsInSubscription
    intent: Add or remove wallets in a subscription
    question: Can I add a wallet to an existing transaction subscription?
  - id: ReplaceSubscribedWalletsInSubscription
    intent: Replace wallets in a transaction subscription
    question: How do I replace the wallets in a transaction subscription?
  - id: GetSubscribedWalletsCountInSubscription
    intent: Count wallets in a transaction subscription
    question: How many wallets does a transaction subscription cover?
  phrasing_ops: 12
  slug: zerion-subscriptions-to-transactions-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to swapping and bridging assets.
  name: Zerion Swap API
  phrasing_intents:
  - id: swapQuotes
    intent: Get swap and bridge quotes
    question: Which liquidity sources offer the best price to swap token A into token B on a chain?
  - id: swapFungibles
    intent: List tokens available for bridging
    question: Which tokens can I bridge from chain A to chain B?
  phrasing_ops: 2
  slug: zerion-swap-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations on a wallet set — aggregated portfolio data across at most one EVM address and one Solana address queried together.
  name: Zerion wallet sets API
  phrasing_intents:
  - id: getWalletSetChart
    intent: Chart a wallet set's balance over time
    question: How has a group of wallets performed in value over a period?
  - id: getWalletSetPNL
    intent: Get a wallet set's profit and loss
    question: What is the unrealized and realized PnL of a wallet set?
  - id: getWalletSetPortfolio
    intent: Get a portfolio overview for several wallets
    question: How do I get a combined portfolio for a group of wallet addresses?
  - id: listWalletSetPositions
    intent: List a wallet set's positions
    question: Which tokens and positions does a wallet set hold?
  - id: listWalletSetTransactions
    intent: List a wallet set's transactions
    question: What transactions has a wallet set made?
  phrasing_ops: 5
  slug: zerion-wallet-sets-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to wallets, such as portfolio charts, positions, and transactions.
  name: Zerion Wallets API
  phrasing_intents:
  - id: getWalletChart
    intent: Get a wallet balance chart over time
    question: Can I chart a wallet's balance over a period like a week or month?
  - id: getWalletPNL
    intent: Get a wallet's profit and loss
    question: What is a wallet's unrealized and realized PnL?
  - id: getWalletPortfolio
    intent: Get the portfolio of a web3 wallet
    question: What does a wallet hold across EVM and Solana chains?
  - id: listWalletPositions
    intent: List a wallet's fungible positions
    question: Which tokens and LP positions does a wallet hold?
  - id: listWalletTransactions
    intent: List a wallet's transactions
    question: What transactions has a wallet made recently?
  - id: listWalletNFTPositions
    intent: List a wallet's NFT positions
    question: Which NFTs does a wallet hold?
  - id: listWalletNFTCollections
    intent: List a wallet's NFT collections
    question: Which NFT collections does a wallet own?
  - id: getWalletNftPortfolio
    intent: Get a wallet's NFT portfolio overview
    question: What is a wallet's NFT portfolio worth?
  phrasing_ops: 8
  slug: zerion-wallets-api
- baseURL: https://api.zerion.io
  baseurl_source: declared
  description: Operations related to non fungible assets, such list them, search or get by ID.
  name: Zerion Nfts API
  phrasing_intents:
  - id: listNFTs
    intent: List NFTs
    question: Which NFTs are held by a wallet?
  - id: getNFTById
    intent: Get an NFT by ID
    question: What are the details of a single NFT?
  phrasing_ops: 2
  slug: zerion-nfts-api
arazzos:
- description: Create a transaction webhook subscription for a set of wallets, confirm it, then verify the watched-wallet count.
  name: Zerion wallet activity subscription
  slug: zerion-wallet-activity-subscription.arazzo
- description: Pull a wallet's portfolio, positions, transaction history, and PnL in one flow.
  name: Zerion wallet overview
  slug: zerion-wallet-overview.arazzo
artifact_total: 43
asyncapis:
- description: ''
  name: Zerion Transactions Webhooks
  slug: zerion-transactions-webhooks
collections:
- collection_type: postman
  name: REST chains API
  slug: postman-zerion-chains-api
- collection_type: postman
  name: REST chains dapps API
  slug: postman-zerion-dapps-api
- collection_type: postman
  name: REST chains fungibles API
  slug: postman-zerion-fungibles-api
- collection_type: postman
  name: REST chains gas API
  slug: postman-zerion-gas-api
- collection_type: postman
  name: REST chains nfts API
  slug: postman-zerion-nfts-api
- collection_type: postman
  name: REST chains subscriptions to transactions API
  slug: postman-zerion-subscriptions-to-transactions-api
- collection_type: postman
  name: REST chains swap API
  slug: postman-zerion-swap-api
- collection_type: postman
  name: REST chains wallet sets API
  slug: postman-zerion-wallet-sets-api
- collection_type: postman
  name: REST chains wallets API
  slug: postman-zerion-wallets-api
- collection_type: open
  name: REST chains API
  slug: open-zerion-chains-api
- collection_type: open
  name: REST chains dapps API
  slug: open-zerion-dapps-api
- collection_type: open
  name: REST chains fungibles API
  slug: open-zerion-fungibles-api
- collection_type: open
  name: REST chains gas API
  slug: open-zerion-gas-api
- collection_type: open
  name: REST chains nfts API
  slug: open-zerion-nfts-api
- collection_type: open
  name: REST chains subscriptions to transactions API
  slug: open-zerion-subscriptions-to-transactions-api
- collection_type: open
  name: REST chains swap API
  slug: open-zerion-swap-api
- collection_type: open
  name: REST chains wallet sets API
  slug: open-zerion-wallet-sets-api
- collection_type: open
  name: REST chains wallets API
  slug: open-zerion-wallets-api
common:
- group: auth
  href: https://artifacts.apis.io/zerion/security/zerion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerion-domain-security.yml
- group: other
  href: https://artifacts.apis.io/zerion/capabilities/zerion-capability-edges.yml
  title: Zerion Business Capability Map
  type: CapabilityMap
  url: capabilities/zerion-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.zerion.io/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/zerion/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.zerion.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.zerion.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.zerion.io/api-reference/wallets/get-wallet-portfolio
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.zerion.io/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.zerion.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.zerion.io
- group: company
  title: ''
  type: Blog
  url: https://zerion.io/blog/tag/zerion-api/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeriontech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zerion.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zerion.io/privacy
- group: auth
  href: https://artifacts.apis.io/zerion/authentication/zerion-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zerion-authentication.yml
- group: build
  href: https://artifacts.apis.io/zerion/packages/zerion-packages.yml
  title: ''
  type: Packages
  url: packages/zerion-packages.yml
- group: build
  href: https://artifacts.apis.io/zerion/packages/zerion-packages.yml
  title: ''
  type: SDKs
  url: packages/zerion-packages.yml
- group: build
  href: https://artifacts.apis.io/zerion/cli/zerion-cli.yml
  title: ''
  type: CLI
  url: cli/zerion-cli.yml
- group: agent
  href: https://artifacts.apis.io/zerion/mcp/zerion-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zerion-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zerion/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zerion/llms/zerion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zerion-llms.txt
- group: agent
  href: https://artifacts.apis.io/zerion/well-known/zerion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zerion-well-known.yml
- group: design
  href: https://artifacts.apis.io/zerion/conventions/zerion-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zerion-conventions.yml
- group: design
  href: https://artifacts.apis.io/zerion/errors/zerion-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zerion-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zerion/lifecycle/zerion-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zerion-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zerion/changelog/zerion-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zerion-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.zerion.io/changelog
- group: design
  href: https://artifacts.apis.io/zerion/conformance/zerion-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zerion-conformance.yml
- group: design
  href: https://artifacts.apis.io/zerion/data-model/zerion-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zerion-data-model.yml
- group: auth
  href: https://artifacts.apis.io/zerion/security/zerion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zerion-domain-security.yml
- group: design
  href: https://artifacts.apis.io/zerion/asyncapi/zerion-transactions-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zerion-transactions-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zerion/agentic-access/zerion-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zerion-agentic-access.yml
- group: other
  href: https://artifacts.apis.io/zerion/overlays/zerion-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zerion-api-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/zerion/rate-limits/zerion-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zerion-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zerion/plans/zerion-plans.yml
  title: ''
  type: Plans
  url: plans/zerion-plans.yml
- group: design
  href: https://artifacts.apis.io/zerion/arazzo/zerion-wallet-overview.arazzo.yml
  title: Zerion wallet overview
  type: Arazzo
  url: arazzo/zerion-wallet-overview.arazzo.yml
- group: design
  href: https://artifacts.apis.io/zerion/arazzo/zerion-wallet-activity-subscription.arazzo.yml
  title: Zerion wallet activity subscription
  type: Arazzo
  url: arazzo/zerion-wallet-activity-subscription.arazzo.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zeriontech/zerion-ai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zeriontech/zerion-api-migration
created: '2026-07-17'
description: Zerion is an Ethereum and Solana wallet and developer platform focused on making onchain data easy to use. The Zerion API delivers clean, normalized wallet data, token analytics, DeFi positions, transaction history, PnL, NFTs, gas prices, swap and bridge quotes, and real-time transaction webhooks across EVM chains and Solana. The same infrastructure powers the Zerion wallet app used by millions. It is a JSON:API REST service with HTTP Basic (API key) authentication plus pay-per-request x402 (Base/Solana USDC) and MPP (Tempo USDC) options aimed at AI agents, an open-source CLI, six packaged agent skills, a hosted MCP server, and Kafka streaming for high-throughput pipelines.
finops:
- has_sources: true
  method: derived
  name: Zerion Finops
  primary_unit: ''
  service_category: ''
  slug: zerion-finops
  template: true
image: https://developers.zerion.io/logo/dark.svg
layout: provider
mcp_servers:
- description: Official hosted Model Context Protocol server exposing the full Zerion API documentation and OpenAPI spec to AI tools. Once connected, an assistant can search the docs and spec in real time while gene
  name: Zerion MCP Server
  slug: zerion-api
modified: '2026-07-21'
name: Zerion
nav: Providers
network: true
overview: 'Zerion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Chains API, Dapps API, Fungibles API, and 6 more. Tagged areas include Company, Web3, Blockchain, Cryptocurrency, and DeFi.


  The Zerion catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zerion''s developer surface includes documentation, API reference, getting-started guide, pricing, signup flow, engineering blog, authentication, and 32 more developer resources.'
plans:
- name: Zerion Plans
  plan_count: 5
  slug: zerion-plans
random_paper: 23
rate_limits:
- limit_count: 5
  name: Zerion Rate Limits
  slug: zerion-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Zerion API Rules
  rule_count: 61
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 8
  slug: zerion-rules
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 19.5
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.19
  coverage:
    artifact_dirs: 38
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 67.9
    developer_ergonomics: 70.3
    discoverability: 75.0
    operational_transparency: 61.9
  previous_composite: 60.2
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
    regime: Payments
    regime_id: payments
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zerion/zerion-2026-08-17T083053.png
security:
- kind: authentication
  name: Zerion Authentication
  slug: zerion-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Zerion Domain Security
  slug: zerion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Read a wallet NFT portfolio
  slug: zerion-nft-portfolio
  url: https://artifacts.apis.io/zerion/skills/zerion-nft-portfolio.md
- name: Get swap and bridge quotes
  slug: zerion-swap-and-bridge
  url: https://artifacts.apis.io/zerion/skills/zerion-swap-and-bridge.md
- name: Fetch and interpret wallet transaction history
  slug: zerion-transaction-history
  url: https://artifacts.apis.io/zerion/skills/zerion-transaction-history.md
- name: Subscribe to real-time wallet activity webhooks
  slug: zerion-wallet-activity-webhooks
  url: https://artifacts.apis.io/zerion/skills/zerion-wallet-activity-webhooks.md
- name: Read a wallet portfolio and PnL
  slug: zerion-wallet-portfolio
  url: https://artifacts.apis.io/zerion/skills/zerion-wallet-portfolio.md
slug: zerion
tags:
- Company
- Web3
- Blockchain
- Cryptocurrency
- DeFi
- Wallets
- NFT
- Ethereum
- Solana
- Portfolio
- On-Chain Data
- Transaction
website: https://www.zerion.io/
---
