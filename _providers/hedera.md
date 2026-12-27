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
    agent_card: false
    agent_skills: partial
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hedera Agentic Access
  operation_count: 48
  slug: hedera-agentic-access
  summary_line: 48 operations · 1 acting
api_count: 1
apis:
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 1
  description: The accounts object represents the information associated with an account entity and returns a list of account information.The accounts list endpoint is cached and not updated as frequently as the acc
  name: Hedera Accounts API
  slug: hedera-accounts-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  description: The airdrops API from Hedera — 2 operation(s) for airdrops.
  name: Hedera Airdrops API
  slug: hedera-airdrops-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 1
  description: The balance object represents the balance of accounts on the Hedera network.
  name: Hedera Balances API
  slug: hedera-balances-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 0
  description: The blocks API from Hedera — 2 operation(s) for blocks.
  name: Hedera Blocks API
  slug: hedera-blocks-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 2
  description: The contracts objects represents the information associated with contract entities.The contracts list endpoint is cached and not updated as frequently as the contract lookup by a specific ID endpoint.
  name: Hedera Contracts API
  slug: hedera-contracts-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 4
  description: The network API from Hedera — 6 operation(s) for network.
  name: Hedera Network API
  slug: hedera-network-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 2
  description: The schedules object represents the information associated with a schedule entity.The schedules list endpoints is cached and not updated as frequently as the schedule lookup by a specific ID endpoint.
  name: Hedera Schedules API
  slug: hedera-schedules-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 4
  description: The tokens object represents the information associated with a token entity and returns a list of token information.The tokens list endpoint is cached and not updated as frequently as the token lookup
  name: Hedera Tokens API
  slug: hedera-tokens-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  description: The topics object represents the information associated with a topic entity and returns topic messages information.
  name: Hedera Topics API
  slug: hedera-topics-api
- baseURL: https://mainnet.mirrornode.hedera.com
  baseurl_source: declared
  conformant_ops: 2
  description: The transaction object represents the transactions processed on the Hedera network.
  name: Hedera Transactions API
  slug: hedera-transactions-api
artifact_total: 219
collections:
- collection_type: open
  name: Mirror Node REST accounts API
  slug: open-hedera-accounts-api
- collection_type: open
  name: Mirror Node REST accounts airdrops API
  slug: open-hedera-airdrops-api
- collection_type: open
  name: Mirror Node REST accounts balances API
  slug: open-hedera-balances-api
- collection_type: open
  name: Mirror Node REST accounts blocks API
  slug: open-hedera-blocks-api
- collection_type: open
  name: Mirror Node REST accounts contracts API
  slug: open-hedera-contracts-api
- collection_type: open
  name: Mirror Node REST accounts network API
  slug: open-hedera-network-api
- collection_type: open
  name: Mirror Node REST accounts schedules API
  slug: open-hedera-schedules-api
- collection_type: open
  name: Mirror Node REST accounts tokens API
  slug: open-hedera-tokens-api
- collection_type: open
  name: Mirror Node REST accounts topics API
  slug: open-hedera-topics-api
- collection_type: open
  name: Mirror Node REST accounts transactions API
  slug: open-hedera-transactions-api
common:
- group: commercial
  href: https://artifacts.apis.io/hedera/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/hedera/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hedera/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.hedera.com/
- group: agent
  href: https://artifacts.apis.io/hedera/agentic-access/hedera-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hedera-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hedera/security/hedera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hedera-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://portal.hedera.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hedera.com/hedera
- group: build
  title: ''
  type: GitHub
  url: https://github.com/hashgraph
- group: other
  title: ''
  type: MirrorNodeSource
  url: https://github.com/hiero-ledger/hiero-mirror-node
- group: company
  title: ''
  type: Blog
  url: https://hedera.com/blog
- group: other
  title: ''
  type: Fees
  url: https://hedera.com/fees
- group: operate
  title: ''
  type: Status
  url: https://status.hedera.com
- group: operate
  title: ''
  type: Discord
  url: https://hedera.com/discord
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/hedera
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/hashgraph
- group: learn
  title: ''
  type: YouTube
  url: https://youtube.com/hederahashgraph
- group: other
  title: ''
  type: Foundation
  url: https://hedera.foundation
