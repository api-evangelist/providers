---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Avalanche Agentic Access
  operation_count: 88
  slug: avalanche-agentic-access
  summary_line: 88 operations · 9 acting
api_count: 1
apis:
- description: Access chain throughput metrics, gas consumption, TPS, gas prices, cumulative address growth, contract deployment counts, staking metrics, validator and delegator information, and rolling-window analy
  name: Avalanche Metrics API
  slug: avalanche-metrics-api
- description: Remote procedure calls for Avalanche Platform Chain operations including UTXO queries, transaction submission, validator lookups, staking information, subnet and blockchain details, and fee estimates.
  name: Avalanche RPC API
  slug: avalanche-rpc-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Subscribe to real-time push notifications for Avalanche on-chain events including ERC-20 and ERC-721 token transfers, address activity on C-Chain/P-Chain/X-Chain, validator events, and staking activit
  name: Avalanche Webhooks API
  slug: avalanche-webhooks-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Find information about AVAX supply.
  name: Avalanche AVAX Supply API
  slug: avalanche-avax-supply-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Usage metrics and logs for the Data API.
  name: Avalanche Data API Usage Metrics API
  slug: avalanche-data-api-usage-metrics-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about balances on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Avalanche EVM Balances API
  slug: avalanche-evm-balances-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Find information about blocks on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Avalanche EVM Blocks API
  slug: avalanche-evm-blocks-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  conformant_ops: 4
  description: Find information about indexed EVM-compatible chains, such as the Avalanche C-Chain.
  name: Avalanche EVM Chains API
  slug: avalanche-evm-chains-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about contracts on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Avalanche EVM Contracts API
  slug: avalanche-evm-contracts-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Find information about transactions on EVM-compatible chains, such as the Avalanche C-Chain.
  name: Avalanche EVM Transactions API
  slug: avalanche-evm-transactions-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  conformant_ops: 2
  description: The Health Check API from Avalanche — 2 operation(s) for health check.
  name: Avalanche Health Check API
  slug: avalanche-health-check-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about Interchain Messaging transactions.
  name: Avalanche Interchain Messaging API
  slug: avalanche-interchain-messaging-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: The Operations API from Avalanche — 2 operation(s) for operations.
  name: Avalanche Operations API
  slug: avalanche-operations-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: The Primary Network API from Avalanche — 11 operation(s) for primary network.
  name: Avalanche Primary Network API
  slug: avalanche-primary-network-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about balances on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Avalanche Primary Network Balances API
  slug: avalanche-primary-network-balances-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about blocks on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Avalanche Primary Network Blocks API
  slug: avalanche-primary-network-blocks-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about rewards on Avalanche's Primary Network.
  name: Avalanche Primary Network Rewards API
  slug: avalanche-primary-network-rewards-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about transactions on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Avalanche Primary Network Transactions API
  slug: avalanche-primary-network-transactions-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about utxos on Avalanche's Primary Network Chains - the P-Chain, the X-Chain, and the C-Chain.
  name: Avalanche Primary Network UTXOs API
  slug: avalanche-primary-network-utxos-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about vertices on Avalanche's X-Chain.
  name: Avalanche Primary Network Vertices API
  slug: avalanche-primary-network-vertices-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Request signatures for a Warp message from Subnet validators
  name: Avalanche Signature Aggregator API
  slug: avalanche-signature-aggregator-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Find information about Teleporter transactions.
  name: Avalanche Teleporter API
  slug: avalanche-teleporter-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: Manage webhooks and get notified for various onchain activities.
  name: Avalanche Webhooks API
  slug: avalanche-webhooks-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: The Data API API from Avalanche — 0 operation(s) for data api.
  name: Avalanche Data API
  slug: avalanche-data-api-api
- baseURL: https://glacier-api.avax.network/v1
  baseurl_source: declared
  description: The NFTs API from Avalanche — 3 operation(s) for nfts.
  name: Avalanche NF Ts API
  slug: avalanche-nfts-api
artifact_total: 327
collections:
- collection_type: open
  name: Data AVAX Supply API
  slug: open-avalanche-avax-supply-api
- collection_type: open
  name: Data AVAX Supply Data API Usage Metrics API
  slug: open-avalanche-data-api-usage-metrics-api
- collection_type: open
  name: Data AVAX Supply EVM Balances API
  slug: open-avalanche-evm-balances-api
- collection_type: open
  name: Data AVAX Supply EVM Blocks API
  slug: open-avalanche-evm-blocks-api
