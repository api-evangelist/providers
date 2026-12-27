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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 157
  human_in_the_loop: 0
  name: Blockdaemon Agentic Access
  operation_count: 362
  slug: blockdaemon-agentic-access
  summary_line: 362 operations · 157 acting
api_count: 15
apis:
- description: Unified, multi-chain REST data API (formerly Ubiquity) providing fully indexed blockchain data across 50+ networks. Lookup blocks by number or hash, fetch transactions, account balances for one or man
  name: Blockdaemon Data API
  slug: blockdaemon-data-api
- description: Production-ready shared and dedicated JSON-RPC and REST node endpoints across 50+ protocols including Bitcoin, Ethereum, Solana, Polygon, Arbitrum, Avalanche, Base, Optimism, Cosmos, Polkadot, NEAR, C
  name: Blockdaemon RPC API
  slug: blockdaemon-rpc-api
- description: 'Institutional staking-as-a-service API for creating validators and signed staking, unstaking, delegation, consolidation, exit, and reward-claim transactions across Ethereum, Solana, Cosmos, Polkadot, '
  name: Blockdaemon Staking API
  slug: blockdaemon-staking-api
- description: Standardized staking-reward and yield-reporting API delivering historical and current stake, validator status, reward, slashing, and financial summaries across all supported PoS networks for audit, ac
  name: Blockdaemon Staking Reporting API
  slug: blockdaemon-staking-reporting-api
- description: Single REST interface (formerly Expand Network) into multiple DeFi protocols — DEX swaps and aggregation across 200+ DEXs, cross-chain bridge swaps and aggregation, and lending/borrowing on Aave V2/V3
  name: Blockdaemon DeFi API
  slug: blockdaemon-defi-api
- description: Token metadata, tag, and pricing API — name, symbol, decimals, logo URI, and category tags (e.g., stablecoins) with token quote pricing for display, filtering, and FX calculations across supported EVM
  name: Blockdaemon Token Pricing API
  slug: blockdaemon-token-pricing-api
- description: Real-time push-based on-chain event streaming for institutional wallets and finance systems. Configure Targets (webhook/Kafka/WebSocket), Rules, Variables, and Variable Values to monitor transactions,
  name: Blockdaemon Chain Watch Events API
  slug: blockdaemon-events-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: Management APIs
  name: Blockdaemon Management API
  phrasing_intents:
  - id: management-metrics-request-usage
    intent: Get current period request usage metrics
    question: How many requests has my current period used?
  phrasing_ops: 1
  slug: blockdaemon-management-api
- description: A wallet-application toolbox for scaling wallet operations on top of indexed multi-chain infrastructure. Combines balance lookups, transaction construction, broadcasting, and event streaming for custo
  name: Blockdaemon Wallet Transact API
  slug: blockdaemon-wallet-transact-api
- description: Threshold Signature Scheme (TSM) MPC wallet platform for builders. Customizable, deployable on-premises or in cloud, with EVM Web3 provider, Kubernetes Helm chart, and reference integrations for ERC-t
  name: Blockdaemon Builder Vault TSM
  slug: blockdaemon-builder-vault-tsm
- description: Self-hosted MPC wallet for institutional hot, warm, and cold storage with granular governance, transaction policies, role-based approvals, and an Automated Approver Service for policy-driven signing.
  name: Blockdaemon Institutional Vault
  slug: blockdaemon-institutional-vault
- baseURL: https://svc.blockdaemon.com/pricing/v1
  baseurl_source: spec
  description: The pricing API from Blockdaemon — 3 operation(s) for pricing.
  name: Blockdaemon Pricing API
  phrasing_intents:
  - id: GetChains
    intent: List chains supported for token pricing
    question: Which blockchains can I get token prices for?
  - id: GetTokens
    intent: List tokens available for pricing on a chain
    question: Which tokens can I get pricing for on a given chain?
  - id: GetQuotes
    intent: Get current prices for tokens on a chain
    question: What is the current price of a token on a specific chain?
  phrasing_ops: 3
  slug: blockdaemon-pricing-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The aa API from Blockdaemon — 4 operation(s) for aa.
  name: Blockdaemon Aa API
  phrasing_intents:
  - id: aaGetpaymasterdata
    intent: Get paymaster data for a user operation
    question: How do I get the paymaster data needed to sign a user operation?
  - id: aaGetsignaturemessage
    intent: Get the message to sign for a user operation
    question: What message do I need to sign before submitting a user operation?
  - id: aaGetuserops
    intent: Get user operation data for a bundler
    question: How do I get the user operation object a bundler needs to execute?
  - id: aaSenduserops
    intent: Send user operations to a bundler
    question: How do I submit user operations to a bundler?
  phrasing_ops: 4
  slug: blockdaemon-aa-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for fetching information about account
  name: Blockdaemon Account API
  phrasing_intents:
  - id: accountV1Allowance
    intent: Check how much a spender is allowed to withdraw
    question: How much of a token has a spender been approved to withdraw from my wallet?
  - id: accountV1Portfolio
    intent: Get a wallet's portfolio across chains
    question: What is the total value of my wallet across all supported blockchains?
  phrasing_ops: 2
  slug: blockdaemon-account-api
- baseURL_template: '{server}'
  baseurl_source: spec_template
  description: API key management operations
  name: Blockdaemon API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List API keys
    question: Which API keys are registered for my applications?
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for an application?
  - id: deleteApiKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 3
  slug: blockdaemon-api-keys-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Avalanche endpoints
  name: Blockdaemon Avalanche API
  phrasing_intents:
  - id: postAvaxStakeIntent
    intent: Delegate AVAX to a validator
    question: How do I stake AVAX on the Avalanche blockchain through Blockdaemon?
  phrasing_ops: 1
  slug: blockdaemon-avalanche-api
- baseURL_template: https://svc.blockdaemon.com/universal/{version}
  baseurl_source: spec_template
  description: The Balances & UTXO API from Blockdaemon — 5 operation(s) for balances & utxo.
  name: Blockdaemon Balances & UTXO API
  phrasing_intents:
  - id: GetListOfBalancesByAddress
    intent: Get balances for one address
    question: What are the balances of a single account address on a blockchain?
  - id: GetAccountNonce
    intent: Get an account's transaction nonce
    question: What is the transaction nonce for an Ethereum account?
  - id: GetReportByAddress
    intent: Get a financial report for an address
    question: What transactions has an address received or sent in the last 30 days?
  - id: GetUTXOByAccount
    intent: List UTXOs for a UTXO-based account
    question: Which Bitcoin UTXOs belong to an address?
  - id: GetListOfBalancesByAddresses
    intent: Get balances for many addresses
    question: Can I fetch balances for up to 200 addresses at once?
  phrasing_ops: 5
  slug: blockdaemon-balances-utxo-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Binance endpoints
  name: Blockdaemon Binance API
  phrasing_intents:
  - id: getBinanceDeactivatableAmount
    intent: Get how much staked BNB I can deactivate
    question: How much of my staked BNB can I undelegate right now?
  - id: postBinanceDeactivationIntent
    intent: Undelegate BNB from a validator
    question: How do I undelegate BNB from a validator?
  - id: getBinanceDeactivationIntents
    intent: List BNB undelegation intents
    question: What undelegation intents have I submitted for BNB?
  - id: postBinanceRestakeIntent
    intent: Move ATOMs from one validator to another
    question: How do I move my ATOMs from one validator to another?
  - id: getBinanceRestakeIntents
    intent: List restake intents
    question: Which validator restake intents have I submitted?
  - id: postBinanceStakeIntent
    intent: Stake BNB to a validator
    question: How do I stake BNB to a validator?
  phrasing_ops: 6
  slug: blockdaemon-binance-api
