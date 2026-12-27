---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.2
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: A remote Model Context Protocol endpoint published on aeternity.com and advertised through RFC 9728 protected-resource metadata and RFC 8414 authorization-server metadata. The endpoint is OAuth 2.1 ga
  name: Aeternity MCP Server
  slug: aeternity-mcp-server
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 6
  description: The Accounts API from Aeternity — 7 operation(s) for accounts.
  name: Aeternity Accounts API
  phrasing_intents:
  - id: GetAccountActivities
    intent: List an account's activities
    question: What transactions and AEX9/AEXN activities has an account been involved in?
  - id: GetAex141OwnedTokens
    intent: List an account's AEX141 tokens
    question: Which AEX141 tokens does an account own?
  - id: GetAex9AccountBalances
    intent: Get an account's AEX9 balances
    question: What AEX9 balances does an account hold on the last block?
  - id: GetAccountDexSwaps
    intent: List an account's DEX swaps
    question: Which DEX swaps has an account made?
  - id: GetAccountNameClaims
    intent: List an account's name claims
    question: Which name claims has an account made?
  - id: GetAccountPointees
    intent: List accounts an account points to
    question: Which accounts does an account name point to?
  - id: GetAccountTransactionsCount
    intent: Count an account's transactions
    question: How many transactions has an account made?
  phrasing_ops: 7
  slug: aeternity-accounts-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 3
  description: The Aex141 API from Aeternity — 7 operation(s) for aex141.
  name: Aeternity Aex141 API
  phrasing_intents:
  - id: GetSortedAex141Contracts
    intent: List AEX-141 token contracts
    question: Which AEX-141 token contracts exist on the network?
  - id: GetAex141ContractTemplates
    intent: List templates of an AEX-141 contract
    question: What token templates does an AEX-141 contract support?
  - id: GetAex141TemplateTokens
    intent: List tokens of an AEX-141 template
    question: Which tokens belong to a given AEX-141 template?
  - id: GetAex141ContractTokens
    intent: List token owners of a token contract
    question: Which wallet addresses own tokens on my AEX-141 contract?
  - id: GetAex141TokenOwner
    intent: Get the owner of an AEX-141 token
    question: Who owns a specific AEX-141 token?
  - id: GetAex141ContractTransfers
    intent: List transfers of an AEX-141 contract
    question: Which transfers have happened on an AEX-141 contract?
  - id: GetAex141ByContract
    intent: Get meta-info for an AEX-141 contract
    question: What meta-info and stats are stored for an AEX-141 contract?
  phrasing_ops: 7
  slug: aeternity-aex141-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 2
  description: The Aex9 API from Aeternity — 6 operation(s) for aex9.
  name: Aeternity Aex9 API
  phrasing_intents:
  - id: GetSortedAex9Tokens
    intent: List AEX9 tokens sorted by name or symbol
    question: Which AEX9 tokens exist on Aeternity and how are they sorted?
  - id: GetAex9TokensCount
    intent: Count AEX9 tokens
    question: How many AEX9 tokens are registered?
  - id: GetAex9ContractBalances
    intent: Get AEX9 balances on a contract
    question: What balances are held on an AEX9 contract?
  - id: GetAex9ContractAccountBalance
    intent: Get an AEX9 account balance on a contract
    question: How much AEX9 does a particular account hold on a contract?
  - id: GetAex9ContractAccountBalanceHistory
    intent: Get AEX9 balance history for an account
    question: How has an AEX9 account balance on a contract changed over time?
  - id: GetAex9ByContract
    intent: Get AEX9 creation and meta info by contract
    question: What creation and meta info was recorded for an AEX9 token?
  phrasing_ops: 6
  slug: aeternity-aex9-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Channels API from Aeternity — 2 operation(s) for channels.
  name: Aeternity Channels API
  phrasing_intents:
  - id: GetChannels
    intent: List channels
    question: Which channels are open on my node?
  - id: GetChannel
    intent: Get a channel
    question: What are the details of one channel?
  phrasing_ops: 2
  slug: aeternity-channels-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Contracts API from Aeternity — 3 operation(s) for contracts.
  name: Aeternity Contracts API
  phrasing_intents:
  - id: GetContractCalls
    intent: List contract calls
    question: Which contract calls have been made on my contracts?
  - id: GetContractLogs
    intent: List contract events and logs
    question: What events and logs were emitted by a contract?
  - id: GetContract
    intent: Get a contract's creation info
    question: What creation info is stored for a contract?
  phrasing_ops: 3
  slug: aeternity-contracts-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 2
  description: The Dex API from Aeternity — 2 operation(s) for dex.
  name: Aeternity Dex API
  phrasing_intents:
  - id: GetDexSwaps
    intent: List DEX swap tokens
    question: What swap tokens are available on the DEX?
  - id: GetDexSwapsByContractId
    intent: List swap tokens for a DEX contract
    question: Which swap tokens does a specific DEX contract offer?
  phrasing_ops: 2
  slug: aeternity-dex-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  description: External API
  name: Aeternity External API
  phrasing_intents:
  - id: GetAccountByPubkey
    intent: Get an account by public key
    question: How do I look up an account using its public key?
  - id: GetAccountByPubkeyAndHash
    intent: Get an account's state after a block
    question: How do I see what an account looked like after a particular micro block?
  - id: GetAccountByPubkeyAndHeight
    intent: Get an account's state at a generation height
    question: How do I get an account's nonce at the start of a generation?
  - id: GetAccountNextNonce
    intent: Get an account's next nonce
    question: What nonce will my next transaction use?
  - id: GetPendingAccountTransactionsByPubkey
    intent: List pending transactions for an account
    question: Which transactions for an account are still in the mempool?
  - id: GetAuctionEntryByName
    intent: Look up a naming system auction entry
    question: How do I find the owner of a name in the naming system?
  - id: GetChannelByPubkey
    intent: Get a channel by public key
    question: How do I look up an off-chain payment channel?
  - id: GetContract
    intent: Get a contract's state
    question: How do I read a contract's current state?
  phrasing_ops: 43
  slug: aeternity-external-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  description: The Hyperchain API from Aeternity — 8 operation(s) for hyperchain.
  name: Aeternity Hyperchain API
  phrasing_intents:
  - id: GetEpochs
    intent: List hyperchain epochs
    question: What epochs have been recorded on the hyperchain?
  - id: GetEpochTop
    intent: Get the top hyperchain epoch
    question: What is the most recent epoch on the hyperchain?
  - id: GetSchedules
    intent: List hyperchain schedules
    question: What schedule information is available for the hyperchain?
  - id: GetSchedule
    intent: Get hyperchain schedule for a height
    question: What schedule is set for a given hyperchain height?
  - id: GetValidators
    intent: List hyperchain validators
    question: Who are the validators on the hyperchain?
  - id: GetValidator
    intent: Get hyperchain validator information
    question: What information is held about a hyperchain validator?
  - id: GetValidatorDelegates
    intent: List a validator's delegates
    question: Which delegates belong to a hyperchain validator?
  - id: GetTopValidatorDelegates
    intent: Get a validator's top delegates
    question: What are the top delegates of a hyperchain validator?
  phrasing_ops: 8
  slug: aeternity-hyperchain-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  description: Internal API
  name: Aeternity Internal API
  phrasing_intents:
  - id: GetNodeBeneficiary
    intent: Get the node's beneficiary public key
    question: Which public key receives the node's rewards?
  - id: GetNodePubkey
    intent: Get the node's public key
    question: What is my node's public key?
  - id: PostChannelCloseMutual
    intent: Close a channel mutually
    question: How do I close an off-chain channel with my partner?
  - id: PostChannelCloseSolo
    intent: Close a channel solo
    question: How do I close a channel on my own?
  - id: PostChannelCreate
    intent: Create an off-chain channel
    question: How do I open a state channel with a counterparty?
  - id: PostChannelDeposit
    intent: Deposit into an off-chain channel
    question: How do I add funds to an existing off-chain channel?
  - id: GetChannelsFsmCount
    intent: Count active state channel FSMs
    question: How many off-chain channels are active right now?
  - id: PostChannelSetDelegates
    intent: Set delegates on a channel
    question: How do I change the delegates on an off-chain channel?
  phrasing_ops: 36
  slug: aeternity-internal-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Key Blocks API from Aeternity — 3 operation(s) for key blocks.
  name: Aeternity Key Blocks API
  phrasing_intents:
  - id: GetKeyBlocks
    intent: List key blocks
    question: How do I get the latest key blocks?
  - id: GetKeyBlock
    intent: Get a key block
    question: How do I look up one key block by hash or index?
  - id: GetKeyBlockMicroBlocks
    intent: List micro blocks in a key block
    question: Which micro blocks belong to a key block?
  phrasing_ops: 3
  slug: aeternity-key-blocks-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  description: The Micro Blocks API from Aeternity — 2 operation(s) for micro blocks.
  name: Aeternity Micro Blocks API
  phrasing_intents:
  - id: GetMicroBlock
    intent: Get a micro block
    question: How do I look up a micro block by its hash?
  - id: GetMicroBlockTransactions
    intent: List transactions in a micro block
    question: Which transactions were included in a given micro block?
  phrasing_ops: 2
  slug: aeternity-micro-blocks-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Names API from Aeternity — 9 operation(s) for names.
  name: Aeternity Names API
  phrasing_intents:
  - id: GetNames
    intent: List names
    question: Which names are currently active on the network?
  - id: GetNamesAuctions
    intent: List name auctions
    question: What names are currently up for auction?
  - id: GetNameAuction
    intent: Get a name auction
    question: What are the bids on a specific name auction?
  - id: GetNameAuctionClaims
    intent: List claims on a name auction
    question: Who has claimed a name auction?
  - id: GetNamesCount
    intent: Count active names
    question: How many names are active on the network?
  - id: GetName
    intent: Get a name
    question: What is the current state of a name?
  - id: GetNameClaims
    intent: List claims on a name
    question: Who has claimed a particular name?
  - id: GetNameTransfers
    intent: List transfers of a name
    question: Who has transferred a name over time?
  phrasing_ops: 9
  slug: aeternity-names-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Oracles API from Aeternity — 5 operation(s) for oracles.
  name: Aeternity Oracles API
  phrasing_intents:
  - id: GetOracles
    intent: List oracles
    question: Which oracles are active on the network?
  - id: GetOracle
    intent: Get an oracle
    question: What is the current state of a specific oracle?
  - id: GetOracleExtends
    intent: Get an oracle's extensions
    question: Which oracles does a given oracle extend?
  - id: GetOracleQueries
    intent: List an oracle's queries
    question: What queries have been sent to an oracle?
  - id: GetOracleResponses
    intent: List an oracle's responses
    question: What answers has an oracle returned?
  phrasing_ops: 5
  slug: aeternity-oracles-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 14
  description: The Stats API from Aeternity — 15 operation(s) for stats.
  name: Aeternity Stats API
  phrasing_intents:
  - id: GetStats
    intent: Get overall stats
    question: What overall stats does the middleware report?
  - id: GetActiveAccountsStats
    intent: Get active accounts stats
    question: How many accounts are active on Aeternity right now?
  - id: GetAex9TransfersStats
    intent: Get AEx9 token transfer stats
    question: How many AEx9 token transfers happened?
  - id: GetBlocksStats
    intent: Get block count stats
    question: How many blocks were mined?
  - id: GetContractsStats
    intent: Get created contracts stats
    question: How many contracts were created over time?
  - id: GetDeltaStats
    intent: Get delta stats
    question: What are the delta stats for a generation range?
  - id: GetDifficultyStats
    intent: Get block difficulty stats
    question: What is the total block difficulty?
  - id: GetHashrateStats
    intent: Get block hashrate stats
    question: What is the total block hashrate?
  phrasing_ops: 15
  slug: aeternity-stats-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 1
  description: The Status API from Aeternity — 1 operation(s) for status.
  name: Aeternity Status API
  phrasing_intents:
  - id: GetStatus
    intent: Check middleware and node syncing status
    question: Is the middleware and node currently syncing?
  phrasing_ops: 1
  slug: aeternity-status-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Transactions API from Aeternity — 5 operation(s) for transactions.
  name: Aeternity Transactions API
  phrasing_intents:
  - id: GetTransactions
    intent: List transactions
    question: Which transactions have been sent to a particular contract?
  - id: GetTransactionsCount
    intent: Count transactions
    question: How many transactions have been processed at the latest height?
  - id: GetPendingTransactions
    intent: List pending transactions
    question: What transactions are still pending?
  - id: GetPendingTransactionsCount
    intent: Count pending transactions
    question: How many transactions are pending?
  - id: GetTransaction
    intent: Get a transaction
    question: How do I look up a single transaction by hash?
  phrasing_ops: 5
  slug: aeternity-transactions-api