- collection_type: open
  name: Data AVAX Supply EVM Chains API
  slug: open-avalanche-evm-chains-api
- collection_type: open
  name: Data AVAX Supply EVM Contracts API
  slug: open-avalanche-evm-contracts-api
- collection_type: open
  name: Data AVAX Supply EVM Transactions API
  slug: open-avalanche-evm-transactions-api
- collection_type: open
  name: Data AVAX Supply Health Check API
  slug: open-avalanche-health-check-api
- collection_type: open
  name: Data AVAX Supply Interchain Messaging API
  slug: open-avalanche-interchain-messaging-api
- collection_type: open
  name: Data AVAX Supply NFTs API
  slug: open-avalanche-nfts-api
- collection_type: open
  name: Data AVAX Supply Operations API
  slug: open-avalanche-operations-api
- collection_type: open
  name: Data AVAX Supply Primary Network API
  slug: open-avalanche-primary-network-api
- collection_type: open
  name: Data AVAX Supply Primary Network Balances API
  slug: open-avalanche-primary-network-balances-api
- collection_type: open
  name: Data AVAX Supply Primary Network Blocks API
  slug: open-avalanche-primary-network-blocks-api
- collection_type: open
  name: Data AVAX Supply Primary Network Rewards API
  slug: open-avalanche-primary-network-rewards-api
- collection_type: open
  name: Data AVAX Supply Primary Network Transactions API
  slug: open-avalanche-primary-network-transactions-api
- collection_type: open
  name: Data AVAX Supply Primary Network UTXOs API
  slug: open-avalanche-primary-network-utxos-api
- collection_type: open
  name: Data AVAX Supply Primary Network Vertices API
  slug: open-avalanche-primary-network-vertices-api
- collection_type: open
  name: Data AVAX Supply Signature Aggregator API
  slug: open-avalanche-signature-aggregator-api
- collection_type: open
  name: Data AVAX Supply Teleporter API
  slug: open-avalanche-teleporter-api
- collection_type: open
  name: Data AVAX Supply Webhooks API
  slug: open-avalanche-webhooks-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/avalanche/overview
- group: commercial
  href: https://artifacts.apis.io/avalanche/plans/data-api.yml
  title: ''
  type: Plans
  url: plans/data-api.yml
- group: operate
  href: https://artifacts.apis.io/avalanche/rate-limits/data-api.yml
  title: ''
  type: RateLimits
  url: rate-limits/data-api.yml
- group: commercial
  href: https://artifacts.apis.io/avalanche/finops/data-api.yml
  title: ''
  type: FinOps
  url: finops/data-api.yml
- group: other
  href: https://artifacts.apis.io/avalanche/capabilities/avalanche-capability-edges.yml
  title: Avalanche Business Capability Map
  type: CapabilityMap
  url: capabilities/avalanche-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.avacloud.io/
- group: agent
  href: https://artifacts.apis.io/avalanche/agentic-access/avalanche-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/avalanche-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/avalanche/security/avalanche-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/avalanche-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/avalanche/authentication/avalanche-authentication.yml
  title: ''
  type: Authentication
  url: authentication/avalanche-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developers.avacloud.io/
- group: docs
  title: ''
  type: Documentation
  url: https://build.avax.network/docs/api-reference/data-api/usage
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ava-labs/avalanche-sdk-typescript
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/ava-labs
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.avacloud.io/getting-started/plans
- group: operate
  title: ''
  type: Status
  url: https://status.avax.network/
- group: company
  title: ''
  type: Blog
  url: https://www.avacloud.io/blog
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/avax
- group: other
  title: ''
  type: X
  url: https://x.com/avax
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ava-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.avacloud.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.avacloud.io/privacy-policy
- group: start
  title: ''
  type: Signup
  url: https://app.avacloud.io/
created: '2026-06-13'
description: Avalanche is a high-performance blockchain platform offering REST APIs via the Glacier/Data API for querying transactions, addresses, NFTs, token balances, and cross-chain activity on the Avalanche C-Chain, P-Chain, X-Chain, and over 100 L1 subnets. The AvaCloud developer platform also exposes Metrics, RPC, and Webhooks APIs.
examples:
- key_count: 4
  name: Create Webhook
  slug: create-webhook
- key_count: 4
  name: Export Transactions
  slug: export-transactions
- key_count: 4
  name: Get Evm Native Balance
  slug: get-evm-native-balance
- key_count: 4
  name: Get Evm Transaction
  slug: get-evm-transaction