- group: other
  title: ''
  type: Governance
  url: https://hederacouncil.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hedera.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hedera.com/privacy
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://agentic-testnet-mcp.hedera.com/mcp
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://docs.hedera.com/hedera/open-source-solutions/ai-studio-on-hedera/hosted-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hedera-dev/hedera-skills
- group: commercial
  href: https://artifacts.apis.io/hedera/terms/hedera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hedera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hedera/privacy/hedera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hedera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hedera/eligibility/hedera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hedera-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/hedera/data-license/hedera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hedera-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hedera-dev/agentic-hedgefund
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hedera-dev/tutorial-ai-treasury-management
created: '2026-06-13'
description: Hedera is an enterprise-grade public distributed ledger platform built for the digital economy and governed by a council of leading global institutions. The Hedera Mirror Node REST API provides read-only access to historical network data including transactions, accounts, tokens, NFTs, smart contracts, consensus topics, blocks, schedules, and network-level information. The public API requires no authentication and supports mainnet, testnet, and previewnet environments.
examples:
- key_count: 8
  name: Contractcall
  slug: contractCall
- key_count: 8
  name: Estimatefees
  slug: estimateFees
- key_count: 8
  name: Getaccount
  slug: getAccount
- key_count: 8
  name: Getaccounts
  slug: getAccounts
- key_count: 8
  name: Getbalances
  slug: getBalances
- key_count: 8
  name: Getblock
  slug: getBlock
- key_count: 8
  name: Getblocks
  slug: getBlocks
- key_count: 8
  name: Getcontract
  slug: getContract
- key_count: 8
  name: Getcontractactions
  slug: getContractActions
- key_count: 8
  name: Getcontractlogsbycontractid
  slug: getContractLogsByContractId
- key_count: 8
  name: Getcontractopcodes
  slug: getContractOpcodes
- key_count: 8
  name: Getcontractresultbyidandtimestamp
  slug: getContractResultByIdAndTimestamp
- key_count: 8
  name: Getcontractresultbytransactionidorhash
  slug: getContractResultByTransactionIdOrHash
- key_count: 8
  name: Getcontractresultsbycontractid
  slug: getContractResultsByContractId
- key_count: 8
  name: Getcontractstate
  slug: getContractState
- key_count: 8
  name: Getcontracts
  slug: getContracts
- key_count: 8
  name: Getcontractslogs
  slug: getContractsLogs
- key_count: 8
  name: Getcontractsresults
  slug: getContractsResults
- key_count: 8
  name: Getcryptoallowances
  slug: getCryptoAllowances
- key_count: 8
  name: Gethookstorage
  slug: getHookStorage
- key_count: 8
  name: Gethooks
  slug: getHooks
- key_count: 8
  name: Getnetworkexchangerate
  slug: getNetworkExchangeRate
- key_count: 8
  name: Getnetworkfees
  slug: getNetworkFees
- key_count: 8
  name: Getnetworknodes
  slug: getNetworkNodes
- key_count: 8
  name: Getnetworkstake
  slug: getNetworkStake
- key_count: 8
  name: Getnetworksupply
  slug: getNetworkSupply
- key_count: 8
  name: Getnft
  slug: getNft
- key_count: 8
  name: Getnftallowances
  slug: getNftAllowances
- key_count: 8
  name: Getnfttransactions
  slug: getNftTransactions
- key_count: 8
  name: Getnfts
  slug: getNfts
- key_count: 8
  name: Getnftsbyaccountid
  slug: getNftsByAccountId
- key_count: 8
  name: Getoutstandingtokenairdrops
  slug: getOutstandingTokenAirdrops
- key_count: 8
  name: Getpendingtokenairdrops
  slug: getPendingTokenAirdrops
- key_count: 8
  name: Getregisterednodes
  slug: getRegisteredNodes
- key_count: 8
  name: Getschedule
  slug: getSchedule
- key_count: 8
  name: Getschedules
  slug: getSchedules
- key_count: 8
  name: Getstakingrewards
  slug: getStakingRewards
- key_count: 8
  name: Gettoken
  slug: getToken
- key_count: 8
  name: Gettokenallowances
  slug: getTokenAllowances
- key_count: 8
  name: Gettokenbalances
  slug: getTokenBalances
- key_count: 8
  name: Gettokens
  slug: getTokens
- key_count: 8
  name: Gettokensbyaccountid
  slug: getTokensByAccountId
- key_count: 8
  name: Gettopic
  slug: getTopic