- baseURL_template: https://svc.blockdaemon.com/universal/{version}
  baseurl_source: spec_template
  description: The Blocks API from Blockdaemon — 7 operation(s) for blocks.
  name: Blockdaemon Blocks API
  phrasing_intents:
  - id: GetBlockByNumber
    intent: Get a full block by number or hash
    question: How do I fetch every transaction in a block by its number?
  - id: GetBlockIdentifierByNumber
    intent: Get a block header by number or hash
    question: Can I get just the block header without the full transactions?
  - id: GetBlockIdentifiers
    intent: List block headers for a network
    question: What are the block hashes and numbers on a network?
  - id: GetCurrentBlockHash
    intent: Get the current block hash
    question: What is the hash of the latest block on a chain?
  - id: GetCurrentBlockNumber
    intent: Get the current block height
    question: What is the current block height of a network?
  - id: GetTxConfirmations
    intent: Count confirmations for a transaction
    question: How many confirmations does a transaction have?
  - id: GetTxs
    intent: List transactions on a network
    question: What transactions happened on a network recently?
  phrasing_ops: 7
  slug: blockdaemon-blocks-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for operations related to bridges
  name: Blockdaemon Bridge API
  phrasing_intents:
  - id: bridgeAddliquidity
    intent: Add liquidity to a cross-chain bridge
    question: How do I add my own tokens to a cross-chain bridge's liquidity pool?
  - id: bridgeGetliquidity
    intent: Get an account's bridge liquidity balance
    question: How much of a token pair does a given account have in a bridge's liquidity pool?
  - id: bridgeGetroute
    intent: Get the optimal path to bridge tokens
    question: What is the best cross-chain path to send tokens from one chain to another?
  - id: bridgeGetsignature
    intent: Get a swap's signature for the destination chain
    question: How do I get the signature needed to finalize a cross-chain swap on the destination chain?
  - id: bridgeGetsupportedchains
    intent: List chains supported by the bridge
    question: Which blockchain networks can I bridge tokens to?
  - id: bridgeGetsupportedtokens
    intent: List tokens supported by the bridge
    question: Which tokens can I bridge through this service?
  - id: bridgePrice
    intent: Get a real-time swap price for bridging
    question: How many destination tokens will I receive for a given amount on a cross-chain bridge?
  - id: bridgeQuotes
    intent: Compare swap quotes across multiple bridges
    question: Which bridge gives me the best swap rate for a token pair?
  phrasing_ops: 15
  slug: blockdaemon-bridge-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Cardano endpoints
  name: Blockdaemon Cardano API
  phrasing_intents:
  - id: postCardanoDeactivationIntent
    intent: Create a stake deactivation intent
    question: How do I stop staking my Cardano tokens on a network?
  - id: getCardanoDeactivationIntents
    intent: List outstanding deactivation intents
    question: Which stake deactivation intents are still pending on Cardano?
  - id: postCardanoRewardsWithdrawalIntent
    intent: Withdraw only accumulated rewards
    question: How do I withdraw only my staking rewards without touching my stake?
  - id: getCardanoRewardsWithdrawalIntents
    intent: List outstanding rewards withdrawal intents
    question: Which rewards withdrawal intents are still waiting on Cardano?
  - id: postCardanoStakeIntent
    intent: Get a transaction to stake tokens
    question: How do I stake my tokens with the Blockdaemon staking pool?
  - id: submitTransaction
    intent: Broadcast a signed Cardano transaction
    question: How do I send a signed Cardano transaction onto the network?
  phrasing_ops: 6
  slug: blockdaemon-cardano-api
- baseURL: https://svc.blockdaemon.com/reporting/staking
  baseurl_source: spec
  description: The Cardano Staking Reporting API from Blockdaemon — 8 operation(s) for cardano staking reporting.
  name: Blockdaemon Cardano Staking Reporting API
  phrasing_intents:
  - id: GetHistoricalStakeAndRewardsForMultipleDelegators
    intent: Get historical stake and rewards for several delegators
    question: How much stake and rewards have several delegators earned over time?
  - id: GetHistoricalStakeAndRewardsOfDelegator
    intent: Get a delegator's historical stake and rewards
    question: What stake and rewards has one delegator earned over time?
  - id: GetStakeAndRewardsForMultipleDelegators
    intent: Get current stake and rewards for several delegators
    question: How much stake and rewards do several delegators have right now?
  - id: GetStakeAndRewardsOfDelegator
    intent: Get a delegator's current stake and rewards
    question: What stake and rewards does one delegator have in the latest epoch?
  - id: GetHistoricalStakeAndRewardsForMultiplePools
    intent: Get historical stake and rewards for several pools
    question: How much stake and rewards have several staking pools earned over time?
  - id: GetHistoricalStakeAndRewardsOfPool
    intent: Get a staking pool's historic stake and rewards
    question: How much stake and rewards has a staking pool had over time?
  - id: GetStakeAndRewardsForMultiplePools
    intent: Get staking balance and rewards for several pools
    question: What's the staking balance and rewards for each of several staking pools in one request?
  - id: GetStakeAndRewardsOfPool
    intent: Get a pool's current stake and rewards
    question: What stake and rewards does one staking pool have in the latest epoch?
  phrasing_ops: 8
  slug: blockdaemon-cardano-staking-reporting-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for fetching information about blockchains
  name: Blockdaemon Chain API
  phrasing_intents:
  - id: chainCreateaccount
    intent: Create a funded blockchain account
    question: How do I fund a new account on a DeFi chain with an initial transaction?
  - id: chainCreatefeetransaction
    intent: Deduct a fee from a sender's transaction
    question: How do I deduct a basis-point fee from a sender's transaction?
  - id: chainDecodetransaction
    intent: Decode a signed transaction
    question: How do I decode a raw signed transaction into readable fields?
  - id: chainEstimategas
    intent: Estimate gas for a transaction
    question: How much gas will a transaction cost on an EVM chain?
  - id: chainGenericsmartcontractmethod
    intent: Read a smart contract function
    question: How do I read a view function on a smart contract without paying gas?
  - id: chainGetapprovaldata
    intent: Get token approval allowances
    question: Which tokens has an address approved for spending?
  - id: chainGetbalance
    intent: Get a wallet's token balance
    question: What is the current balance of a wallet on a DeFi chain?
  - id: chainGetblock
    intent: Get a blockchain block
    question: What transactions are in a particular block?
  phrasing_ops: 22
  slug: blockdaemon-chain-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Compile And Send API from Blockdaemon — 1 operation(s) for compile and send.
  name: Blockdaemon Compile And Send API
  phrasing_intents:
  - id: TxCompileAndSend
    intent: Compile and broadcast an unsigned EVM transaction
    question: How do I broadcast an unsigned Ethereum transaction?
  phrasing_ops: 1
  slug: blockdaemon-compile-and-send-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Compile API from Blockdaemon — 1 operation(s) for compile.
  name: Blockdaemon Compile API
  phrasing_intents:
  - id: TxCompile
    intent: Compile an unsigned transaction
    question: How do I turn an unsigned transaction into a signed one for a blockchain?
  phrasing_ops: 1
  slug: blockdaemon-compile-api
- baseURL_template: '{server}'
  baseurl_source: spec_template
  description: Configuration information operations
  name: Blockdaemon Configuration API
  phrasing_intents:
  - id: getAuditSigningPublicKey
    intent: Get the audit log signing public key
    question: Which public key signs the audit logs?
  - id: getAuthenticationInfo
    intent: List available authentication methods
    question: What authentication methods are available for the TSM?
  phrasing_ops: 2
  slug: blockdaemon-configuration-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Cosmos endpoints
  name: Blockdaemon Cosmos API
  phrasing_intents:
  - id: getCosmosDeactivatableAmount
    intent: Get staked tokens I can undelegate
    question: How much of my staked ATOMs can I undelegate right now?
  - id: postCosmosDeactivationIntent
    intent: Submit an undelegation intent
    question: How do I undelegate ATOMs from a validator?
  - id: getCosmosDeactivationIntents
    intent: List deactivation intents
    question: Which validator withdrawals are in progress for my Cosmos delegations?
  - id: postCosmosRestakeIntent
    intent: Move stake to another validator
    question: How do I redelegate my ATOMs from one validator to another?
  - id: getCosmosRestakeIntents
    intent: List restake intents
    question: What restake plans are scheduled on my Cosmos network?
  - id: getCosmosWithdrawableRewardsAmount
    intent: Get withdrawable rewards
    question: How much reward income can I withdraw?
  - id: postCosmosRewardsWithdrawalIntent
    intent: Withdraw only staking rewards
    question: Can I withdraw just my staked rewards without touching the staked tokens?
  - id: postCosmosStakeIntent
    intent: Stake tokens to a validator
    question: How do I stake ATOMs to a validator?
  phrasing_ops: 8
  slug: blockdaemon-cosmos-api