- key_count: 4
  name: Get Utxos
  slug: get-utxos
- key_count: 4
  name: Health Check
  slug: health-check
- key_count: 4
  name: List Erc20 Balances
  slug: list-erc20-balances
- key_count: 4
  name: List Nft Tokens
  slug: list-nft-tokens
- key_count: 4
  name: List Teleporter Messages
  slug: list-teleporter-messages
- key_count: 4
  name: List Validators
  slug: list-validators
finops:
- has_sources: false
  method: generated
  name: Data Api
  primary_unit: ''
  service_category: ''
  slug: data-api
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/avalanche.png
json_schemas:
- name: AccessListData
  property_count: 2
  slug: AccessListData
- name: ActiveDelegatorDetails
  property_count: 10
  slug: ActiveDelegatorDetails
- name: ActiveValidatorDetails
  property_count: 18
  slug: ActiveValidatorDetails
- name: AddressActivityEventType
  property_count: 0
  slug: AddressActivityEventType
- name: AddressActivityMetadata
  property_count: 2
  slug: AddressActivityMetadata
- name: AddressesChangeRequest
  property_count: 1
  slug: AddressesChangeRequest
- name: AggregatedAssetAmount
  property_count: 7
  slug: AggregatedAssetAmount
- name: ApiFeature
  property_count: 0
  slug: ApiFeature
- name: AssetAmount
  property_count: 6
  slug: AssetAmount
- name: AssetWithPriceInfo
  property_count: 7
  slug: AssetWithPriceInfo
- name: AvaxSupplyResponse
  property_count: 11
  slug: AvaxSupplyResponse
- name: BadGateway
  property_count: 3
  slug: BadGateway
- name: BadRequest
  property_count: 3
  slug: BadRequest
- name: BalanceOwner
  property_count: 2
  slug: BalanceOwner
- name: Blockchain
  property_count: 8
  slug: Blockchain
- name: BlockchainId
  property_count: 0
  slug: BlockchainId
- name: BlockchainIds
  property_count: 0
  slug: BlockchainIds
- name: BlockchainInfo
  property_count: 3
  slug: BlockchainInfo
- name: BlsCredentials
  property_count: 2
  slug: BlsCredentials
- name: CChainAtomicBalances
  property_count: 2
  slug: CChainAtomicBalances
- name: CChainExportTransaction
  property_count: 12
  slug: CChainExportTransaction
- name: CChainImportTransaction
  property_count: 12
  slug: CChainImportTransaction
- name: CChainSharedAssetBalance
  property_count: 8
  slug: CChainSharedAssetBalance
- name: ChainAddressChainIdMap
  property_count: 2
  slug: ChainAddressChainIdMap
- name: ChainAddressChainIdMapListResponse
  property_count: 1
  slug: ChainAddressChainIdMapListResponse
- name: ChainInfo
  property_count: 17
  slug: ChainInfo
- name: ChainStatus
  property_count: 0
  slug: ChainStatus
- name: CommonBalanceType
  property_count: 0
  slug: CommonBalanceType
- name: CompletedDelegatorDetails
  property_count: 10
  slug: CompletedDelegatorDetails
- name: CompletedValidatorDetails
  property_count: 12
  slug: CompletedValidatorDetails
- name: ContractDeploymentDetails
  property_count: 3
  slug: ContractDeploymentDetails
- name: CreateEvmTransactionExportRequest
  property_count: 6
  slug: CreateEvmTransactionExportRequest
- name: CreatePrimaryNetworkTransactionExportRequest
  property_count: 6
  slug: CreatePrimaryNetworkTransactionExportRequest
- name: CurrencyCode
  property_count: 0
  slug: CurrencyCode
- name: DataListChainsResponse
  property_count: 1
  slug: DataListChainsResponse
- name: DelegationStatusType
  property_count: 0
  slug: DelegationStatusType
- name: DelegatorsDetails
  property_count: 2
  slug: DelegatorsDetails
- name: DeliveredIcmMessage
  property_count: 17
  slug: DeliveredIcmMessage
- name: DeliveredSourceNotIndexedIcmMessage
  property_count: 16
  slug: DeliveredSourceNotIndexedIcmMessage
- name: DeliveredSourceNotIndexedTeleporterMessage
  property_count: 16
  slug: DeliveredSourceNotIndexedTeleporterMessage
- name: DeliveredTeleporterMessage
  property_count: 17
  slug: DeliveredTeleporterMessage