- baseURL: https://mainnet.aeternity.io/v3
  baseurl_source: declared
  conformant_ops: 0
  description: The Transfers API from Aeternity — 1 operation(s) for transfers.
  name: Aeternity Transfers API
  phrasing_intents:
  - id: GetTransfers
    intent: List transfers
    question: What transfers have been made to or from my account?
  phrasing_ops: 1
  slug: aeternity-transfers-api
artifact_total: 31
asyncapis:
- description: The æternity middleware (ae_mdw) WebSocket subscription stream. Clients subscribe to chain events and receive an asynchronous notification each time one occurs. Every event is published TWICE — once w
  name: Aeternity Middleware WebSocket API
  slug: aeternity-middleware-websocket-asyncapi
common:
- group: company
  title: ''
  type: Website
  url: https://aeternity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.aeternity.com/aeternity-developer-tools
- group: docs
  title: ''
  type: Documentation
  url: https://docs.aeternity.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.aeternity.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.aeternity.com/aeternity-developer-tools/quick-start-guide
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aeternity
- group: company
  title: ''
  type: Blog
  url: https://blog.aeternity.com/
- group: operate
  title: ''
  type: Support
  url: https://forum.aeternity.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aeternity.com/legal-privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aeternity.com/legal-privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.aeternity.io/