- baseURL: https://svc.blockdaemon.com/reporting/staking
  baseurl_source: spec
  description: The Cosmos Staking Reporting API from Blockdaemon — 6 operation(s) for cosmos staking reporting.
  name: Blockdaemon Cosmos Staking Reporting API
  phrasing_intents:
  - id: getHealthCosmos
    intent: Check Cosmos rewards processing health
    question: Is the Cosmos rewards processing system healthy right now?
  - id: getRewardsCosmos
    intent: Stream Cosmos rewards for addresses
    question: How do I stream rewards for a list of Cosmos addresses over a time range?
  - id: getRewardsSingleCosmos
    intent: Stream rewards for one Cosmos address
    question: How do I see the rewards earned by a single Cosmos address?
  - id: getStatusesCosmos
    intent: Stream staking statuses for addresses
    question: How do I stream the staking status of many addresses?
  - id: getStatusCosmos
    intent: Get staking status for an address
    question: What is the staking status of a specific address?
  - id: getYieldsCosmos
    intent: Stream yield summaries for addresses
    question: How do I get yield summaries for staked addresses over a time range?
  phrasing_ops: 6
  slug: blockdaemon-cosmos-staking-reporting-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Create API from Blockdaemon — 2 operation(s) for create.
  name: Blockdaemon Create API
  phrasing_intents:
  - id: TxCreate
    intent: Create an unsigned transaction for a blockchain
    question: How do I create raw unsigned transaction data for a blockchain before signing?
  - id: TxCreateToken
    intent: Create an unsigned token transfer transaction
    question: How do I create an unsigned transaction for a token transfer?
  phrasing_ops: 2
  slug: blockdaemon-create-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Decode API from Blockdaemon — 1 operation(s) for decode.
  name: Blockdaemon Decode API
  phrasing_intents:
  - id: TxDecode
    intent: Decode a transaction
    question: How do I decode a raw transaction bytes string?
  phrasing_ops: 1
  slug: blockdaemon-decode-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Derive Signing Payload API from Blockdaemon — 1 operation(s) for derive signing payload.
  name: Blockdaemon Derive Signing Payload API
  phrasing_intents:
  - id: TxDeriveSigningPayload
    intent: Derive a signing payload from an unsigned transaction
    question: How do I get the signing payload for an unsigned transaction before I broadcast it?
  phrasing_ops: 1
  slug: blockdaemon-derive-signing-payload-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for operations related to decentralized exchange
  name: Blockdaemon Dex API
  phrasing_intents:
  - id: dexAddliquidity
    intent: Add liquidity to a DEX pool
    question: How do I deposit tokens into a Uniswap-style liquidity pool?
  - id: dexCancelorder
    intent: Cancel a pending DEX limit order
    question: How do I cancel a limit order I posted on a DEX?
  - id: dexCreateorder
    intent: Create a limit order on a DEX
    question: How do I create a DEX limit order that sells WETH for USDC?
  - id: dexFillorder
    intent: Fill an existing DEX limit order
    question: How do I fill a DEX limit order I already created?
  - id: dexGetactiveamount
    intent: Get a maker's active amount on a token
    question: How much of a token is a maker currently using in active positions?
  - id: dexGethistoricaltimeseries
    intent: Get historical price data for a DEX pool
    question: Can I get a time series of trade prices for a DEX pool?
  - id: dexGethistoricaltransactions
    intent: Get historical swaps for a DEX pool
    question: Can I audit past swap transactions for a DEX pool?
  - id: dexGetindividualposition
    intent: Get a wallet's liquidity positions across DEX pools
    question: Which DEX pools is a wallet providing liquidity to?
  phrasing_ops: 30
  slug: blockdaemon-dex-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Estimate Fee API from Blockdaemon — 1 operation(s) for estimate fee.
  name: Blockdaemon Estimate Fee API
  phrasing_intents:
  - id: TxEstimateFee
    intent: Estimate a transaction fee
    question: How much will a transaction cost on a given chain?
  phrasing_ops: 1
  slug: blockdaemon-estimate-fee-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Ethereum endpoints
  name: Blockdaemon Ethereum API
  phrasing_intents:
  - id: generateEthereumLaunchpadDeposit
    intent: Generate a Launchpad deposit JSON file
    question: How do I get the deposit file for validators I want to fund through the Ethereum Deposit Launchpad website?
  - id: postEthereumCompoundingIntent
    intent: Consolidate validator balances
    question: How do I consolidate balances from one validator into another?
  - id: ActiveExitingQueueProgress
    intent: Estimate progress in the active-exiting queue
    question: How far along are my validators in the active-exiting queue?
  - id: PendingQueuedProgress
    intent: Estimate progress in the pending-queued queue
    question: How far along are my validators in the pending-queued queue?
  - id: generateSignedVoluntaryExit
    intent: Generate a signed voluntary exit message
    question: How do I generate a signed exit message for a validator?
  - id: postEthereumStakeIntent
    intent: Reserve validators for staking with an unsigned tx
    question: Can I reserve validators for staking by sending an unsigned transaction instead of funding a deposit launchpad?
  - id: postEthereumTopUpIntent
    intent: Add balance to existing validators
    question: How do I add more ETH to validators I already staked?
  - id: exitEthereumValidator
    intent: Exit a single validator
    question: How do I exit one validator from Ethereum?
  phrasing_ops: 13
  slug: blockdaemon-ethereum-api
- baseURL: https://svc.blockdaemon.com/reporting/staking
  baseurl_source: spec
  description: The Ethereum Staking Reporting API from Blockdaemon — 10 operation(s) for ethereum staking reporting.
  name: Blockdaemon Ethereum Staking Reporting API
  phrasing_intents:
  - id: getDeposits
    intent: Look up staking deposit records
    question: Which validator deposits were made to a given withdrawal address?
  - id: getHealth2
    intent: Check staking reward processing health
    question: Has staking reward processing caught up on my network?
  - id: getV2EthereumByNetworkPubkeys
    intent: Find validator keys for a withdrawal address
    question: Which validator public keys are linked to a withdrawal address?
  - id: getRewards2
    intent: Stream staking rewards for addresses
    question: How much staking reward did my validators earn over a period?
  - id: getRewardsSingle2
    intent: Get staking rewards for one validator
    question: How much did a single validator earn in rewards this epoch?
  - id: getStatsEthereum
    intent: Get staking stats for a validator
    question: What are the 30- and 90-day yields and rewards for my validator?
  - id: putStatsEthereum
    intent: Preemptively track staking stats for an address
    question: How do I start tracking yield stats for a validator before it earns anything?
  - id: getStatuses2
    intent: Stream validator statuses
    question: Which validators are active, exited or slashed right now?
  phrasing_ops: 11
  slug: blockdaemon-ethereum-staking-reporting-api
- baseURL_template: https://svc.blockdaemon.com/universal/{version}
  baseurl_source: spec_template
  description: The Fee estimator API from Blockdaemon — 1 operation(s) for fee estimator.
  name: Blockdaemon Fee estimator API
  phrasing_intents:
  - id: GetFeeEstimate
    intent: Estimate a transaction fee
    question: How much will a transaction cost on a given network?
  phrasing_ops: 1
  slug: blockdaemon-fee-estimator-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for operations related to fungible tokens
  name: Blockdaemon Fungibletoken API
  phrasing_intents:
  - id: fungibletokenApprove
    intent: Approve a spender to withdraw tokens
    question: How do I let a dApp spend my ERC-20 tokens?
  - id: fungibletokenConvertbasetokentowraptoken
    intent: Wrap native tokens into wrapped tokens
    question: How do I convert ETH into WETH?
  - id: fungibletokenConvertwraptokentobasetoken
    intent: Unwrap wrapped tokens back to base tokens
    question: How do I turn WETH back into ETH?
  - id: fungibletokenGettokendetails
    intent: Get ERC-20 token details
    question: What is the name, symbol and decimals of a token?
  - id: fungibletokenGettokensupply
    intent: Get a token's supply across chains
    question: What is the total supply of a token on each chain?
  - id: fungibletokenGetuserbalance
    intent: Get a user's token balance
    question: How many tokens does a user hold?
  - id: fungibletokenHistoricalWeth
    intent: Get a user's WETH transfer history
    question: How has a user moved WETH over time?
  - id: fungibletokenHistoricallogs
    intent: Get ERC-20 approval and transfer logs
    question: What approvals and transfers has a token had?
  phrasing_ops: 12
  slug: blockdaemon-fungibletoken-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: General endpoints
  name: Blockdaemon General API
  phrasing_intents:
  - id: listCustomerPlans
    intent: List staking plans
    question: Which staking plans have I been given for my protocols?
  - id: listStakeIntents
    intent: List stake intents
    question: What stake intents have I submitted that are still outstanding?
  phrasing_ops: 2
  slug: blockdaemon-general-api
- baseURL_template: '{server}'
  baseurl_source: spec_template
  description: Health check operations
  name: Blockdaemon Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check the health of the TSM node
    question: Is the TSM node up and responding?
  phrasing_ops: 1
  slug: blockdaemon-health-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for operations related to lending and borrowing
  name: Blockdaemon Lendborrow API
  phrasing_intents:
  - id: lendborrowAllow
    intent: Grant or revoke manager permissions
    question: How do I let a manager account operate on my lending account?
  - id: lendborrowBorrow
    intent: Borrow tokens from a lending market
    question: How do I borrow US dollars from Aave or Compound?
  - id: lendborrowBundleactions
    intent: Bundle multiple lending actions into one transaction
    question: Can I deposit, borrow and claim rewards in one atomic transaction?
  - id: lendborrowClaimrewards
    intent: Claim accrued lending rewards
    question: How do I claim the rewards I've earned from lending?
  - id: lendborrowDeposit
    intent: Deposit tokens into a lending market
    question: How do I deposit US dollars into a lending market to earn interest?
  - id: lendborrowDepositWithApproval
    intent: Deposit tokens with an automatic ERC-20 approval
    question: How do I deposit tokens when my allowance is too low?
  - id: lendborrowEntermarket
    intent: Enter a lending market
    question: How do I get approved to deposit into a new lending market?
  - id: lendborrowEntermarketstatus
    intent: Check approval status for a lending market
    question: Have I been approved to deposit into a lending market?
  phrasing_ops: 24
  slug: blockdaemon-lendborrow-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The liquidstaking API from Blockdaemon — 20 operation(s) for liquidstaking.
  name: Blockdaemon Liquidstaking API
  phrasing_intents:
  - id: liquidstakingApprovewithdrawal
    intent: Approve a pending withdrawal
    question: How do I approve a withdrawal request that is waiting on permission?
  - id: liquidstakingBurn
    intent: Burn osETH tokens
    question: Can I permanently remove osETH from circulation?
  - id: liquidstakingClaim
    intent: Claim staking rewards
    question: How do I collect staking rewards I've earned?
  - id: liquidstakingDecreaseallowance
    intent: Reduce a token spending allowance
    question: Can I lower the amount a spender is allowed to use on my behalf?
  - id: liquidstakingDelegate
    intent: Delegate staked assets to an operator
    question: How do I delegate my staked tokens to an operator contract?
  - id: liquidstakingGetallowance
    intent: Get a token allowance
    question: How much of a token is a spender allowed to use on my behalf?
  - id: liquidstakingGetapr
    intent: Get the current staking APR
    question: What is the current staking yield across liquid staking protocols?
  - id: liquidstakingGetprotocolapr
    intent: Get Lido's historical APR
    question: What has been the historical APR for Lido on Ethereum over the last week?
  phrasing_ops: 20
  slug: blockdaemon-liquidstaking-api