- name: ERCToken
  property_count: 5
  slug: ERCToken
- name: ERCTransfer
  property_count: 11
  slug: ERCTransfer
- name: EVMAddressActivityRequest
  property_count: 8
  slug: EVMAddressActivityRequest
- name: EVMAddressActivityResponse
  property_count: 11
  slug: EVMAddressActivityResponse
- name: EVMInput
  property_count: 3
  slug: EVMInput
- name: EVMOperationType
  property_count: 0
  slug: EVMOperationType
- name: EVMOutput
  property_count: 2
  slug: EVMOutput
- name: Erc1155Contract
  property_count: 14
  slug: Erc1155Contract
- name: Erc1155Token
  property_count: 5
  slug: Erc1155Token
- name: Erc1155TokenBalance
  property_count: 7
  slug: Erc1155TokenBalance
- name: Erc1155TokenMetadata
  property_count: 11
  slug: Erc1155TokenMetadata
- name: Erc1155Transfer
  property_count: 10
  slug: Erc1155Transfer
- name: Erc1155TransferDetails
  property_count: 5
  slug: Erc1155TransferDetails
- name: Erc20Contract
  property_count: 15
  slug: Erc20Contract
- name: Erc20Token
  property_count: 7
  slug: Erc20Token
- name: Erc20TokenBalance
  property_count: 11
  slug: Erc20TokenBalance
- name: Erc20TokenV2
  property_count: 8
  slug: Erc20TokenV2
- name: Erc20Transfer
  property_count: 10
  slug: Erc20Transfer
- name: Erc20TransferDetails
  property_count: 5
  slug: Erc20TransferDetails
- name: Erc20TransferDetailsV2
  property_count: 5
  slug: Erc20TransferDetailsV2
- name: Erc721Contract
  property_count: 13
  slug: Erc721Contract
- name: Erc721Token
  property_count: 8
  slug: Erc721Token
- name: Erc721TokenBalance
  property_count: 9
  slug: Erc721TokenBalance
- name: Erc721TokenMetadata
  property_count: 10
  slug: Erc721TokenMetadata
- name: Erc721Transfer
  property_count: 9
  slug: Erc721Transfer
- name: Erc721TransferDetails
  property_count: 4
  slug: Erc721TransferDetails
- name: EvmBlock
  property_count: 14
  slug: EvmBlock
- name: EvmGenesisAllocDto
  property_count: 3
  slug: EvmGenesisAllocDto
- name: EvmGenesisAllowListConfigDto
  property_count: 4
  slug: EvmGenesisAllowListConfigDto
- name: EvmGenesisConfigDto
  property_count: 22
  slug: EvmGenesisConfigDto
- name: EvmGenesisDto
  property_count: 17
  slug: EvmGenesisDto
- name: EvmGenesisFeeConfigDto
  property_count: 8
  slug: EvmGenesisFeeConfigDto
- name: EvmGenesisWarpConfigDto
  property_count: 3
  slug: EvmGenesisWarpConfigDto
- name: EvmNetworkOptions
  property_count: 2
  slug: EvmNetworkOptions
- name: Forbidden
  property_count: 3
  slug: Forbidden
- name: FullNativeTransactionDetails
  property_count: 22
  slug: FullNativeTransactionDetails
- name: Geolocation
  property_count: 5
  slug: Geolocation
- name: GetChainResponse
  property_count: 17
  slug: GetChainResponse
- name: GetEvmBlockResponse
  property_count: 14
  slug: GetEvmBlockResponse
- name: GetNativeBalanceResponse
  property_count: 1
  slug: GetNativeBalanceResponse
- name: GetNetworkDetailsResponse
  property_count: 2
  slug: GetNetworkDetailsResponse
- name: GetPrimaryNetworkBlockResponse
  property_count: 12
  slug: GetPrimaryNetworkBlockResponse
- name: GetTransactionResponse
  property_count: 7
  slug: GetTransactionResponse
- name: HealthCheckResultDto
  property_count: 4
  slug: HealthCheckResultDto
- name: HealthIndicatorResultDto
  property_count: 1
  slug: HealthIndicatorResultDto
- name: HistoricalReward
  property_count: 11
  slug: HistoricalReward
- name: IcmDestinationTransaction
  property_count: 5
  slug: IcmDestinationTransaction
- name: IcmReceipt
  property_count: 2
  slug: IcmReceipt
- name: IcmRewardDetails
  property_count: 8
  slug: IcmRewardDetails