- key_count: 8
  name: Gettopicmessagebyidandsequencenumber
  slug: getTopicMessageByIdAndSequenceNumber
- key_count: 8
  name: Gettopicmessagebytimestamp
  slug: getTopicMessageByTimestamp
- key_count: 8
  name: Gettopicmessages
  slug: getTopicMessages
- key_count: 8
  name: Gettransaction
  slug: getTransaction
- key_count: 8
  name: Gettransactions
  slug: getTransactions
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hedera.png
json_schemas:
- name: AccessList
  property_count: 2
  slug: AccessList
- name: AccountAlias
  property_count: 0
  slug: AccountAlias
- name: AccountBalance
  property_count: 3
  slug: AccountBalance
- name: AccountBalanceTransactions
  property_count: 2
  slug: AccountBalanceTransactions
- name: AccountInfo
  property_count: 18
  slug: AccountInfo
- name: Accounts
  property_count: 0
  slug: Accounts
- name: AccountsResponse
  property_count: 2
  slug: AccountsResponse
- name: Alias
  property_count: 0
  slug: Alias
- name: Allowance
  property_count: 5
  slug: Allowance
- name: AssessedCustomFee
  property_count: 4
  slug: AssessedCustomFee
- name: AuthorizationList
  property_count: 6
  slug: AuthorizationList
- name: Balance
  property_count: 3
  slug: Balance
- name: BalancesResponse
  property_count: 3
  slug: BalancesResponse
- name: Block
  property_count: 10
  slug: Block
- name: Blocks
  property_count: 0
  slug: Blocks
- name: BlocksResponse
  property_count: 2
  slug: BlocksResponse
- name: Bloom
  property_count: 0
  slug: Bloom
- name: ChunkInfo
  property_count: 3
  slug: ChunkInfo
- name: ConsensusCustomFees
  property_count: 2
  slug: ConsensusCustomFees
- name: Contract
  property_count: 16
  slug: Contract
- name: ContractAction
  property_count: 17
  slug: ContractAction
- name: ContractActions
  property_count: 0
  slug: ContractActions
- name: ContractActionsResponse
  property_count: 2
  slug: ContractActionsResponse
- name: ContractCallRequest
  property_count: 8
  slug: ContractCallRequest
- name: ContractCallResponse
  property_count: 1
  slug: ContractCallResponse
- name: ContractLog
  property_count: 6
  slug: ContractLog
- name: ContractLogTopics
  property_count: 0
  slug: ContractLogTopics
- name: ContractLogs
  property_count: 0
  slug: ContractLogs
- name: ContractLogsResponse
  property_count: 2
  slug: ContractLogsResponse
- name: ContractResponse
  property_count: 2
  slug: ContractResponse
- name: ContractResult
  property_count: 33
  slug: ContractResult
- name: ContractResultDetails
  property_count: 20
  slug: ContractResultDetails
- name: ContractResultLog
  property_count: 6
  slug: ContractResultLog
- name: ContractResultLogs
  property_count: 0
  slug: ContractResultLogs
- name: ContractResultStateChange
  property_count: 5
  slug: ContractResultStateChange
- name: ContractResultStateChanges
  property_count: 0
  slug: ContractResultStateChanges
- name: ContractResults
  property_count: 0
  slug: ContractResults
- name: ContractResultsResponse
  property_count: 2
  slug: ContractResultsResponse
- name: ContractState
  property_count: 5
  slug: ContractState
- name: ContractStateResponse
  property_count: 2
  slug: ContractStateResponse
- name: Contracts
  property_count: 0
  slug: Contracts
- name: ContractsResponse
  property_count: 2
  slug: ContractsResponse
- name: CryptoAllowance
  property_count: 2
  slug: CryptoAllowance
- name: CryptoAllowances
  property_count: 0
  slug: CryptoAllowances
- name: CryptoAllowancesResponse
  property_count: 2
  slug: CryptoAllowancesResponse
- name: CustomFeeLimit
  property_count: 3
  slug: CustomFeeLimit
- name: CustomFees
  property_count: 4
  slug: CustomFees
- name: EntityId
  property_count: 0
  slug: EntityId
- name: EntityIdQuery
  property_count: 0
  slug: EntityIdQuery
- name: Error
  property_count: 1
  slug: Error
- name: EthereumHash
  property_count: 0
  slug: EthereumHash
- name: EvmAddress
  property_count: 0
  slug: EvmAddress