- baseURL_template: '{server}'
  baseurl_source: spec_template
  description: System metrics operations
  name: Blockdaemon Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Get system metrics
    question: What system metrics does the TSM management API expose?
  phrasing_ops: 1
  slug: blockdaemon-metrics-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The Native API from Blockdaemon — 1 operation(s) for native.
  name: Blockdaemon Native API
  phrasing_intents:
  - id: ListProtocols
    intent: List supported blockchains and networks
    question: Which blockchains and networks does the native RPC API support?
  phrasing_ops: 1
  slug: blockdaemon-native-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Near endpoints
  name: Blockdaemon NEAR API
  phrasing_intents:
  - id: getNearDeactivatableAmount
    intent: See how much staked NEAR I can deactivate
    question: How much staked NEAR can I deactivate across all my wallets?
  - id: postNearDeactivationIntent
    intent: Deactivate staked NEAR
    question: How do I start deactivating staked NEAR tokens?
  - id: getNearDeactivationIntents
    intent: List pending NEAR deactivation intents
    question: Which NEAR deactivation intents are still outstanding?
  - id: cancelNearDeactivationIntent
    intent: Cancel a NEAR deactivation intent
    question: How do I cancel a deactivation intent I already submitted?
  - id: postNearStakeIntent
    intent: Delegate NEAR to a validator
    question: How do I delegate my NEAR tokens to a validator?
  - id: getNearWithdrawableAmount
    intent: See how much staked NEAR I can withdraw
    question: How much staked NEAR can I withdraw right now?
  - id: postNearWithdrawalIntent
    intent: Withdraw deactivated NEAR
    question: How do I withdraw staked NEAR after it was deactivated?
  - id: getNearWithdrawalIntents
    intent: List pending NEAR withdrawal intents
    question: Which NEAR withdrawal intents are still outstanding?
  phrasing_ops: 8
  slug: blockdaemon-near-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The nft API from Blockdaemon — 5 operation(s) for nft.
  name: Blockdaemon Nft API
  phrasing_intents:
  - id: nftGetbalance
    intent: Count NFTs held by an address
    question: How many NFTs does a wallet hold in a collection?
  - id: nftGetmetadata
    intent: Get NFT collection metadata
    question: What is the name, symbol and image of an NFT collection?
  - id: nftGetowner
    intent: Find the owner of an NFT
    question: Who owns a specific NFT in a collection?
  - id: nftHistoricallogs
    intent: Get NFT event logs in a block range
    question: What transfer events happened for an NFT collection between two blocks?
  - id: nftHistoricaltransactions
    intent: List historical NFT transactions
    question: What were the past transactions for an NFT collection?
  phrasing_ops: 5
  slug: blockdaemon-nft-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The oracle API from Blockdaemon — 2 operation(s) for oracle.
  name: Blockdaemon Oracle API
  phrasing_intents:
  - id: oracleGetprice
    intent: Get a token's price from oracles
    question: What is the price of a token in USDT across supported oracles?
  - id: oracleGetsupportedtokens
    intent: List tokens supported by oracles
    question: Which tokens can I get price feeds for?
  phrasing_ops: 2
  slug: blockdaemon-oracle-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The organization API from Blockdaemon — 1 operation(s) for organization.
  name: Blockdaemon Organization API
  phrasing_intents:
  - id: getOrganizationAuditLogs
    intent: Get organization audit logs
    question: Who changed settings in my organization recently?
  phrasing_ops: 1
  slug: blockdaemon-organization-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The overview API from Blockdaemon — 1 operation(s) for overview.
  name: Blockdaemon Overview API
  phrasing_intents:
  - id: getProtocolOverview
    intent: List protocols and networks for event streams
    question: Which blockchains and networks can I stream events for?
  phrasing_ops: 1
  slug: blockdaemon-overview-api
- baseURL: https://svc.blockdaemon.com/reporting/staking
  baseurl_source: spec
  description: The Polkadot Staking Reporting API from Blockdaemon — 16 operation(s) for polkadot staking reporting.
  name: Blockdaemon Polkadot Staking Reporting API
  phrasing_intents:
  - id: VerifyStakingActivityNominators
    intent: Check which nominators are active
    question: Are these nominator addresses active on Polkadot?
  - id: VerifyStakingActivityNominator
    intent: Check whether one nominator is active
    question: Is a specific Polkadot nominator address active?
  - id: GetHistoricalStakeAndRewardsNominators
    intent: Get a nominator's stake and rewards over time
    question: How much stake and rewards has a list of nominators earned over a period?
  - id: GetHistoricalStakeAndRewardsNominator
    intent: Get one nominator's stake and rewards over time
    question: What stake and rewards has a single nominator earned over a period?
  - id: GetStakeAndRewardsNominators
    intent: Get current stake and rewards for several nominators
    question: What is the current stake and rewards for a list of nominators?
  - id: GetStakeAndRewardsNominator
    intent: Get current stake and rewards for one nominator
    question: What stake and rewards does a single nominator currently hold?
  - id: GetStatusNominators
    intent: Get the status of several nominators
    question: What is the current state of a list of nominator addresses?
  - id: GetStatusNominator
    intent: Get one nominator's staking status
    question: Is a specific nominator address currently active?
  phrasing_ops: 16
  slug: blockdaemon-polkadot-staking-reporting-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Polygon endpoints
  name: Blockdaemon Polygon API
  phrasing_intents:
  - id: postPolygonBootstrappingIntent
    intent: Set up a wallet for delegation
    question: How do I prepare my wallet before delegating Polygon tokens for the first time?
  - id: postPolygonDeactivationIntent
    intent: Unbond stake from a validator
    question: How do I opt out of a validator delegation and get my stake back?
  - id: getPolygonDeactivationIntents
    intent: List unstake requests
    question: Which validators have I asked to unstake from?
  - id: cancelPolygonDeactivationIntent
    intent: Cancel an unstake request
    question: How do I cancel a validator withdrawal request?
  - id: postPolygonRewardsRestakeIntent
    intent: Restake earned rewards
    question: How do I reinvest my staking rewards into more stake?
  - id: postPolygonRewardsWithdrawalIntent
    intent: Withdraw staking rewards
    question: How do I cash out my staking rewards without touching my stake?
  - id: postPolygonStakeIntent
    intent: Delegate tokens to a validator
    question: How do I stake my Polygon tokens to a validator?
  - id: postPolygonWithdrawalIntent
    intent: Withdraw staked tokens
    question: How do I fully withdraw my staked tokens after the unbonding period?
  phrasing_ops: 8
  slug: blockdaemon-polygon-api
- baseURL: https://svc.blockdaemon.com/reporting/staking
  baseurl_source: spec
  description: The Polygon Staking Reporting API from Blockdaemon — 5 operation(s) for polygon staking reporting.
  name: Blockdaemon Polygon Staking Reporting API
  phrasing_intents:
  - id: getHealth
    intent: Check Polygon staking reward processing health
    question: Is Polygon staking reward processing up to date?
  - id: getRewards
    intent: Stream Polygon staking rewards for addresses
    question: How do I stream Polygon staking rewards for a list of addresses?
  - id: getRewardsSingle
    intent: Stream Polygon staking rewards for one address
    question: How much staking reward has one Polygon address earned over a period?
  - id: getStatuses
    intent: Stream Polygon staking statuses for addresses
    question: How do I stream Polygon staking statuses for a list of addresses?
  - id: getStatus
    intent: Get the Polygon staking status of an address
    question: Is a particular Polygon validator or delegator staking?
  phrasing_ops: 5
  slug: blockdaemon-polygon-staking-reporting-api
- baseURL_template: '{server}'
  baseurl_source: spec_template
  description: Application profiling operations
  name: Blockdaemon Profiling API
  phrasing_intents:
  - id: getFGProf
    intent: Get fgprof profiling data
    question: Can I download the fgprof profiling data for a node?
  - id: getPProfIndex
    intent: List pprof profiling profiles
    question: Which pprof profiles are available for a node?
  - id: getPProfProfile
    intent: Get a specific pprof profile
    question: Can I fetch one specific pprof profile by name?
  phrasing_ops: 3
  slug: blockdaemon-profiling-api