- name: IcmSourceTransaction
  property_count: 3
  slug: IcmSourceTransaction
- name: ImageAsset
  property_count: 2
  slug: ImageAsset
- name: InternalServerError
  property_count: 3
  slug: InternalServerError
- name: InternalTransaction
  property_count: 12
  slug: InternalTransaction
- name: InternalTransactionDetails
  property_count: 7
  slug: InternalTransactionDetails
- name: InternalTransactionOpCall
  property_count: 0
  slug: InternalTransactionOpCall
- name: L1ValidatorDetailsFull
  property_count: 10
  slug: L1ValidatorDetailsFull
- name: L1ValidatorDetailsTransaction
  property_count: 8
  slug: L1ValidatorDetailsTransaction
- name: L1ValidatorManagerDetails
  property_count: 2
  slug: L1ValidatorManagerDetails
- name: LastActivityTimestamp
  property_count: 7
  slug: LastActivityTimestamp
- name: ListAddressChainsResponse
  property_count: 2
  slug: ListAddressChainsResponse
- name: ListBlockchainsResponse
  property_count: 2
  slug: ListBlockchainsResponse
- name: ListCChainAtomicBalancesResponse
  property_count: 2
  slug: ListCChainAtomicBalancesResponse
- name: ListCChainAtomicTransactionsResponse
  property_count: 3
  slug: ListCChainAtomicTransactionsResponse
- name: ListChainsResponse
  property_count: 1
  slug: ListChainsResponse
- name: ListCollectibleBalancesResponse
  property_count: 2
  slug: ListCollectibleBalancesResponse
- name: ListContractsResponse
  property_count: 2
  slug: ListContractsResponse
- name: ListDelegatorDetailsResponse
  property_count: 2
  slug: ListDelegatorDetailsResponse
- name: ListErc1155BalancesResponse
  property_count: 3
  slug: ListErc1155BalancesResponse
- name: ListErc1155TransactionsResponse
  property_count: 2
  slug: ListErc1155TransactionsResponse
- name: ListErc20BalancesResponse
  property_count: 3
  slug: ListErc20BalancesResponse
- name: ListErc20TransactionsResponse
  property_count: 2
  slug: ListErc20TransactionsResponse
- name: ListErc721BalancesResponse
  property_count: 3
  slug: ListErc721BalancesResponse
- name: ListErc721TransactionsResponse
  property_count: 2
  slug: ListErc721TransactionsResponse
- name: ListEvmBlocksResponse
  property_count: 2
  slug: ListEvmBlocksResponse
- name: ListHistoricalRewardsResponse
  property_count: 2
  slug: ListHistoricalRewardsResponse
- name: ListIcmMessagesResponse
  property_count: 2
  slug: ListIcmMessagesResponse
- name: ListInternalTransactionsResponse
  property_count: 2
  slug: ListInternalTransactionsResponse
- name: ListL1ValidatorsResponse
  property_count: 3
  slug: ListL1ValidatorsResponse
- name: ListNativeTransactionsResponse
  property_count: 2
  slug: ListNativeTransactionsResponse
- name: ListNftTokens
  property_count: 2
  slug: ListNftTokens
- name: ListPChainBalancesResponse
  property_count: 2
  slug: ListPChainBalancesResponse
- name: ListPChainTransactionsResponse
  property_count: 3
  slug: ListPChainTransactionsResponse
- name: ListPChainUtxosResponse
  property_count: 3
  slug: ListPChainUtxosResponse
- name: ListPendingRewardsResponse
  property_count: 2
  slug: ListPendingRewardsResponse
- name: ListPrimaryNetworkBlocksResponse
  property_count: 3
  slug: ListPrimaryNetworkBlocksResponse
- name: ListSubnetsResponse
  property_count: 2
  slug: ListSubnetsResponse
- name: ListTeleporterMessagesResponse
  property_count: 2
  slug: ListTeleporterMessagesResponse
- name: ListTransactionDetailsResponse
  property_count: 2
  slug: ListTransactionDetailsResponse
- name: ListTransactionDetailsResponseV2
  property_count: 2
  slug: ListTransactionDetailsResponseV2
- name: ListTransfersResponse
  property_count: 2
  slug: ListTransfersResponse
- name: ListUtxosResponse
  property_count: 3
  slug: ListUtxosResponse
- name: ListValidatorDetailsResponse
  property_count: 2
  slug: ListValidatorDetailsResponse
- name: ListWebhookAddressesResponse
  property_count: 3
  slug: ListWebhookAddressesResponse