- name: EvmAddressNullable
  property_count: 0
  slug: EvmAddressNullable
- name: EvmAddressWithShardRealm
  property_count: 0
  slug: EvmAddressWithShardRealm
- name: ExchangeRate
  property_count: 3
  slug: ExchangeRate
- name: FeeEstimate
  property_count: 2
  slug: FeeEstimate
- name: FeeEstimateMode
  property_count: 0
  slug: FeeEstimateMode
- name: FeeEstimateNetwork
  property_count: 2
  slug: FeeEstimateNetwork
- name: FeeEstimateResponse
  property_count: 5
  slug: FeeEstimateResponse
- name: FeeExtra
  property_count: 6
  slug: FeeExtra
- name: FixedCustomFee
  property_count: 3
  slug: FixedCustomFee
- name: FixedFee
  property_count: 4
  slug: FixedFee
- name: FractionalFee
  property_count: 7
  slug: FractionalFee
- name: HederaHash
  property_count: 0
  slug: HederaHash
- name: Hook
  property_count: 9
  slug: Hook
- name: HookStorage
  property_count: 3
  slug: HookStorage
- name: HooksResponse
  property_count: 2
  slug: HooksResponse
- name: HooksStorageResponse
  property_count: 4
  slug: HooksStorageResponse
- name: Key
  property_count: 2
  slug: Key
- name: Links
  property_count: 1
  slug: Links
- name: LogTopicQueryParam
  property_count: 0
  slug: LogTopicQueryParam
- name: NetworkExchangeRateSetResponse
  property_count: 3
  slug: NetworkExchangeRateSetResponse
- name: NetworkFee
  property_count: 2
  slug: NetworkFee
- name: NetworkFees
  property_count: 0
  slug: NetworkFees
- name: NetworkFeesResponse
  property_count: 2
  slug: NetworkFeesResponse
- name: NetworkNode
  property_count: 20
  slug: NetworkNode
- name: NetworkNodes
  property_count: 0
  slug: NetworkNodes
- name: NetworkNodesResponse
  property_count: 2
  slug: NetworkNodesResponse
- name: NetworkStakeResponse
  property_count: 14
  slug: NetworkStakeResponse
- name: NetworkSupplyResponse
  property_count: 3
  slug: NetworkSupplyResponse
- name: Nft
  property_count: 9
  slug: Nft
- name: NftAllowance
  property_count: 5
  slug: NftAllowance
- name: NftAllowances
  property_count: 0
  slug: NftAllowances
- name: NftAllowancesResponse
  property_count: 2
  slug: NftAllowancesResponse
- name: NftTransactionHistory
  property_count: 2
  slug: NftTransactionHistory
- name: NftTransactionTransfer
  property_count: 7
  slug: NftTransactionTransfer
- name: Nfts
  property_count: 2
  slug: Nfts
- name: Opcode
  property_count: 9
  slug: Opcode
- name: OpcodesResponse
  property_count: 6
  slug: OpcodesResponse
- name: PositiveNumber
  property_count: 0
  slug: PositiveNumber
- name: RegisteredBlockNodeApi
  property_count: 0
  slug: RegisteredBlockNodeApi
- name: RegisteredBlockNodeEndpoint
  property_count: 1
  slug: RegisteredBlockNodeEndpoint
- name: RegisteredGeneralServiceEndpoint
  property_count: 1
  slug: RegisteredGeneralServiceEndpoint
- name: RegisteredMirrorNodeEndpoint
  property_count: 0
  slug: RegisteredMirrorNodeEndpoint
- name: RegisteredNode
  property_count: 6
  slug: RegisteredNode
- name: RegisteredNodeType
  property_count: 0
  slug: RegisteredNodeType
- name: RegisteredNodes
  property_count: 0
  slug: RegisteredNodes
- name: RegisteredNodesResponse
  property_count: 2
  slug: RegisteredNodesResponse
- name: RegisteredRpcRelayEndpoint
  property_count: 0
  slug: RegisteredRpcRelayEndpoint
- name: RegisteredServiceEndpoint
  property_count: 9
  slug: RegisteredServiceEndpoint
- name: RegisteredServiceEndpoints
  property_count: 0
  slug: RegisteredServiceEndpoints
- name: RoyaltyFee
  property_count: 4
  slug: RoyaltyFee
- name: Schedule
  property_count: 12
  slug: Schedule