- baseURL_template: https://svc.blockdaemon.com/universal/{version}
  baseurl_source: spec_template
  description: The Protocol and Endpoint Support API from Blockdaemon — 2 operation(s) for protocol and endpoint support.
  name: Blockdaemon Protocol and Endpoint Support API
  phrasing_intents:
  - id: GetProtocolsList
    intent: List supported protocols and networks
    question: Which blockchains and networks does Blockdaemon support?
  - id: GetProtocolEndpoints
    intent: Get supported endpoints for a network
    question: Which endpoints does a given protocol and network support?
  phrasing_ops: 2
  slug: blockdaemon-protocol-and-endpoint-support-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The rule API from Blockdaemon — 2 operation(s) for rule.
  name: Blockdaemon Rule API
  phrasing_intents:
  - id: findRules
    intent: List event streaming rules
    question: Which event streaming rules are configured in my account?
  - id: addRule
    intent: Create an event streaming rule
    question: How do I create a new rule that filters events on a network?
  - id: findRuleById
    intent: Get an event streaming rule
    question: What condition and target does a particular streaming rule have?
  - id: deleteRule
    intent: Delete an event streaming rule
    question: How do I remove a streaming rule I no longer need?
  - id: updateRule
    intent: Update an event streaming rule
    question: Can I deactivate an existing streaming rule without deleting it?
  phrasing_ops: 5
  slug: blockdaemon-rule-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The rwa API from Blockdaemon — 10 operation(s) for rwa.
  name: Blockdaemon Rwa API
  phrasing_intents:
  - id: rwaBurn
    intent: Burn custom tokens from circulation
    question: How do I permanently remove tokens from circulation on a real-world asset token contract?
  - id: rwaFreeze
    intent: Freeze an account's trustline to an asset
    question: How do I stop an account from trading an asset by revoking its trustline?
  - id: rwaGetallassets
    intent: List all assets on a real-world asset contract
    question: What tokenized assets are registered on a real-world asset contract?
  - id: rwaGetasset
    intent: Get one asset's details on a real-world asset contract
    question: What are the metadata and ownership details of a single tokenized asset?
  - id: rwaGetownerassets
    intent: List assets owned by a wallet on a real-world asset contract
    question: Which tokenized assets does a wallet hold on a real-world asset contract?
  - id: rwaIssue
    intent: Issue new tokens on a real-world asset contract
    question: How do I mint new tokens for a real-world asset contract?
  - id: rwaRegister
    intent: Register a real-world asset on a blockchain
    question: How do I tokenize a real-world asset and register it on the blockchain?
  - id: rwaSettrustline
    intent: Set a trustline on a real-world asset contract
    question: How do I authorize a distributor to hold an asset on a real-world asset contract?
  phrasing_ops: 10
  slug: blockdaemon-rwa-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Send API from Blockdaemon — 1 operation(s) for send.
  name: Blockdaemon Send API
  phrasing_intents:
  - id: TxSend
    intent: Submit a signed transaction to a network
    question: How do I push a transaction I already signed onto a blockchain?
  phrasing_ops: 1
  slug: blockdaemon-send-api
- baseURL: https://svc.blockdaemon.com/boss
  baseurl_source: spec
  description: Solana endpoints
  name: Blockdaemon Solana API
  phrasing_intents:
  - id: getSolanaDeactivatableAmount
    intent: See how much stake can be deactivated
    question: How much staked SOL is currently deactivatable across my wallets?
  - id: postSolanaDeactivationIntent
    intent: Request to deactivate staked SOL
    question: How do I start deactivating staked SOL?
  - id: getSolanaDeactivationIntents
    intent: List pending stake deactivation intents
    question: Which validator deactivation intents are still outstanding?
  - id: cancelSolanaDeactivationIntent
    intent: Cancel a stake deactivation intent
    question: How do I cancel a deactivation intent I issued by mistake?
  - id: getStakeAccountsSolana
    intent: List stake accounts on Solana
    question: Which stake accounts do I have on Solana?
  - id: postSolanaStakeIntent
    intent: Delegate tokens to a validator
    question: How do I delegate my tokens to a validator?
  - id: getSolanaWithdrawableAmount
    intent: Get how much staked SOL can be withdrawn
    question: How much of my staked SOL can I withdraw?
  - id: postSolanaWithdrawalIntent
    intent: Request to withdraw staked SOL
    question: How do I withdraw staked SOL to my wallet?
  phrasing_ops: 17
  slug: blockdaemon-solana-api
- baseURL: https://svc.blockdaemon.com/reporting/staking
  baseurl_source: spec
  description: The Solana Staking Reporting API from Blockdaemon — 8 operation(s) for solana staking reporting.
  name: Blockdaemon Solana Staking Reporting API
  phrasing_intents:
  - id: getHealth1
    intent: Check Solana reward processing health
    question: Is Solana reward processing up to date on the network?
  - id: getRewards1
    intent: Stream Solana staking rewards for addresses
    question: How much staking reward has each validator paid out on Solana?
  - id: getRewardsSingle1
    intent: Stream Solana rewards for one address
    question: How much reward has a single Solana validator or delegate earned this epoch?
  - id: getStatsSolana
    intent: Get Solana validator stats
    question: What are the 30- and 90-day yields for a validator?
  - id: putStatsSolana
    intent: Preemptively track a validator's stats
    question: How do I start tracking stats for a validator before querying it?
  - id: getStatuses1
    intent: Stream Solana status for addresses
    question: How do I stream Solana status for a list of validator addresses?
  - id: getStatus1
    intent: Get Solana status for an address
    question: What is the status of a validator address?
  - id: getYieldsSolana
    intent: Stream Solana network-wide staking yields
    question: What are the network-wide staking yields on Solana per validator over a time range?
  phrasing_ops: 9
  slug: blockdaemon-solana-staking-reporting-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The stablecoin API from Blockdaemon — 1 operation(s) for stablecoin.
  name: Blockdaemon Stablecoin API
  phrasing_intents:
  - id: stablecoinGetprice
    intent: Get the price of a stablecoin
    question: What is the latest USDT-denominated price of a stablecoin?
  phrasing_ops: 1
  slug: blockdaemon-stablecoin-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: API endpoints for supported chains or protocols
  name: Blockdaemon Support API
  phrasing_intents:
  - id: getapimetadatav2
    intent: List DeFi API endpoints and protocol IDs
    question: Which DeFi chains and protocol IDs does the API support for a given category and endpoint?
  phrasing_ops: 1
  slug: blockdaemon-support-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The synthetic API from Blockdaemon — 3 operation(s) for synthetic.
  name: Blockdaemon Synthetic API
  phrasing_intents:
  - id: syntheticDepositpeggedtoken
    intent: Deposit synthetic tokens into Synthetix
    question: How do I deposit sUSD into Synthetix on a specific chain?
  - id: syntheticGetprice
    intent: Get the price of synthetic tokens in protocol tokens
    question: How many protocol tokens do I get for a given amount of sUSD?
  - id: syntheticWithdrawpeggedtoken
    intent: Withdraw synthetic tokens from Synthetix
    question: How do I claim my synthetic tokens back from Synthetix?
  phrasing_ops: 3
  slug: blockdaemon-synthetic-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The target API from Blockdaemon — 5 operation(s) for target.
  name: Blockdaemon Target API
  phrasing_intents:
  - id: findTargets
    intent: List event streaming targets
    question: Which targets have I configured for event streaming?
  - id: addTarget
    intent: Create an event streaming target
    question: How do I add a new target to stream events to?
  - id: findTargetById
    intent: Get an event streaming target
    question: What type and settings does one target have?
  - id: deleteTarget
    intent: Delete an event streaming target
    question: How do I remove a target I no longer stream to?
  - id: updateTarget
    intent: Replace an event streaming target
    question: How do I fully replace an existing target's settings?
  - id: patchTarget
    intent: Partially update an event streaming target
    question: Can I change just the description of an existing target?
  - id: getTargetLogsById
    intent: Get logs for an event streaming target
    question: What did my target fail to deliver, according to its logs?
  - id: validateMessageSend
    intent: Validate a message template for a target
    question: Will a message template I send to this target be valid?
  phrasing_ops: 9
  slug: blockdaemon-target-api
- baseURL: https://svc.blockdaemon.com/sia
  baseurl_source: spec
  description: The TON API from Blockdaemon — 1 operation(s) for ton.
  name: Blockdaemon TON API
  phrasing_intents:
  - id: CreateNotification
    intent: Notify an exit validator request
    question: How do I request an exit from a validator pool on TON?
  phrasing_ops: 1
  slug: blockdaemon-ton-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Transaction API API from Blockdaemon — 1 operation(s) for transaction api.
  name: Blockdaemon Transaction API
  phrasing_intents:
  - id: GetOverview
    intent: List transaction endpoints for a chain
    question: Which transaction endpoints does a blockchain support?
  phrasing_ops: 1
  slug: blockdaemon-transaction-api-api