- name: ListWebhooksResponse
  property_count: 2
  slug: ListWebhooksResponse
- name: ListXChainBalancesResponse
  property_count: 2
  slug: ListXChainBalancesResponse
- name: ListXChainTransactionsResponse
  property_count: 3
  slug: ListXChainTransactionsResponse
- name: ListXChainVerticesResponse
  property_count: 3
  slug: ListXChainVerticesResponse
- name: Log
  property_count: 9
  slug: Log
- name: LogsFormat
  property_count: 14
  slug: LogsFormat
- name: LogsFormatMetadata
  property_count: 3
  slug: LogsFormatMetadata
- name: LogsResponseDTO
  property_count: 3
  slug: LogsResponseDTO
- name: Method
  property_count: 3
  slug: Method
- name: Metric
  property_count: 2
  slug: Metric
- name: Money
  property_count: 2
  slug: Money
- name: NativeTokenBalance
  property_count: 8
  slug: NativeTokenBalance
- name: NativeTransaction
  property_count: 18
  slug: NativeTransaction
- name: Network
  property_count: 0
  slug: Network
- name: NetworkToken
  property_count: 5
  slug: NetworkToken
- name: NetworkTokenDetails
  property_count: 3
  slug: NetworkTokenDetails
- name: NetworkTokenInfo
  property_count: 4
  slug: NetworkTokenInfo
- name: NextPageToken
  property_count: 1
  slug: NextPageToken
- name: NftTokenMetadataStatus
  property_count: 0
  slug: NftTokenMetadataStatus
- name: NotFound
  property_count: 3
  slug: NotFound
- name: OperationStatus
  property_count: 0
  slug: OperationStatus
- name: OperationStatusCode
  property_count: 0
  slug: OperationStatusCode
- name: OperationStatusResponse
  property_count: 7
  slug: OperationStatusResponse
- name: OperationType
  property_count: 0
  slug: OperationType
- name: PChainBalance
  property_count: 8
  slug: PChainBalance
- name: PChainId
  property_count: 0
  slug: PChainId
- name: PChainSharedAsset
  property_count: 9
  slug: PChainSharedAsset
- name: PChainTransaction
  property_count: 28
  slug: PChainTransaction
- name: PChainTransactionType
  property_count: 0
  slug: PChainTransactionType
- name: PChainUtxo
  property_count: 23
  slug: PChainUtxo
- name: PendingDelegatorDetails
  property_count: 10
  slug: PendingDelegatorDetails
- name: PendingIcmMessage
  property_count: 16
  slug: PendingIcmMessage
- name: PendingReward
  property_count: 9
  slug: PendingReward
- name: PendingTeleporterMessage
  property_count: 16
  slug: PendingTeleporterMessage
- name: PendingValidatorDetails
  property_count: 9
  slug: PendingValidatorDetails
- name: PlatformAddressActivityKeyType
  property_count: 0
  slug: PlatformAddressActivityKeyType
- name: PricingProviders
  property_count: 1
  slug: PricingProviders
- name: PrimaryNetworkAddressActivityEventType
  property_count: 0
  slug: PrimaryNetworkAddressActivityEventType
- name: PrimaryNetworkAddressActivityMetadata
  property_count: 5
  slug: PrimaryNetworkAddressActivityMetadata
- name: PrimaryNetworkAddressActivityRequest
  property_count: 7
  slug: PrimaryNetworkAddressActivityRequest
- name: PrimaryNetworkAddressActivityResponse
  property_count: 9
  slug: PrimaryNetworkAddressActivityResponse
- name: PrimaryNetworkAddressActivitySubEventType
  property_count: 0
  slug: PrimaryNetworkAddressActivitySubEventType
- name: PrimaryNetworkAddressActivitySubEvents
  property_count: 1
  slug: PrimaryNetworkAddressActivitySubEvents
- name: PrimaryNetworkAddressesBodyDto
  property_count: 1
  slug: PrimaryNetworkAddressesBodyDto
- name: PrimaryNetworkAssetCap
  property_count: 0
  slug: PrimaryNetworkAssetCap
- name: PrimaryNetworkAssetType
  property_count: 0
  slug: PrimaryNetworkAssetType
- name: PrimaryNetworkBalanceThresholdFilter
  property_count: 2
  slug: PrimaryNetworkBalanceThresholdFilter
- name: PrimaryNetworkBlock
  property_count: 12
  slug: PrimaryNetworkBlock