- name: ScheduleSignature
  property_count: 4
  slug: ScheduleSignature
- name: Schedules
  property_count: 0
  slug: Schedules
- name: SchedulesResponse
  property_count: 2
  slug: SchedulesResponse
- name: ServiceEndpoint
  property_count: 3
  slug: ServiceEndpoint
- name: ServiceEndpoints
  property_count: 0
  slug: ServiceEndpoints
- name: StakingReward
  property_count: 3
  slug: StakingReward
- name: StakingRewardTransfer
  property_count: 2
  slug: StakingRewardTransfer
- name: StakingRewardTransfers
  property_count: 0
  slug: StakingRewardTransfers
- name: StakingRewardsResponse
  property_count: 2
  slug: StakingRewardsResponse
- name: Timestamp
  property_count: 0
  slug: Timestamp
- name: TimestampNullable
  property_count: 0
  slug: TimestampNullable
- name: TimestampRange
  property_count: 2
  slug: TimestampRange
- name: TimestampRangeNullable
  property_count: 2
  slug: TimestampRangeNullable
- name: Token
  property_count: 7
  slug: Token
- name: TokenAirdrop
  property_count: 6
  slug: TokenAirdrop
- name: TokenAirdrops
  property_count: 0
  slug: TokenAirdrops
- name: TokenAirdropsResponse
  property_count: 2
  slug: TokenAirdropsResponse
- name: TokenAllowance
  property_count: 1
  slug: TokenAllowance
- name: TokenAllowances
  property_count: 0
  slug: TokenAllowances
- name: TokenAllowancesResponse
  property_count: 2
  slug: TokenAllowancesResponse
- name: TokenBalance
  property_count: 2
  slug: TokenBalance
- name: TokenBalancesResponse
  property_count: 3
  slug: TokenBalancesResponse
- name: TokenDistribution
  property_count: 0
  slug: TokenDistribution
- name: TokenInfo
  property_count: 29
  slug: TokenInfo
- name: TokenRelationship
  property_count: 7
  slug: TokenRelationship
- name: TokenRelationshipResponse
  property_count: 2
  slug: TokenRelationshipResponse
- name: Tokens
  property_count: 0
  slug: Tokens
- name: TokensResponse
  property_count: 2
  slug: TokensResponse
- name: Topic
  property_count: 12
  slug: Topic
- name: TopicMessage
  property_count: 8
  slug: TopicMessage
- name: TopicMessages
  property_count: 0
  slug: TopicMessages
- name: TopicMessagesResponse
  property_count: 2
  slug: TopicMessagesResponse
- name: Transaction
  property_count: 24
  slug: Transaction
- name: TransactionByIdResponse
  property_count: 1
  slug: TransactionByIdResponse
- name: TransactionDetail
  property_count: 1
  slug: TransactionDetail
- name: TransactionDetails
  property_count: 0
  slug: TransactionDetails
- name: TransactionId
  property_count: 4
  slug: TransactionId
- name: TransactionIdStr
  property_count: 0
  slug: TransactionIdStr
- name: TransactionTypes
  property_count: 0
  slug: TransactionTypes
- name: Transactions
  property_count: 0
  slug: Transactions
- name: TransactionsResponse
  property_count: 2
  slug: TransactionsResponse
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-07-12'
name: Hedera
nav: Providers
network: true
overview: 'Hedera publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Airdrops API, Balances API, and 7 more. Tagged areas include Hedera, Distributed Ledger, Blockchain, DLT, and Hashgraph.


  The Hedera catalog on APIs.io includes 1 Spectral governance ruleset.


  Hedera''s developer surface includes developer portal, documentation, GitHub presence, engineering blog, status page, YouTube channel, and 24 more developer resources.'
plans:
- name: Plans
  plan_count: 4
  slug: plans
random_paper: 17
rate_limits:
- limit_count: 2
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Hedera — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: hedera-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.94
  coverage:
    artifact_dirs: 24
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 64.4
    developer_ergonomics: 31.9
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 38.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hedera/hedera-2026-06-20T182613.png
security:
- kind: domain-security
  name: Hedera Domain Security
  slug: hedera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hedera
tags:
- Hedera
- Distributed Ledger
- Blockchain
- DLT
- Hashgraph
- Transaction
- Tokens
- NFT
- Smart Contracts
- Enterprise
website: https://www.hedera.com/
---