- baseURL_template: https://svc.blockdaemon.com/universal/{version}
  baseurl_source: spec_template
  description: The Transactions API from Blockdaemon — 3 operation(s) for transactions.
  name: Blockdaemon Transactions API
  phrasing_intents:
  - id: GetTxsByAddress
    intent: List transactions for an address
    question: What transactions has a given address been involved in?
  - id: GetTxByHash
    intent: Get a transaction by hash
    question: How do I look up a single transaction by its hash?
  - id: GetTxOutputByHashAndIndex
    intent: Get an output of a transaction
    question: How do I read one output of a transaction by its index?
  phrasing_ops: 3
  slug: blockdaemon-transactions-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The variable API from Blockdaemon — 2 operation(s) for variable.
  name: Blockdaemon Variable API
  phrasing_intents:
  - id: findVariables
    intent: List event streaming variables
    question: Which variables are available for my event streams?
  - id: addVariable
    intent: Create an event streaming variable
    question: How do I add a new variable to my event streams?
  - id: findVariableById
    intent: Get an event streaming variable
    question: What type and description does a particular variable have?
  - id: deleteVariable
    intent: Delete an event streaming variable
    question: How do I remove a variable from my event streams?
  - id: updateVariable
    intent: Update an event streaming variable
    question: How do I change the type of an existing variable?
  phrasing_ops: 5
  slug: blockdaemon-variable-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The variable_values API from Blockdaemon — 2 operation(s) for variable_values.
  name: Blockdaemon Variable Values API
  phrasing_intents:
  - id: findVariableValues
    intent: List values of a streaming variable
    question: What values have been stored for a streaming variable?
  - id: addVariableValue
    intent: Add a value to a streaming variable
    question: How do I add a new value to a streaming variable?
  - id: deleteVariableValueByValue
    intent: Delete a streaming variable value by its value
    question: How do I remove a specific value from a streaming variable?
  - id: deleteVariableValue
    intent: Delete one value of a streaming variable
    question: How do I remove a single value from a streaming variable?
  phrasing_ops: 4
  slug: blockdaemon-variable-values-api
- baseURL: https://svc.blockdaemon.com/tx/v1
  baseurl_source: spec
  description: The Verify API from Blockdaemon — 1 operation(s) for verify.
  name: Blockdaemon Verify API
  phrasing_intents:
  - id: TxVerify
    intent: Verify a signed transaction
    question: How do I check that a signed transaction matches the expected parameters?
  phrasing_ops: 1
  slug: blockdaemon-verify-api
- baseURL: https://svc.blockdaemon.com/streaming/v2
  baseurl_source: spec
  description: The webhook API from Blockdaemon — 1 operation(s) for webhook.
  name: Blockdaemon Webhook API
  phrasing_intents:
  - id: webhookReceive
    intent: Receive verified webhook messages
    question: How does a webhook target receive messages after signature verification?
  phrasing_ops: 1
  slug: blockdaemon-webhook-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The weth API from Blockdaemon — 2 operation(s) for weth.
  name: Blockdaemon Weth API
  phrasing_intents:
  - id: wethGetbalance
    intent: Get a wallet's WETH balance
    question: How much WETH does a wallet hold across all chains?
  - id: wethHistoricalLogs
    intent: Get WETH deposit and withdrawal history
    question: Which WETH deposits and withdrawals happened on a chain between two blocks?
  phrasing_ops: 2
  slug: blockdaemon-weth-api
- baseURL: https://svc.blockdaemon.com
  baseurl_source: spec
  description: The yieldaggregator API from Blockdaemon — 15 operation(s) for yieldaggregator.
  name: Blockdaemon Yieldaggregator API
  phrasing_intents:
  - id: yieldaggregatorAddliquidity
    intent: Add liquidity to a yield aggregator market
    question: How do I deposit tokens into a yield aggregator market to earn yield?
  - id: yieldaggregatorDepositpool
    intent: Deposit tokens into a yield-generating pool
    question: How do I deposit tokens into a yield-generating pool on a supported blockchain?
  - id: yieldaggregatorDepositvault
    intent: Deposit tokens into a yield-generating vault
    question: How do I deposit tokens into a yield-generating vault?
  - id: yieldaggregatorGetbalance
    intent: Get a user's yield aggregator balance
    question: How much liquidity does a user have in a yield aggregator vault or pool?
  - id: yieldaggregatorGetmarketdata
    intent: Get financial data for a yield market
    question: What are the liquidity, volume and token supply of a yield market?
  - id: yieldaggregatorGetmarkets
    intent: List yield markets
    question: Which yield markets are available on the yield aggregator?
  - id: yieldaggregatorGetmarkettokens
    intent: Get token configuration for a yield market
    question: What mint and redeem tokens does a yield market use?
  - id: yieldaggregatorGetvaults
    intent: List yield-generating vaults
    question: Which yield-generating vaults exist for a token?
  phrasing_ops: 15
  slug: blockdaemon-yieldaggregator-api
artifact_total: 172
asyncapis:
- description: ''
  name: Blockdaemon Webhooks
  slug: blockdaemon-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/blockdaemon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/blockdaemon/mcp/blockdaemon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/blockdaemon-mcp.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/asyncapi/blockdaemon-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/blockdaemon-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/blockdaemon/changelog/blockdaemon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/blockdaemon-changelog.yml
- group: build
  href: https://artifacts.apis.io/blockdaemon/integrations/blockdaemon-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/blockdaemon-integration-edges.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.blockdaemon.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.blockdaemon.com/reference
- group: other
  href: https://artifacts.apis.io/blockdaemon/capabilities/blockdaemon-capability-edges.yml
  title: Blockdaemon Business Capability Map
  type: CapabilityMap
  url: capabilities/blockdaemon-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/blockdaemon/agentic-access/blockdaemon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/blockdaemon-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/rules/blockdaemon-rules.yml
  title: ''
  type: Spectral
  url: rules/blockdaemon-rules.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/rules/blockdaemon-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/blockdaemon-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/data-model/blockdaemon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/blockdaemon-data-model.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/conventions/blockdaemon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/blockdaemon-conventions.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/conventions/blockdaemon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/blockdaemon-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.blockdaemon.com/security
- group: design
  href: https://artifacts.apis.io/blockdaemon/errors/blockdaemon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/blockdaemon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/conformance/blockdaemon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/blockdaemon-conformance.yml
- group: agent
  href: https://artifacts.apis.io/blockdaemon/llms/blockdaemon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blockdaemon-llms.txt
- group: auth
  href: https://artifacts.apis.io/blockdaemon/well-known/blockdaemon-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blockdaemon-status-security.txt
- group: agent
  href: https://artifacts.apis.io/blockdaemon/well-known/blockdaemon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blockdaemon-well-known.yml
- group: other
  href: https://artifacts.apis.io/blockdaemon/hosts/blockdaemon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blockdaemon-hosts.yml
- group: other
  href: https://artifacts.apis.io/blockdaemon/vendors/blockdaemon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blockdaemon-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.blockdaemon.com/press
- group: auth
  href: https://artifacts.apis.io/blockdaemon/authentication/blockdaemon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/blockdaemon-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.blockdaemon.com/
- group: auth
  href: https://artifacts.apis.io/blockdaemon/security/blockdaemon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blockdaemon-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blockdaemon/security/blockdaemon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blockdaemon-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.blockdaemon.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blockdaemon.com
- group: docs
  title: Guides Home
  type: Documentation
  url: https://docs.blockdaemon.com/docs/homepage-guides
- group: start
  title: Blockdaemon API Suite
  type: Portal
  url: https://docs.blockdaemon.com/reference/blockdaemon-api-suite
- group: docs
  title: API Suite Overview
  type: Documentation
  url: https://docs.blockdaemon.com/docs/apisuite-overview
- group: docs
  title: API Suite Dashboard
  type: Documentation
  url: https://docs.blockdaemon.com/docs/api-suite-dashboard
- group: start
  title: API Suite Quickstart
  type: GettingStarted
  url: https://docs.blockdaemon.com/docs/quick-start-blockdaemon-api-suite
- group: start
  title: Send Your First API Request
  type: GettingStarted
  url: https://docs.blockdaemon.com/docs/send-your-first-api-request
- group: auth
  title: Authentication
  type: Authentication
  url: https://docs.blockdaemon.com/docs/authentication
- group: design
  title: Error Handling
  type: ErrorCodes
  url: https://docs.blockdaemon.com/docs/error-handling
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://docs.blockdaemon.com/docs/rate-limits
- group: docs
  title: Compute Units
  type: Documentation
  url: https://docs.blockdaemon.com/docs/compute-units
- group: docs
  title: Pagination
  type: Documentation
  url: https://docs.blockdaemon.com/docs/pagination
- group: docs
  title: Historical Data
  type: Documentation
  url: https://docs.blockdaemon.com/docs/historical-data
- group: docs
  title: Supported Chains
  type: Documentation
  url: https://docs.blockdaemon.com/docs/supported-chains
- group: docs
  title: Business Verification (KYB)
  type: Documentation
  url: https://docs.blockdaemon.com/docs/business-verification-kyb