- name: PrimaryNetworkChainInfo
  property_count: 2
  slug: PrimaryNetworkChainInfo
- name: PrimaryNetworkChainName
  property_count: 0
  slug: PrimaryNetworkChainName
- name: PrimaryNetworkOperationType
  property_count: 0
  slug: PrimaryNetworkOperationType
- name: PrimaryNetworkOptions
  property_count: 3
  slug: PrimaryNetworkOptions
- name: PrimaryNetworkRpcMetricsGroupByEnum
  property_count: 0
  slug: PrimaryNetworkRpcMetricsGroupByEnum
- name: PrimaryNetworkRpcTimeIntervalGranularity
  property_count: 0
  slug: PrimaryNetworkRpcTimeIntervalGranularity
- name: PrimaryNetworkRpcUsageMetricsResponseDTO
  property_count: 3
  slug: PrimaryNetworkRpcUsageMetricsResponseDTO
- name: PrimaryNetworkTxType
  property_count: 0
  slug: PrimaryNetworkTxType
- name: PrimaryNetworkType
  property_count: 0
  slug: PrimaryNetworkType
- name: ProposerDetails
  property_count: 5
  slug: ProposerDetails
- name: RemovedValidatorDetails
  property_count: 11
  slug: RemovedValidatorDetails
- name: RequestType
  property_count: 0
  slug: RequestType
- name: ResourceLink
  property_count: 2
  slug: ResourceLink
- name: ResourceLinkType
  property_count: 0
  slug: ResourceLinkType
- name: RewardType
  property_count: 0
  slug: RewardType
- name: Rewards
  property_count: 4
  slug: Rewards
- name: RichAddress
  property_count: 5
  slug: RichAddress
- name: RpcMetrics
  property_count: 2
  slug: RpcMetrics
- name: RpcUsageMetricsGroupByEnum
  property_count: 0
  slug: RpcUsageMetricsGroupByEnum
- name: RpcUsageMetricsValueAggregated
  property_count: 9
  slug: RpcUsageMetricsValueAggregated
- name: ServiceUnavailable
  property_count: 3
  slug: ServiceUnavailable
- name: SharedSecretsResponse
  property_count: 1
  slug: SharedSecretsResponse
- name: SignatureAggregationResponse
  property_count: 1
  slug: SignatureAggregationResponse
- name: SignatureAggregatorRequest
  property_count: 6
  slug: SignatureAggregatorRequest
- name: SortByOption
  property_count: 0
  slug: SortByOption
- name: SortOrder
  property_count: 0
  slug: SortOrder
- name: StakingDistribution
  property_count: 3
  slug: StakingDistribution
- name: Subnet
  property_count: 11
  slug: Subnet
- name: SubnetOwnershipInfo
  property_count: 3
  slug: SubnetOwnershipInfo
- name: SubnetRpcTimeIntervalGranularity
  property_count: 0
  slug: SubnetRpcTimeIntervalGranularity
- name: SubnetRpcUsageMetricsResponseDTO
  property_count: 3
  slug: SubnetRpcUsageMetricsResponseDTO
- name: TeleporterDestinationTransaction
  property_count: 5
  slug: TeleporterDestinationTransaction
- name: TeleporterMessageInfo
  property_count: 4
  slug: TeleporterMessageInfo
- name: TeleporterReceipt
  property_count: 2
  slug: TeleporterReceipt
- name: TeleporterRewardDetails
  property_count: 8
  slug: TeleporterRewardDetails
- name: TeleporterSourceTransaction
  property_count: 3
  slug: TeleporterSourceTransaction
- name: TimeIntervalGranularityExtended
  property_count: 0
  slug: TimeIntervalGranularityExtended
- name: TooManyRequests
  property_count: 3
  slug: TooManyRequests
- name: Transaction
  property_count: 28
  slug: Transaction
- name: TransactionDetails
  property_count: 5
  slug: TransactionDetails
- name: TransactionDetailsV2
  property_count: 5
  slug: TransactionDetailsV2
- name: TransactionDirectionType
  property_count: 0
  slug: TransactionDirectionType
- name: TransactionEvent
  property_count: 2
  slug: TransactionEvent
- name: TransactionExportMetadata
  property_count: 3
  slug: TransactionExportMetadata
- name: TransactionMethodType
  property_count: 0
  slug: TransactionMethodType
- name: TransactionStatus
  property_count: 0
  slug: TransactionStatus
- name: TransactionVertexDetail
  property_count: 3
  slug: TransactionVertexDetail