- group: design
  href: https://artifacts.apis.io/aeternity/lifecycle/aeternity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aeternity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aeternity/changelog/aeternity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/aeternity-changelog.yml
- group: build
  href: https://artifacts.apis.io/aeternity/packages/aeternity-packages.yml
  title: ''
  type: Packages
  url: packages/aeternity-packages.yml
- group: build
  href: https://artifacts.apis.io/aeternity/packages/aeternity-packages.yml
  title: ''
  type: SDKs
  url: packages/aeternity-packages.yml
- group: build
  href: https://artifacts.apis.io/aeternity/cli/aeternity-cli.yml
  title: ''
  type: CLI
  url: cli/aeternity-cli.yml
- group: start
  href: https://artifacts.apis.io/aeternity/sandbox/aeternity-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/aeternity-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/aeternity/llms/aeternity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aeternity-llms.txt
- group: agent
  href: https://artifacts.apis.io/aeternity/well-known/aeternity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aeternity-well-known.yml
- group: design
  href: https://artifacts.apis.io/aeternity/conformance/aeternity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aeternity-conformance.yml
- group: auth
  href: https://artifacts.apis.io/aeternity/security/aeternity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aeternity-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/aeternity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/aeternity/scopes/aeternity-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aeternity-scopes.yml
- group: operate
  href: https://artifacts.apis.io/aeternity/rate-limits/aeternity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aeternity-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aeternity/plans/aeternity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aeternity-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/aeternity/authentication/aeternity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aeternity-authentication.yml