- group: docs
  title: Subscription Management
  type: Documentation
  url: https://docs.blockdaemon.com/docs/subscription-management
- group: docs
  title: MCP Server
  type: Documentation
  url: https://docs.blockdaemon.com/docs/mcp
- group: docs
  title: LLMs.txt Index
  type: Documentation
  url: https://docs.blockdaemon.com/llms.txt
- group: docs
  title: Dedicated Nodes
  type: Documentation
  url: https://docs.blockdaemon.com/docs/blockchain-nodes
- group: docs
  title: Custom Solutions
  type: Documentation
  url: https://docs.blockdaemon.com/docs/custom-solutions
- group: docs
  title: Earn Stack Overview
  type: Documentation
  url: https://docs.blockdaemon.com/docs/earn-overview
- group: docs
  title: Earn Widget
  type: Documentation
  url: https://docs.blockdaemon.com/docs/widget
- group: docs
  title: Earn Widget Embed Guide
  type: Documentation
  url: https://docs.blockdaemon.com/docs/widget-embed-guide
- group: docs
  title: Canton Network
  type: Documentation
  url: https://docs.blockdaemon.com/docs/canton-overview
- group: docs
  title: Tempo Network
  type: Documentation
  url: https://docs.blockdaemon.com/docs/tempo
- group: docs
  title: LayerZero / Animoca-Blockdaemon DVN
  type: Documentation
  url: https://docs.blockdaemon.com/docs/layerzero-overview
- group: operate
  title: Blockdaemon Status
  type: StatusPage
  url: https://status.blockdaemon.com/
- group: operate
  title: Support Portal
  type: Support
  url: https://www.blockdaemon.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blockdaemon.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blockdaemon.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.blockdaemon.com/blog
- group: company
  title: Press
  type: Blog
  url: https://www.blockdaemon.com/press
- group: company
  title: About Blockdaemon
  type: AboutUs
  url: https://www.blockdaemon.com/about
- group: company
  title: Careers
  type: Careers
  url: https://www.blockdaemon.com/careers
- group: operate
  title: Contact
  type: Contact
  url: https://www.blockdaemon.com/contact
- group: company
  title: Blockdaemon LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/blockdaemon
- group: other
  title: Blockdaemon X
  type: X
  url: https://twitter.com/Blockdaemon
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Blockdaemon
- group: build
  title: BuilderVault Web3 Provider
  type: SDKs
  url: https://github.com/Blockdaemon/buildervault-web3-provider
- group: build
  title: BuilderVault Helm Chart
  type: Tools
  url: https://github.com/Blockdaemon/builder-vault-helm
- group: docs
  title: Institutional Vault Automated Approver Service
  type: ReferenceImplementation
  url: https://github.com/Blockdaemon/automated-approver-service
- group: build
  title: Chain Sink
  type: Tools
  url: https://github.com/Blockdaemon/chain_sink
- group: build
  title: Chain Watch Event Streaming Demo
  type: CodeExamples
  url: https://github.com/Blockdaemon/demo-event-streaming
- group: build
  title: Staking API Demo
  type: CodeExamples
  url: https://github.com/Blockdaemon/demo-stakingAPI
- group: build
  title: BuilderVault Token Deployment Demo
  type: CodeExamples
  url: https://github.com/Blockdaemon/demo-buildervault-token-deployment
- group: build
  title: BuilderVault Wallet Transact Demo
  type: CodeExamples
  url: https://github.com/Blockdaemon/demo-buildervault-wallettransact
- group: build
  title: Solana AccountsDB Kafka Plugin
  type: Tools
  url: https://github.com/Blockdaemon/solana-accountsdb-plugin-kafka
- group: build
  title: Solana Cluster Snapshot Tools
  type: Tools
  url: https://github.com/Blockdaemon/solana-cluster
- group: build
  title: Solana SSDN Gossip Client
  type: Tools
  url: https://github.com/Blockdaemon/agave-snapshot-gossip-client
- group: build
  title: Solana SSDN Snapshot Uploader
  type: Tools
  url: https://github.com/Blockdaemon/agave-snapshot-uploader
- group: build
  title: Pyth Network Prometheus Exporter
  type: Tools
  url: https://github.com/Blockdaemon/pyth-exporter
- group: build
  title: Pyth Go Client
  type: SDKs
  url: https://github.com/Blockdaemon/pyth-go
- group: build
  title: EVM Trackooor
  type: Tools
  url: https://github.com/Blockdaemon/EVM-trackooor
- group: build
  title: Validator Ownership Verification
  type: Tools
  url: https://github.com/Blockdaemon/validator-ownership-verification
- group: build
  title: EIP-7702 Gas Sponsorship Prototype
  type: CodeExamples
  url: https://github.com/Blockdaemon/prototype-eip7702-gas-sponsorship
- group: other
  title: Media Kit
  type: BrandAssets
  url: https://github.com/Blockdaemon/media-kit
- group: commercial
  href: https://artifacts.apis.io/blockdaemon/plans/blockdaemon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blockdaemon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blockdaemon/rate-limits/blockdaemon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blockdaemon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blockdaemon/finops/blockdaemon-finops.yml
  title: ''
  type: FinOps
  url: finops/blockdaemon-finops.yml
- group: design
  href: https://artifacts.apis.io/blockdaemon/json-ld/blockdaemon-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/blockdaemon-context.jsonld
- group: design
  href: https://artifacts.apis.io/blockdaemon/vocabulary/blockdaemon-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/blockdaemon-vocabulary.yml
coverage:
  checked: '2026-12-07'
  detail: API host https://api.blockdaemon.com/openapi.json returns 403, showing the contract is behind an authentication wall.
  evidence:
  - status: 403
    url: https://api.blockdaemon.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-25T00:00:00.000Z'
description: Blockdaemon is an institutional blockchain infrastructure company founded in 2017 by Konstantin Richter. It runs production node infrastructure, staking, indexed data, DeFi, custody, and tokenization services across 80+ blockchain protocols for 400+ institutional clients including Goldman Sachs, Microsoft, JP Morgan, and Citi Ventures. The Blockdaemon API Suite bundles a unified Data API (Ubiquity), JSON-RPC nodes, a Staking API, Staking Reporting API, DeFi aggregator (expand.network), Token Pricing API, Chain Watch event streaming, and a Management API. Wallet products include Builder Vault TSM (MPC for builders), Institutional Vault (self-hosted MPC custody with Automated Approver Service), and Wallet Transact. Earn Stack covers a no-code embeddable Earn Widget plus liquid staking and restaking. Compute Unit metering, triple-mode authentication, an MCP server, and SOC 2 Type II / ISO 27001 certifications round out the platform. $110B+ in digital assets secured and $10B+ staked
  on Blockdaemon validators.
examples:
- key_count: 3
  name: Blockdaemon Chainwatch Event Example
  slug: blockdaemon-chainwatch-event-example
- key_count: 2
  name: Blockdaemon Getbalances Example
  slug: blockdaemon-getbalances-example
- key_count: 2
  name: Blockdaemon Staking Intent Example
  slug: blockdaemon-staking-intent-example
features:
- Unified Data API (Ubiquity) across 50+ blockchains with consistent block, transaction, balance, UTXO, and fee endpoints
- Shared and Dedicated JSON-RPC + WebSocket nodes for Bitcoin, Ethereum, Solana, Polygon, Arbitrum, Avalanche, Base, Optimism, Cosmos, Polkadot, NEAR, Cardano, Stellar, XRP, Tron, Monad, Hyperliquid, and more
- Institutional Staking API across Ethereum, Solana, Cosmos, Polkadot, Polygon, NEAR, Cardano, Avalanche, Binance
- Staking Reporting API for unified rewards, validator status, and financial summaries
- DeFi API (expand.network) with DEX, bridge, and lending aggregation across 200+ protocols
- Token Pricing & Metadata API (Beta) with tag-based filtering
- Chain Watch event streaming with webhooks, Kafka, and WebSocket targets
- Management API with current-period Compute Unit and request metrics plus audit logs
- Builder Vault TSM — MPC wallet platform with EVM Web3 provider, Helm chart, and ERC-token demos
- Institutional Vault — self-hosted MPC vault with Automated Approver Service for policy-driven signing
- Wallet Transact toolbox for scaling multi-chain wallet operations
- Earn Widget — no-code embeddable staking and DeFi UI across Ethereum, Solana, and more
- LayerZero DVN — Animoca-Blockdaemon DVN for cross-chain messaging
- Canton Network super validators, validators, and Canton Wallet Gateway for institutional tokenization
- Tempo Network validators, TIP-20 issuance, TIP-403 compliance, stablecoin gas support
- Solana Snapshot Delivery Network (SSDN) gossip client, uploader, and AccountsDB Kafka plugin
- Pyth Network publisher tooling — Prometheus exporter and Go client
- EIP-5792 and EIP-7702 transaction batching support in the DeFi API
- Compute Unit metering with XS/S/M/L/XL/Egress/Batch tiers
- Triple-mode authentication: Bearer, X-API-Key header, or apiKey query parameter
- MCP server at docs.blockdaemon.com/mcp for AI agent access to docs and APIs
- Status page at status.blockdaemon.com with per-component health
- SOC 2 Type II (June 2025) and ISO 27001 (July 2022) certifications; OFAC compliant
- 70+ points of presence globally; offices in San Francisco, Galway, London, Singapore, Newcastle, NYC, Abu Dhabi
- 400+ institutional customers including Goldman Sachs, Microsoft, JP Morgan, Citi Ventures
- $110B+ digital assets secured; $10B+ staked on Blockdaemon validators; 250K+ nodes launched; 80+ protocols
finops:
- has_sources: true
  method: generated
  name: Blockdaemon Finops
  primary_unit: compute_unit
  service_category: Blockchain Infrastructure
  slug: blockdaemon-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blockdaemon.png