- name: Unauthorized
  property_count: 3
  slug: Unauthorized
- name: UnknownContract
  property_count: 12
  slug: UnknownContract
- name: UpdateWebhookRequest
  property_count: 6
  slug: UpdateWebhookRequest
- name: UsageMetricsGroupByEnum
  property_count: 0
  slug: UsageMetricsGroupByEnum
- name: UsageMetricsResponseDTO
  property_count: 3
  slug: UsageMetricsResponseDTO
- name: UsageMetricsValueDTO
  property_count: 9
  slug: UsageMetricsValueDTO
- name: UtilityAddresses
  property_count: 1
  slug: UtilityAddresses
- name: Utxo
  property_count: 17
  slug: Utxo
- name: UtxoCredential
  property_count: 2
  slug: UtxoCredential
- name: UtxoType
  property_count: 0
  slug: UtxoType
- name: UtxosSortByOption
  property_count: 0
  slug: UtxosSortByOption
- name: ValidationStatusType
  property_count: 0
  slug: ValidationStatusType
- name: ValidatorActivityEventType
  property_count: 0
  slug: ValidatorActivityEventType
- name: ValidatorActivityKeyType
  property_count: 0
  slug: ValidatorActivityKeyType
- name: ValidatorActivityMetadata
  property_count: 7
  slug: ValidatorActivityMetadata
- name: ValidatorActivityRequest
  property_count: 6
  slug: ValidatorActivityRequest
- name: ValidatorActivityResponse
  property_count: 9
  slug: ValidatorActivityResponse
- name: ValidatorActivitySubEvents
  property_count: 1
  slug: ValidatorActivitySubEvents
- name: ValidatorHealthDetails
  property_count: 4
  slug: ValidatorHealthDetails
- name: ValidatorsDetails
  property_count: 5
  slug: ValidatorsDetails
- name: VmName
  property_count: 0
  slug: VmName
- name: WebhookAddressActivityResponse
  property_count: 4
  slug: WebhookAddressActivityResponse
- name: WebhookInternalTransaction
  property_count: 7
  slug: WebhookInternalTransaction
- name: WebhookStatus
  property_count: 0
  slug: WebhookStatus
- name: WebhookStatusType
  property_count: 0
  slug: WebhookStatusType
- name: XChainAssetDetails
  property_count: 7
  slug: XChainAssetDetails
- name: XChainBalances
  property_count: 4
  slug: XChainBalances
- name: XChainId
  property_count: 0
  slug: XChainId
- name: XChainLinearTransaction
  property_count: 14
  slug: XChainLinearTransaction
- name: XChainNonLinearTransaction
  property_count: 13
  slug: XChainNonLinearTransaction
- name: XChainSharedAssetBalance
  property_count: 8
  slug: XChainSharedAssetBalance
- name: XChainTransactionType
  property_count: 0
  slug: XChainTransactionType
- name: XChainVertex
  property_count: 8
  slug: XChainVertex
jsonld:
- class_count: 57
  name: Avalanche Data Api Context
  property_count: 0
  slug: avalanche-data-api
- class_count: 0
  name: Avalanche Provider Context
  property_count: 0
  slug: avalanche-provider
layout: provider
modified: '2026-06-13'
name: Avalanche
nav: Providers
network: true
overview: 'Avalanche publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Webhooks API, AVAX Supply API, Data API Usage Metrics API, and 22 more. Tagged areas include Blockchain, Web3, Avalanche, NFT, and DeFi.


  The Avalanche catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Avalanche''s developer surface includes authentication, developer portal, documentation, pricing, status page, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: Data Api
  plan_count: 8
  slug: data-api
random_paper: 11
rate_limits:
- limit_count: 0
  name: Data Api
  slug: data-api
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Avalanche — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: avalanche-jsonschema-spectral-rules
score:
  band: thin
  composite: 36.7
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
    base: 37.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.3
    catalog_earned_first_party: 0.0
    catalog_gap: 63.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 9.8
    contract_quality: 69.6
    developer_ergonomics: 43.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 36.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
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
screenshot: https://apis.io/screenshots/avalanche/avalanche-2026-06-20T172715.png
security:
- kind: authentication
  name: Avalanche Authentication
  slug: avalanche-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Avalanche Domain Security
  slug: avalanche-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: avalanche
tags:
- Blockchain
- Web3
- Avalanche
- NFT
- DeFi
- Cross-Chain
website: https://www.avacloud.io/
---