- group: design
  href: https://artifacts.apis.io/aeternity/conventions/aeternity-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aeternity-conventions.yml
- group: design
  href: https://artifacts.apis.io/aeternity/conventions/aeternity-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aeternity-conventions.yml
- group: design
  href: https://artifacts.apis.io/aeternity/errors/aeternity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aeternity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aeternity/data-model/aeternity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aeternity-data-model.yml
- group: agent
  href: https://artifacts.apis.io/aeternity/mcp/aeternity-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aeternity-mcp.yml
- group: docs
  href: https://artifacts.apis.io/aeternity/asyncapi/aeternity-middleware-websocket-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/aeternity-middleware-websocket-asyncapi.yml
- group: other
  href: https://artifacts.apis.io/aeternity/overlays/aeternity-node-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeternity-node-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeternity/overlays/aeternity-middleware-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/aeternity-middleware-overlay.yaml
- group: other
  href: https://artifacts.apis.io/aeternity/privacy/aeternity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aeternity-privacy-policy.yml
created: '2026-09-12'
description: 'æternity is an open-source layer-1 blockchain platform, launched in 2018 and stewarded by the Aeternity Foundation, whose protocol ships two public, unauthenticated HTTP APIs: the æternity node API (OpenAPI 3.0, 79 operations across chain, transaction, account, contract, oracle, naming-system, state-channel and node-operator surfaces) and the æternity Middleware (ae_mdw) API (OpenAPI 3.0, 76 REST operations plus an open GraphQL endpoint with 85 query fields and a WebSocket subscription stream). The platform adds the Sophia smart-contract language, the FATE virtual machine, state channels, protocol-native oracles, the æternity Naming System (AENS) and Hyperchains, and is consumed through first-party JavaScript/TypeScript, CLI and calldata SDKs published to npm, plus the æScan explorer, ÆStudio IDE and Superhero wallet/DEX.'
finops:
- has_sources: true
  method: derived
  name: Aeternity Finops
  primary_unit: ''
  service_category: ''
  slug: aeternity-finops
  template: true