json_schemas:
- name: ApiKeyCreateRequest
  property_count: 2
  slug: blockdaemon-api-key-create-request
- name: ApiKeyCreateResponse
  property_count: 2
  slug: blockdaemon-api-key-create-response
- name: ApiKeyListResponse
  property_count: 1
  slug: blockdaemon-api-key-list-response
- name: ApiTxCompileRequest
  property_count: 0
  slug: blockdaemon-api-tx-compile-request
- name: ApiTxCreateRequest
  property_count: 0
  slug: blockdaemon-api-tx-create-request
- name: ApiTxCreateResponse
  property_count: 0
  slug: blockdaemon-api-tx-create-response
- name: ApiTxDecodeRequest
  property_count: 1
  slug: blockdaemon-api-tx-decode-request
- name: ApiTxDecodeResponse
  property_count: 0
  slug: blockdaemon-api-tx-decode-response
- name: ApiTxSigned
  property_count: 1
  slug: blockdaemon-api-tx-signed
- name: AuthenticatorInfo
  property_count: 0
  slug: blockdaemon-authenticator-info
- name: Blockdaemon Account Balance
  property_count: 5
  slug: blockdaemon-balance
- name: block_identifier
  property_count: 5
  slug: blockdaemon-block-identifier
- name: block
  property_count: 6
  slug: blockdaemon-block
- name: _bridge_swap_Request
  property_count: 20
  slug: blockdaemon-bridge-swap-request
- name: Chains
  property_count: 1
  slug: blockdaemon-chains
- name: DeactivationIntents
  property_count: 9
  slug: blockdaemon-deactivation-intents
- name: _dex_addliquidity_Request
  property_count: 24
  slug: blockdaemon-dex-addliquidity-request
- name: _dex_removeliquidity_Request
  property_count: 30
  slug: blockdaemon-dex-removeliquidity-request
- name: _dex_swap_Request
  property_count: 15
  slug: blockdaemon-dex-swap-request
- name: _dex_swapaggregator_Request
  property_count: 19
  slug: blockdaemon-dex-swapaggregator-request
- name: _dex_swapwithapproval_Request
  property_count: 15
  slug: blockdaemon-dex-swapwithapproval-request
- name: EthereumTopUpIntent
  property_count: 7
  slug: blockdaemon-ethereum-top-up-intent
- name: Blockdaemon Chain Watch Unified Event
  property_count: 12
  slug: blockdaemon-event
- name: HealthInformation
  property_count: 1
  slug: blockdaemon-health-information
- name: NewRule
  property_count: 12
  slug: blockdaemon-new-rule
- name: NewStakeIntentAvalanche
  property_count: 6
  slug: blockdaemon-new-stake-intent-avalanche
- name: NewStakeIntentNear
  property_count: 5
  slug: blockdaemon-new-stake-intent-near
- name: NewStakeIntentSolana
  property_count: 6
  slug: blockdaemon-new-stake-intent-solana
- name: NewTarget
  property_count: 6
  slug: blockdaemon-new-target
- name: PatchTarget
  property_count: 6
  slug: blockdaemon-patch-target
- name: QuotesRequestBody
  property_count: 2
  slug: blockdaemon-quotes-request-body
- name: Quotes
  property_count: 1
  slug: blockdaemon-quotes
- name: report
  property_count: 5
  slug: blockdaemon-report
- name: Reward
  property_count: 8
  slug: blockdaemon-reward
- name: RewardsFormat1
  property_count: 8
  slug: blockdaemon-rewards-format1
- name: Rule
  property_count: 15
  slug: blockdaemon-rule
- name: solanaDeactivateTransactionResponse
  property_count: 7
  slug: blockdaemon-solana-deactivate-transaction-response
- name: solanaSplitTransactionResponse
  property_count: 8
  slug: blockdaemon-solana-split-transaction-response
- name: solanaStakeTransactionRequest
  property_count: 4
  slug: blockdaemon-solana-stake-transaction-request
- name: solanaStakeTransactionResponse
  property_count: 7
  slug: blockdaemon-solana-stake-transaction-response
- name: solanaWithdrawTransactionRequest
  property_count: 4
  slug: blockdaemon-solana-withdraw-transaction-request
- name: solanaWithdrawTransactionResponse
  property_count: 7
  slug: blockdaemon-solana-withdraw-transaction-response
- name: Target
  property_count: 10
  slug: blockdaemon-target
- name: Tokens
  property_count: 1
  slug: blockdaemon-tokens
- name: tx_output
  property_count: 5
  slug: blockdaemon-tx-output
- name: tx_outputs
  property_count: 3
  slug: blockdaemon-tx-outputs
- name: tx
  property_count: 11
  slug: blockdaemon-tx
- name: ValidatorRewardsFormat1
  property_count: 8
  slug: blockdaemon-validator-rewards-format1
- name: Blockdaemon Validator
  property_count: 13
  slug: blockdaemon-validator
- name: Variable
  property_count: 6
  slug: blockdaemon-variable
- name: WebhookSendRequest
  property_count: 0
  slug: blockdaemon-webhook-send-request
- name: WebhookVerificationResponse
  property_count: 1
  slug: blockdaemon-webhook-verification-response
- name: WithdrawalIntentNear
  property_count: 8
  slug: blockdaemon-withdrawal-intent-near
- name: YieldResponseCosmos
  property_count: 10
  slug: blockdaemon-yield-response-cosmos
- name: YieldResponse
  property_count: 10
  slug: blockdaemon-yield-response
- name: YieldResponseSolana
  property_count: 10
  slug: blockdaemon-yield-response-solana
jsonld:
- class_count: 54
  name: Blockdaemon Context
  property_count: 0
  slug: blockdaemon-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.blockdaemon.com.
  name: Blockdaemon MCP Server
  slug: blockdaemon-mcp-yml
modified: '2026-05-25'
name: Blockdaemon
nav: Providers
network: true
overview: 'Blockdaemon publishes 15 API contracts, indexed on the [APIs.io](https://apis.io/) network as 71 APIs, including Management API, Pricing API, Aa API, and 68 more. Tagged areas include Blockchain, Web3, Staking, Validator, and Custody.


  The Blockdaemon catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Blockdaemon''s developer surface includes changelog, API reference, authentication, developer portal, documentation, getting-started guide, support, and 82 more developer resources.'
plans:
- name: Blockdaemon Plans Pricing
  plan_count: 4
  slug: blockdaemon-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 6
  name: Blockdaemon Rate Limits
  slug: blockdaemon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Blockdaemon — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: blockdaemon-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Blockdaemon API Rules
  rule_count: 63
  severity_counts:
    error: 32
    hint: 0
    info: 2
    warn: 29
  slug: blockdaemon-rules
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 19.5
      score: 28.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.69
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.0
    catalog_earned_first_party: 0.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 83.2
    developer_ergonomics: 69.1
    discoverability: 66.7
    operational_transparency: 57.1
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 61
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/blockdaemon/blockdaemon-2026-06-20T173357.png
security:
- kind: authentication
  name: Blockdaemon Authentication
  slug: blockdaemon-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Blockdaemon Domain Security
  slug: blockdaemon-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Blockdaemon Trust Center
  slug: blockdaemon-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: blockdaemon-bridge-swap
  slug: blockdaemon-bridge-swap
  url: https://artifacts.apis.io/blockdaemon/skills/blockdaemon-bridge-swap.md
- name: blockdaemon-create-and-list-api-keys
  slug: blockdaemon-create-and-list-api-keys
  url: https://artifacts.apis.io/blockdaemon/skills/blockdaemon-create-and-list-api-keys.md
- name: blockdaemon-create-transaction
  slug: blockdaemon-create-transaction
  url: https://artifacts.apis.io/blockdaemon/skills/blockdaemon-create-transaction.md
- name: blockdaemon-get-balances-and-utxo
  slug: blockdaemon-get-balances-and-utxo
  url: https://artifacts.apis.io/blockdaemon/skills/blockdaemon-get-balances-and-utxo.md
slug: blockdaemon
tags:
- Blockchain
- Web3
- Staking
- Validator
- Custody
- MPC
- Wallets
- Node
- RPC
- DeFi
- Indexer
- Tokenization
- Institutional
- Cryptocurrency
- Ethereum
website: https://www.blockdaemon.com/
---