image: https://aeternity.com/wp-content/uploads/2022/05/aeternity-social-thumb.webp
layout: provider
mcp_servers:
- description: Remote MCP server at aeternity.com requiring OAuth.
  name: Aeternity MCP Server
  slug: aeternity-mcp-server
modified: '2026-09-12'
name: Aeternity
nav: Providers
network: true
overview: 'Aeternity publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Accounts API, Aex141 API, Aex9 API, and 15 more. Tagged areas include Blockchain, Layer 1, Smart Contracts, Cryptocurrency, and Web3.


  The Aeternity catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Aeternity''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, changelog, CLI, and 28 more developer resources.'
plans:
- name: Aeternity Plans Pricing
  plan_count: 0
  slug: aeternity-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 6
  name: Aeternity Rate Limits
  slug: aeternity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Aeternity API Rules
  rule_count: 57
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 15
  slug: aeternity-rules
scopes:
- name: Aeternity Scopes
  scope_count: 1
  slug: aeternity-scopes
  summary_line: 1 scope · authorization_code
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.3
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 57.0
    developer_ergonomics: 80.8
    discoverability: 80.0
    operational_transparency: 61.9
  previous_composite: 54.3
  provenance:
    conformance: derived
    contracts:
      callable: 88.2
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: site-plugin
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aeternity/aeternity-2026-10-11T093003.png
security:
- kind: authentication
  name: Aeternity Authentication
  slug: aeternity-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Aeternity Domain Security
  slug: aeternity-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: aeternity-inspect-token-contract
  slug: aeternity-inspect-token-contract
  url: https://artifacts.apis.io/aeternity/skills/aeternity-inspect-token-contract.md
- name: aeternity-read-account-history
  slug: aeternity-read-account-history
  url: https://artifacts.apis.io/aeternity/skills/aeternity-read-account-history.md
- name: aeternity-submit-transaction
  slug: aeternity-submit-transaction
  url: https://artifacts.apis.io/aeternity/skills/aeternity-submit-transaction.md
- name: aeternity-watch-chain-events
  slug: aeternity-watch-chain-events
  url: https://artifacts.apis.io/aeternity/skills/aeternity-watch-chain-events.md
slug: aeternity
tags:
- Blockchain
- Layer 1
- Smart Contracts
- Cryptocurrency
- Web3
- Distributed Ledger
- Open Source
- GraphQL
- State Channels
- Oracle
- Naming System
- Developer Tools
- Real-Time
website: https://aeternity.com/
---
