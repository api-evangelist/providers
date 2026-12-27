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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: true
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 72
  human_in_the_loop: 0
  name: Akash Network Agentic Access
  operation_count: 282
  slug: akash-agentic-access
  summary_line: 282 operations · 72 acting
api_count: 5
apis:
- description: REST API for programmatic deployment management on Akash Network with managed wallets and credit-card billing. Supports creating, listing, updating, and closing deployments via SDL manifests. Includes
  name: Akash Console Deployment API
  slug: akash-console-deployment-api
- description: Publicly accessible indexed API for querying provider information, GPU availability, resource statistics, and network-wide metrics. No authentication required. Returns real-time provider resource avai
  name: Akash Console Network Data API
  slug: akash-console-network-data-api
- description: Direct REST access to Akash blockchain state via gRPC-Gateway on port 1317. Exposes Cosmos SDK modules (auth, bank, staking, governance) and Akash-specific modules (deployment, market, provider, audit
  name: Akash Blockchain REST API
  slug: akash-blockchain-rest-api
- description: OpenAI-compatible AI inference API providing access to open-source LLMs hosted on decentralized compute across 80+ global datacenters. Supports chat completions with models including Llama 3.3-70B, De
  name: AkashML Inference API
  slug: akashml-inference-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Addresses API from Akash Network — 3 operation(s) for addresses.
  name: Akash Network Addresses API
  phrasing_intents:
  - id: getV1AddressesByAddressDeploymentsBySkipByLimit
    intent: List deployments owned by an address
    question: Which Akash deployments does a given address own?
  - id: getV1AddressesByAddress
    intent: Get an address's details
    question: What details are stored for an Akash address?
  - id: getV1AddressesByAddressTransactionsBySkipByLimit
    intent: List transactions for an address
    question: What transactions has an address made?
  phrasing_ops: 3
  slug: akash-addresses-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Alert API from Akash Network — 2 operation(s) for alert.
  name: Akash Network Alert API
  phrasing_intents:
  - id: createAlert
    intent: Create a console alert
    question: How do I send a new alert to the Akash console?
  - id: listAlerts
    intent: List console alerts
    question: What alerts are showing up in the Akash console?
  - id: getAlert
    intent: Get a console alert
    question: What does a specific console alert say?
  - id: updateAlert
    intent: Update a console alert
    question: Can I edit an existing console alert?
  - id: deleteAlert
    intent: Delete a console alert
    question: How do I remove an alert from the console?
  phrasing_ops: 5
  slug: akash-alert-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Analytics API from Akash Network — 9 operation(s) for analytics.
  name: Akash Network Analytics API
  phrasing_intents:
  - id: getV1ProvidersByProviderAddressActiveLeasesGraphData
    intent: Get active leases graph data for a provider
    question: How has a provider's active leasing changed over time?
  - id: getV1ProviderGraphDataByDataName
    intent: Get a provider's graph data by name
    question: Can I fetch a specific graph data series for a provider?
  - id: getV1GraphDataByDataName
    intent: Get network graph data by name
    question: Can I pull a named graph series for the whole Akash network?
  - id: getV1BmeDashboardData
    intent: Get BME dashboard data
    question: What does the BME dashboard show?
  - id: getV1BmeStatusHistory
    intent: Get BME status history
    question: Has the BME status changed over time?
  - id: getV1DashboardData
    intent: Get Akash network dashboard data
    question: What does the Akash network dashboard show?
  - id: getV1NetworkCapacity
    intent: Get Akash network capacity
    question: How much capacity does the Akash network have?
  - id: getV1MarketDataByCoin?
    intent: Get market data for a coin
    question: What are the market prices for a specific coin?
  phrasing_ops: 9
  slug: akash-analytics-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The API Keys API from Akash Network — 2 operation(s) for api keys.
  name: Akash Network API Keys API
  phrasing_intents:
  - id: listApiKeys
    intent: List my API keys
    question: Which API keys have I created?
  - id: postV1ApiKeys
    intent: Create an API key
    question: How do I generate a new API key for Akash?
  - id: getV1ApiKeysById
    intent: Get an API key
    question: What are the details of one API key?
  - id: patchV1ApiKeysById
    intent: Update an API key
    question: Can I rename or rotate an existing API key?
  - id: deleteV1ApiKeysById
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 5
  slug: akash-api-keys-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Bank API from Akash Network — 4 operation(s) for bank.
  name: Akash Network Bank API
  phrasing_intents:
  - id: getBankBalancesByAddress
    intent: Get an account's balances
    question: How much money does a given account have?
  - id: postBankAccountsByAddressTransfers
    intent: Send coins from an account
    question: How do I send coins from my account to another address?
  - id: getBankTotal
    intent: Get the total coin supply
    question: What is the total number of coins in circulation?
  - id: getBankTotalByDenomination
    intent: Get total supply of one coin type
    question: How many coins of a specific denomination are in existence?
  phrasing_ops: 4
  slug: akash-bank-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Bid Screening API from Akash Network — 1 operation(s) for bid screening.
  name: Akash Network Bid Screening API
  phrasing_intents:
  - id: postV1BidScreening
    intent: Screen providers by deployment requirements
    question: Which Akash providers can meet my deployment's CPU, memory and replica requirements?
  phrasing_ops: 1
  slug: akash-bid-screening-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Bids API from Akash Network — 2 operation(s) for bids.
  name: Akash Network Bids API
  phrasing_intents:
  - id: listBids
    intent: List bids for a deployment
    question: Which bids are on a deployment?
  - id: getV1BidsByDseq
    intent: Get bids for a deployment
    question: What bids are on a deployment?
  phrasing_ops: 2
  slug: akash-bids-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Billing API from Akash Network — 2 operation(s) for billing.
  name: Akash Network Billing API
  phrasing_intents:
  - id: getV1UsageHistory
    intent: Get a wallet's historical usage and billing
    question: How much did a wallet spend on Akash over a date range?
  - id: getV1UsageHistoryStats
    intent: Get a wallet's usage stats
    question: What are the usage statistics for a wallet over time?
  phrasing_ops: 2
  slug: akash-billing-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Blocks API from Akash Network — 4 operation(s) for blocks.
  name: Akash Network Blocks API
  phrasing_intents:
  - id: getV1Blocks
    intent: List recent blocks
    question: What are the most recent blocks on Akash?
  - id: getV1BlocksByHeight
    intent: Get a block by height
    question: How do I look up a block by its height?
  - id: getV1PredictedBlockDateByHeight
    intent: Estimate when a future block will be mined
    question: When is a block at a given height likely to be mined?
  - id: getV1PredictedDateHeightByTimestamp
    intent: Estimate block height for a future date
    question: What block height will the network reach by a certain date?
  phrasing_ops: 4
  slug: akash-blocks-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Certificate API from Akash Network — 1 operation(s) for certificate.
  name: Akash Network Certificate API
  phrasing_intents:
  - id: postV1Certificates
    intent: Create a certificate
    question: How do I create a certificate for my Akash deployment?
  phrasing_ops: 1
  slug: akash-certificate-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Chain API from Akash Network — 1 operation(s) for chain.
  name: Akash Network Chain API
  phrasing_intents:
  - id: getV1BlockchainStatus
    intent: Check whether the blockchain is reachable
    question: Is the Akash blockchain reachable right now?
  phrasing_ops: 1
  slug: akash-chain-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Deployment Settings API from Akash Network — 4 operation(s) for deployment settings.
  name: Akash Network Deployment Settings API
  phrasing_intents:
  - id: getV1DeploymentSettingsByUserIdByDseq
    intent: Get v1 deployment settings by user and dseq
    question: How do I read the v1 deployment settings for a user's dseq?
  - id: patchV1DeploymentSettingsByUserIdByDseq
    intent: Update a user's deployment settings
    question: How do I change the settings of a deployment a user owns?
  - id: postV1DeploymentSettings
    intent: Create v1 deployment settings
    question: How do I create v1 deployment settings for a user?
  - id: getV2DeploymentSettingsByDseq
    intent: Get v2 deployment settings by dseq
    question: How do I read v2 deployment settings for a deployment sequence number?
  - id: patchV2DeploymentSettingsByDseq
    intent: Update v2 deployment settings by dseq
    question: How do I change v2 deployment settings for a deployment sequence number?
  - id: postV2DeploymentSettings
    intent: Create v2 deployment settings
    question: How do I create v2 deployment settings for a user?
  phrasing_ops: 6
  slug: akash-deployment-settings-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The DeploymentAlert API from Akash Network — 1 operation(s) for deploymentalert.
  name: Akash Network DeploymentAlert API
  phrasing_intents:
  - id: upsertDeploymentAlert
    intent: Set or update a deployment alert
    question: How do I set an alert on a deployment?
  - id: listDeploymentAlerts
    intent: List alerts for a deployment
    question: What alerts have been raised for my deployment?
  phrasing_ops: 2
  slug: akash-deploymentalert-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Deployments API from Akash Network — 9 operation(s) for deployments.
  name: Akash Network Deployments API
  phrasing_intents:
  - id: getDeployment
    intent: Get a deployment by sequence number
    question: How do I look up a deployment's details from its sequence number?
  - id: closeDeployment
    intent: Close a deployment
    question: How do I close a deployment I no longer need?
  - id: updateDeployment
    intent: Update a deployment
    question: How do I change the settings of an existing deployment?
  - id: createDeployment
    intent: Create a new deployment
    question: How do I deploy a service on Akash?
  - id: listDeployments
    intent: List my deployments
    question: Which deployments have I created on Akash?
  - id: depositDeployment
    intent: Deposit funds into a deployment
    question: How do I add funds to an existing deployment?
  - id: getV1AddressesByAddressDeploymentsBySkipByLimit
    intent: List deployments by owner address
    question: Which deployments belong to a particular owner address?
  - id: getV1DeploymentByOwnerByDseq
    intent: Get a deployment by owner and sequence number
    question: How do I look up a deployment by its owner and sequence number?
  phrasing_ops: 12
  slug: akash-deployments-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Distribution API from Akash Network — 8 operation(s) for distribution.
  name: Akash Network Distribution API
  phrasing_intents:
  - id: getDistributionDelegatorsByDelegatorAddrRewards
    intent: Get a delegator's total rewards balance
    question: How much total reward has a delegator earned across all validators?
  - id: postDistributionDelegatorsByDelegatorAddrRewards
    intent: Withdraw a delegator's rewards
    question: How do I withdraw all rewards a delegator has earned?
  - id: getDistributionDelegatorsByDelegatorAddrRewardsByValidatorAddr
    intent: Get one delegation reward
    question: How much reward has a delegator earned from one validator?
  - id: postDistributionDelegatorsByDelegatorAddrRewardsByValidatorAddr
    intent: Withdraw one delegation reward
    question: How do I withdraw a delegator's reward from a single validator?
  - id: getDistributionDelegatorsByDelegatorAddrWithdrawAddress
    intent: Get a delegator's rewards withdrawal address
    question: Where are a delegator's rewards paid out to?
  - id: postDistributionDelegatorsByDelegatorAddrWithdrawAddress
    intent: Change a delegator's rewards withdrawal address
    question: How do I change where a delegator's rewards are paid out?
  - id: getDistributionValidatorsByValidatorAddr
    intent: Get a validator's distribution info
    question: What distribution information does a validator have?
  - id: getDistributionValidatorsByValidatorAddrOutstandingRewards
    intent: Get a validator's outstanding rewards
    question: What rewards are still owed to a validator?
  phrasing_ops: 12
  slug: akash-distribution-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Gaia REST API from Akash Network — 1 operation(s) for gaia rest.
  name: Akash Network Gaia REST API
  phrasing_intents:
  - id: getNodeInfo
    intent: Get information about the connected node
    question: What version and chain ID is the node I'm connected to running?
  phrasing_ops: 1
  slug: akash-gaia-rest-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Governance API from Akash Network — 12 operation(s) for governance.
  name: Akash Network Governance API
  phrasing_intents:
  - id: postGovProposals
    intent: Submit a governance proposal
    question: How do I submit a new governance proposal?
  - id: getGovProposals
    intent: List governance proposals
    question: Which governance proposals are currently in voting?
  - id: postGovProposalsParamChange
    intent: Create a parameter change proposal
    question: How do I propose a change to a network parameter?
  - id: getGovProposalsByProposalId
    intent: Get a governance proposal
    question: What are the details of a specific governance proposal?
  - id: getGovProposalsByProposalIdProposer
    intent: Get the proposer of a proposal
    question: Who submitted a particular governance proposal?
  - id: getGovProposalsByProposalIdDeposits
    intent: List deposits on a proposal
    question: Which deposits have been made on a governance proposal?
  - id: postGovProposalsByProposalIdDeposits
    intent: Deposit tokens into a proposal
    question: How do I deposit tokens to support a governance proposal?
  - id: getGovProposalsByProposalIdDepositsByDepositor
    intent: Get a depositor's deposit on a proposal
    question: Did a specific address deposit on a proposal?
  phrasing_ops: 15
  slug: akash-governance-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Gpu API from Akash Network — 4 operation(s) for gpu.
  name: Akash Network Gpu API
  phrasing_intents:
  - id: getV1Gpu
    intent: List GPU models and availability
    question: Which GPU models are available on Akash and how much memory do they have?
  - id: getV1GpuModels
    intent: List GPU models available to rent
    question: Which GPU models can I rent on Akash?
  - id: getV1GpuBreakdown
    intent: Break down GPU availability by vendor and model
    question: How is GPU availability distributed across vendors and models?
  - id: listGpuPrices
    intent: List GPU models with pricing and availability
    question: What is the price of each GPU model on Akash?
  phrasing_ops: 4
  slug: akash-gpu-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The JWT Token API from Akash Network — 1 operation(s) for jwt token.
  name: Akash Network JWT Token API
  phrasing_intents:
  - id: postV1CreateJwtToken
    intent: Create a JWT token for a managed wallet
    question: How do I get a JWT token for my Akash managed wallet?
  phrasing_ops: 1
  slug: akash-jwt-token-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Leases API from Akash Network — 2 operation(s) for leases.
  name: Akash Network Leases API
  phrasing_intents:
  - id: createLease
    intent: Create leases from a manifest
    question: How do I deploy a manifest as leases on Akash?
  - id: getAkashMarketByVersionLeasesList
    intent: List leases from the Akash market
    question: Which leases are running on the Akash market?
  phrasing_ops: 2
  slug: akash-leases-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Mint API from Akash Network — 3 operation(s) for mint.
  name: Akash Network Mint API
  phrasing_intents:
  - id: getMintingParameters
    intent: Get the minting parameters
    question: What are the current minting parameters for the AKT token?
  - id: getMintingInflation
    intent: Get the current minting inflation
    question: What is the inflation rate for new AKT tokens?
  - id: getMintingAnnualProvisions
    intent: Get the current minting annual provisions
    question: How much AKT is minted each year in total?
  phrasing_ops: 3
  slug: akash-mint-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The NotificationChannel API from Akash Network — 3 operation(s) for notificationchannel.
  name: Akash Network NotificationChannel API
  phrasing_intents:
  - id: createNotificationChannel
    intent: Create a notification channel
    question: How do I add a new notification channel for my Akash account?
  - id: listNotificationChannels
    intent: List notification channels
    question: Which notification channels are set up for my Akash account?
  - id: createDefaultNotificationChannel
    intent: Create the default notification channel
    question: How do I set the default notification channel for my Akash account?
  - id: getNotificationChannel
    intent: Get a notification channel
    question: What type and name does a specific notification channel have?
  - id: updateNotificationChannel
    intent: Update a notification channel
    question: How do I change the settings of an existing notification channel?
  - id: deleteNotificationChannel
    intent: Delete a notification channel
    question: How do I remove a notification channel I no longer use?
  phrasing_ops: 6
  slug: akash-notificationchannel-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Other API from Akash Network — 3 operation(s) for other.
  name: Akash Network Other API
  phrasing_intents:
  - id: postV1Pricing
    intent: Estimate deployment cost across cloud providers
    question: How much would a deployment with a given CPU, memory and storage cost on Akash versus other clouds?
  - id: getV1TemplatesList
    intent: List deployment templates
    question: Which deployment templates are available to me?
  - id: getV1TemplatesById
    intent: Get a deployment template
    question: What CPU, memory and storage does a specific template require?
  phrasing_ops: 3
  slug: akash-other-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Payment API from Akash Network — 11 operation(s) for payment.
  name: Akash Network Payment API
  phrasing_intents:
  - id: getV1StripePrices
    intent: List wallet top-up pricing options
    question: What top-up amounts and pricing tiers are available for my Akash wallet?
  - id: postV1StripeCouponsApply
    intent: Apply a coupon to my wallet
    question: How do I use a coupon code to lower my wallet top-up?
  - id: putV1StripeCustomersOrganization
    intent: Update my organization name
    question: How do I change the business name on my Stripe customer account?
  - id: postV1StripePaymentMethodsSetup
    intent: Start adding a payment method
    question: How do I add a new card to my wallet?
  - id: postV1StripePaymentMethodsDefault
    intent: Make a saved card my default
    question: How do I make a saved card my default payment method?
  - id: getV1StripePaymentMethodsDefault
    intent: Get my default payment method
    question: Which card is my wallet's default payment method?
  - id: getV1StripePaymentMethods
    intent: List all saved payment methods
    question: Which cards have I saved for my wallet?
  - id: deleteV1StripePaymentMethodsByPaymentMethodId
    intent: Remove a saved card
    question: How do I remove a card I no longer use from my wallet?
  phrasing_ops: 12
  slug: akash-payment-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Proposals API from Akash Network — 2 operation(s) for proposals.
  name: Akash Network Proposals API
  phrasing_intents:
  - id: getV1Proposals
    intent: List all proposals
    question: What proposals are currently open on Akash?
  - id: getV1ProposalsById
    intent: Get a proposal by id
    question: How do I look up one proposal by its id?
  phrasing_ops: 2
  slug: akash-proposals-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Providers API from Akash Network — 10 operation(s) for providers.
  name: Akash Network Providers API
  phrasing_intents:
  - id: getV1Providers
    intent: List compute providers
    question: Which compute providers are available on Akash?
  - id: getV1ProvidersByAddress
    intent: Get a provider's details
    question: What details are available for a specific provider address?
  - id: getV1ProvidersByProviderAddressActiveLeasesGraphData
    intent: Get a provider's active leases graph data
    question: Can I see the active leases graph for a provider?
  - id: getV1Auditors
    intent: List auditors
    question: Who are the auditors on Akash?
  - id: getV1ProviderAttributesSchema
    intent: Get the provider attributes schema
    question: What attributes can a provider advertise?
  - id: getV1ProviderRegions
    intent: List provider regions
    question: Which regions can providers operate in?
  - id: getV1ProviderDashboardByOwner
    intent: Get a provider's dashboard data
    question: How do I get dashboard data for my provider account?
  - id: getV1ProviderEarningsByOwner
    intent: Get a provider's earnings
    question: How much has my provider account earned?
  phrasing_ops: 10
  slug: akash-providers-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Query API from Akash Network — 74 operation(s) for query.
  name: Akash Network Query API
  phrasing_intents:
  - id: AllProvidersAttributes
    intent: List signed provider audit attributes
    question: Which providers have signed audit attributes across the network?
  - id: ProviderAuditorAttributes
    intent: List a provider's audit attributes by auditor
    question: What audit attributes has a specific auditor signed for a provider?
  - id: ProviderAttributes
    intent: List a provider's signed audit attributes
    question: Which audit attributes has a provider signed for itself?
  - id: AuditorAttributes
    intent: List providers audited by an auditor
    question: Which providers has a given auditor signed?
  - id: Certificates
    intent: List certificates
    question: What certificates are issued on the AKASH network?
  - id: Deployment
    intent: Get a deployment's details
    question: What are the details of a specific deployment?
  - id: Deployments
    intent: List deployments
    question: Which deployments exist on the network?
  - id: Group
    intent: Get a group's details
    question: What are the details of a specific group in a deployment?
  phrasing_ops: 74
  slug: akash-query-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Service API from Akash Network — 9 operation(s) for service.
  name: Akash Network Service API
  phrasing_intents:
  - id: GetLatestBlock
    intent: Get the latest block height
    question: What is the height of the most recently committed block?
  - id: GetBlockByHeight
    intent: Get a block by height
    question: How do I fetch the block header for a specific block height?
  - id: GetNodeInfo
    intent: Get node information
    question: What information does the node report about itself?
  - id: GetSyncing
    intent: Check whether the node is syncing
    question: Is the node still catching up to the latest block?
  - id: GetLatestValidatorSet
    intent: Get the latest validator set
    question: Who are the validators on the network right now?
  - id: GetValidatorSetByHeight
    intent: Get the validator set at a height
    question: Which validators were active at a particular block height?
  - id: Simulate
    intent: Estimate gas for a transaction
    question: How much gas will a transaction cost before I broadcast it?
  - id: GetTxsEvent
    intent: Find transactions by event
    question: Which transactions fired a particular event?
  phrasing_ops: 10
  slug: akash-service-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Slashing API from Akash Network — 3 operation(s) for slashing.
  name: Akash Network Slashing API
  phrasing_intents:
  - id: getSlashingSigningInfos
    intent: List signing info for all validators
    question: How do I see the signing info of every validator?
  - id: postSlashingValidatorsByValidatorAddrUnjail
    intent: Unjail a jailed validator
    question: How do I unjail a validator that was jailed for downtime?
  - id: getSlashingParameters
    intent: Get the current slashing parameters
    question: What slashing parameters are in effect right now?
  phrasing_ops: 3
  slug: akash-slashing-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Staking API from Akash Network — 14 operation(s) for staking.
  name: Akash Network Staking API
  phrasing_intents:
  - id: getStakingDelegatorsByDelegatorAddrDelegations
    intent: List a delegator's delegations
    question: Which validator addresses has a delegator delegated to?
  - id: postStakingDelegatorsByDelegatorAddrDelegations
    intent: Delegate tokens to a validator
    question: How do I stake my tokens with a validator?
  - id: getStakingDelegatorsByDelegatorAddrDelegationsByValidatorAddr
    intent: Check a delegator's delegation to one validator
    question: How much has a delegator delegated to a specific validator?
  - id: getStakingDelegatorsByDelegatorAddrUnbondingDelegations
    intent: List a delegator's unbonding delegations
    question: Which delegations is a delegator currently unbonding?
  - id: postStakingDelegatorsByDelegatorAddrUnbondingDelegations
    intent: Start unbonding delegations
    question: How do I withdraw staked tokens from a validator?
  - id: getStakingDelegatorsByDelegatorAddrUnbondingDelegationsByValidatorAddr
    intent: Check a delegator's unbonding to one validator
    question: How much is a delegator unbonding from a specific validator?
  - id: getStakingRedelegations
    intent: List redelegations
    question: Which redelegations have been submitted?
  - id: postStakingDelegatorsByDelegatorAddrRedelegations
    intent: Redelegate tokens
    question: How do I move staked tokens from one validator to another?
  phrasing_ops: 16
  slug: akash-staking-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Tendermint RPC API from Akash Network — 5 operation(s) for tendermint rpc.
  name: Akash Network Tendermint RPC API
  phrasing_intents:
  - id: getSyncing
    intent: Check if the node is syncing
    question: Is my node still syncing with the network?
  - id: getBlocksLatest
    intent: Get the latest block
    question: What is the most recent block height on the network?
  - id: getBlocksByHeight
    intent: Get a block at a given height
    question: How do I fetch a block by its height?
  - id: getValidatorsetsLatest
    intent: Get the latest validator set
    question: Who are the current validators on the network?
  - id: getValidatorsetsByHeight
    intent: Get the validator set at a height
    question: How do I see which validators existed at a past block height?
  phrasing_ops: 5
  slug: akash-tendermint-rpc-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Users API from Akash Network — 18 operation(s) for users.
  name: Akash Network Users API
  phrasing_intents:
  - id: postV1RegisterUser
    intent: Register a new user
    question: How do I sign up for Akash with a username and email?
  - id: getV1UserMe
    intent: Get my own user profile
    question: What profile details are stored for the user I'm logged in as?
  - id: getV1UserByUsernameByUsername
    intent: Look up a user by username
    question: Can I look up another user's profile by their username?
  - id: putV1UserUpdateSettings
    intent: Update my user settings
    question: How do I change my Akash profile bio or social links?
  - id: getV1UserCheckUsernameAvailabilityByUsername
    intent: Check if a username is available
    question: Is a particular username still free to claim?
  - id: postV1UserSubscribeToNewsletter
    intent: Subscribe to the Akash newsletter
    question: How do I sign up for the Akash newsletter?
  - id: getV1UserTemplateById
    intent: Get one of my saved templates
    question: Can I fetch a single saved template by its ID?
  - id: postV1UserSaveTemplate
    intent: Save a new template
    question: How do I save a new template with an SDL, CPU, RAM and storage?
  phrasing_ops: 18
  slug: akash-users-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Validators API from Akash Network — 2 operation(s) for validators.
  name: Akash Network Validators API
  phrasing_intents:
  - id: getV1Validators
    intent: List validators
    question: Which validators are currently active on Akash?
  - id: getV1ValidatorsByAddress
    intent: Get a validator by address
    question: How do I look up a validator's details from its address?
  phrasing_ops: 2
  slug: akash-validators-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Wallet API from Akash Network — 4 operation(s) for wallet.
  name: Akash Network Wallet API
  phrasing_intents:
  - id: postV1StartTrial
    intent: Start a new trial wallet
    question: How do I start a wallet trial with a payment method?
  - id: getV1Wallets
    intent: List a user's wallets
    question: Which wallets does a user have?
  - id: postV1Tx
    intent: Sign a transaction with a managed wallet
    question: How do I sign a transaction through a managed wallet?
  - id: getV1Balances
    intent: Get Akash wallet balances
    question: What is my current Akash wallet balance?
  phrasing_ops: 4
  slug: akash-wallet-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The WalletSetting API from Akash Network — 1 operation(s) for walletsetting.
  name: Akash Network WalletSetting API
  phrasing_intents:
  - id: getV1WalletSettings
    intent: Get my wallet settings
    question: What wallet settings are configured for my Akash wallet?
  - id: postV1WalletSettings
    intent: Create wallet settings
    question: How do I set up wallet settings for the first time?
  - id: putV1WalletSettings
    intent: Update my wallet settings
    question: How do I change the gas price my wallet uses?
  - id: deleteV1WalletSettings
    intent: Delete my wallet settings
    question: How do I reset my wallet settings to defaults?
  phrasing_ops: 4
  slug: akash-walletsetting-api
- description: REST API for the managed Akash Console - deploy workloads with a managed wallet and credit-card billing, list and manage deployments, leases, and providers without needing to run a node or hold AKT di
  name: Akash Console API
  slug: console-api
- description: Indexed network data over REST - blocks, transactions, deployments, leases, providers, GPU availability, and marketplace stats. Used for analytics, provider discovery, and dashboards (the API powering
  name: Akash Network Data API
  slug: network-data-api
- description: Direct access to the Akash Cosmos-SDK chain over gRPC, REST (LCD), and Tendermint RPC. Used to query state, broadcast transactions, and stream events from a self-run or hosted Akash node.
  name: Akash Chain Node (gRPC / REST / RPC)
  slug: chain-grpc-rest-rpc
- description: HTTP API exposed by each Akash provider for lease management, manifest submission, log and event streaming, shell access, and service status. Used by tenants and tooling once a lease is established.
  name: Akash Provider API
  slug: provider-api
- description: Official Go SDK for the Akash chain - typed message types, client helpers for deployments, leases, and providers, AuthZ and fee-grant support, and the building blocks behind the akash CLI.
  name: Akash Blockchain SDK (Go)
  slug: sdk-go
- description: Official JavaScript / TypeScript SDK for building Akash applications and tooling - SDL parsing, wallet signing, deployment lifecycle, and lease management.
  name: Akashjs - Akash SDK (JavaScript / TypeScript)
  slug: sdk-js
- description: Reference command-line tool for the Akash network - keys, accounts, deployments, bids, leases, manifest send, and provider queries. Built on the Go SDK.
  name: Akash CLI
  slug: cli
- description: Hosted web console for browsing the marketplace, deploying SDL manifests, and managing leases - with optional managed wallet and credit-card billing.
  name: Akash Console (Web)
  slug: console
- baseURL: https://api.akashml.com
  baseurl_source: declared
  conformant_ops: 2
  description: Anthropic-compatible inference endpoints
  name: Akash Network Anthropic API
  phrasing_intents:
  - id: getAnthropic
    intent: Probe the base Anthropic endpoint
    question: Is the base Anthropic endpoint up?
  - id: getAnthropicV1Models
    intent: List models in the Anthropic shape
    question: Which models are available in the Anthropic API shape?
  - id: postAnthropicV1Messages
    intent: Send a message to an Anthropic model
    question: How do I send a chat message to a Claude model through the Anthropic endpoint?
  phrasing_ops: 3
  slug: akash-anthropic-api
- baseURL: https://api.akashml.com
  baseurl_source: declared
  description: The Images API from Akash Network, for images.
  name: Akash Network Images API
  phrasing_intents:
  - id: postV1ImagesGenerations
    intent: Generate images from a text prompt
    question: How do I generate an image from a text prompt?
  - id: postV1ImagesEdits
    intent: Edit an existing image with a text prompt
    question: How do I edit an existing image using a text prompt?
  phrasing_ops: 2
  slug: akash-images-api
- baseURL: https://api.akashml.com
  baseurl_source: declared
  description: OpenAI-compatible chat and text completions
  name: Akash Network Inference API
  phrasing_intents:
  - id: postV1ChatCompletions
    intent: Generate a chat completion
    question: How do I get a model to reply to a conversation?
  - id: postV1Completions
    intent: Complete a text prompt
    question: How do I get a model to finish a piece of text I give it?
  phrasing_ops: 2
  slug: akash-inference-api
- baseURL: https://api.akashml.com
  baseurl_source: declared
  description: Model listing and metadata
  name: Akash Network Models API
  phrasing_intents:
  - id: getV1Models
    intent: List available models with pricing
    question: Which models are currently available on Akash with their pricing?
  phrasing_ops: 1
  slug: akash-models-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Auth API from Akash Network — 2 operation(s) for auth.
  name: Akash Network Auth API
  phrasing_intents:
  - id: getAuthAccountsByAddress
    intent: Get an account's blockchain information
    question: How do I look up an account's details on the blockchain?
  - id: postV1AuthSignup
    intent: Create a user account without email verification
    question: Can I sign up a new user without sending a verification email?
  phrasing_ops: 2
  slug: akash-auth-api
- baseURL: https://console-api.akash.network
  baseurl_source: declared
  description: The Transactions API from Akash Network — 7 operation(s) for transactions.
  name: Akash Network Transactions API
  phrasing_intents:
  - id: getTxsByHash
    intent: Look up a transaction by hash
    question: How do I check whether a transaction went through by its hash?
  - id: getTxs
    intent: Search transactions by event
    question: How do I find all transactions that sent funds?
  - id: postTxs
    intent: Broadcast a signed transaction
    question: How do I send a signed transaction to a full node?
  - id: postTxsEncode
    intent: Encode a transaction to Amino bytes
    question: How do I serialize a transaction into Amino wire format?
  - id: postTxsDecode
    intent: Decode Amino bytes into a transaction
    question: How do I deserialize Amino wire bytes back into a transaction?
  - id: getV1Transactions
    intent: List transactions
    question: What transactions have been recorded on the network?
  - id: getV1TransactionsByHash
    intent: Get a transaction by hash
    question: How do I fetch a transaction by its hash using the v1 API?
  - id: getV1AddressesByAddressTransactionsBySkipByLimit
    intent: List an address's transactions
    question: How do I see the transaction history of a wallet address?
  phrasing_ops: 8
  slug: akash-transactions-api
artifact_total: 119
collections:
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses API
  slug: open-akash-addresses-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Alert API
  slug: open-akash-alert-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Analytics API
  slug: open-akash-analytics-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses API Keys API
  slug: open-akash-api-keys-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Auth API
  slug: open-akash-auth-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Bank API
  slug: open-akash-bank-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Bid Screening API
  slug: open-akash-bid-screening-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Bids API
  slug: open-akash-bids-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Billing API
  slug: open-akash-billing-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Blocks API
  slug: open-akash-blocks-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Certificate API
  slug: open-akash-certificate-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Chain API
  slug: open-akash-chain-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Deployment Settings API
  slug: open-akash-deployment-settings-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses DeploymentAlert API
  slug: open-akash-deploymentalert-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Deployments API
  slug: open-akash-deployments-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Distribution API
  slug: open-akash-distribution-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Gaia REST API
  slug: open-akash-gaia-rest-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Governance API
  slug: open-akash-governance-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Gpu API
  slug: open-akash-gpu-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses JWT Token API
  slug: open-akash-jwt-token-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Leases API
  slug: open-akash-leases-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Mint API
  slug: open-akash-mint-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses NotificationChannel API
  slug: open-akash-notificationchannel-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Other API
  slug: open-akash-other-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Payment API
  slug: open-akash-payment-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Proposals API
  slug: open-akash-proposals-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Providers API
  slug: open-akash-providers-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Query API
  slug: open-akash-query-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Service API
  slug: open-akash-service-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Slashing API
  slug: open-akash-slashing-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Staking API
  slug: open-akash-staking-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Tendermint RPC API
  slug: open-akash-tendermint-rpc-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Transactions API
  slug: open-akash-transactions-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Users API
  slug: open-akash-users-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Validators API
  slug: open-akash-validators-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses Wallet API
  slug: open-akash-wallet-api
- collection_type: open
  name: AKASH - gRPC Gateway docs Addresses WalletSetting API
  slug: open-akash-walletsetting-api
common:
- group: commercial
  href: https://artifacts.apis.io/akash/plans/akash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akash-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/akash/rules/akash-rules.yml
  title: ''
  type: Spectral
  url: rules/akash-rules.yml
- group: design
  href: https://artifacts.apis.io/akash/json-ld/akash-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akash-context.jsonld
- group: design
  href: https://artifacts.apis.io/akash/vocabulary/akash-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/akash-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/akash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/akash/data-model/akash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akash-data-model.yml
- group: design
  href: https://artifacts.apis.io/akash/errors/akash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akash/conformance/akash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akash-conformance.yml
- group: other
  href: https://artifacts.apis.io/akash/overlays/akash-anthropic-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akash-anthropic-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/akash/llms/akash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akash-llms.txt
- group: auth
  href: https://artifacts.apis.io/akash/well-known/akash-console-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/akash-console-security.txt
- group: agent
  href: https://artifacts.apis.io/akash/well-known/akash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akash-well-known.yml
- group: other
  href: https://artifacts.apis.io/akash/hosts/akash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akash-hosts.yml
- group: build
  href: https://artifacts.apis.io/akash/integrations/akash-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/akash/vendors/akash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akash-vendors.yml
- group: build
  href: https://artifacts.apis.io/akash/packages/akash-packages.yml
  title: ''
  type: Packages
  url: packages/akash-packages.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://akash.network/roadmap/
- group: operate
  href: https://artifacts.apis.io/akash/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akash/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://akash.network/pricing/gpus/
- group: commercial
  href: https://artifacts.apis.io/akash/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: other
  href: https://artifacts.apis.io/akash/capabilities/akash-capability-edges.yml
  title: Akash Network Business Capability Map
  type: CapabilityMap
  url: capabilities/akash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/akash/agentic-access/akash-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akash-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akash/security/akash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akash-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/akash/authentication/akash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/akash-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://akash.network
- group: docs
  title: ''
  type: Documentation
  url: https://akash.network/docs
- group: docs
  title: ''
  type: APIDocumentation
  url: https://akash.network/docs/api-documentation/getting-started/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/akash-network
- group: company
  title: ''
  type: Blog
  url: https://akash.network/blog
- group: operate
  title: ''
  type: Community
  url: https://akash.network/community
- group: operate
  title: ''
  type: Discord
  url: https://discord.akash.network
- group: operate
  title: ''
  type: Status
  url: https://stats.akash.network
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://akash.network/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/akash-network/node/releases
- group: build
  title: ''
  type: SDKs
  url: https://github.com/akash-network/chain-sdk
- group: other
  href: https://artifacts.apis.io/akash/privacy/akash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akash-privacy-policy.yml
coverage:
  checked: '2026-12-06'
  detail: Provider documentation is HTML pages without machine‑readable OpenAPI/Swagger files.
  evidence:
  - status: 200
    url: https://akash.network/docs/api-documentation/rest-api/providers-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Akash Network is a decentralized cloud computing marketplace that connects users with underutilized compute capacity from data centers and bare-metal providers worldwide. It enables deploying containerized workloads at 60-85% lower cost than traditional cloud providers. The platform offers REST APIs for deployment management, provider discovery, GPU availability, AI inference, and direct blockchain interaction via Cosmos SDK modules.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: gpu hour
  service_category: ''
  slug: finops
  template: false
image: https://akash.network/favicon.ico
json_schemas:
- name: AlertCreateInput
  property_count: 1
  slug: akash-alert-create-input
- name: AlertListOutputResponse
  property_count: 2
  slug: akash-alert-list-output-response
- name: AlertOutputResponse
  property_count: 1
  slug: akash-alert-output-response
- name: AlertPatchInput
  property_count: 1
  slug: akash-alert-patch-input
- name: cosmos.tx.v1beta1.GetTxResponse
  property_count: 2
  slug: akash-cosmos-tx-v1beta1-get-tx-response
- name: cosmos.tx.v1beta1.GetTxsEventResponse
  property_count: 3
  slug: akash-cosmos-tx-v1beta1-get-txs-event-response
- name: cosmos.tx.v1beta1.SimulateRequest
  property_count: 2
  slug: akash-cosmos-tx-v1beta1-simulate-request
- name: DeploymentAlertCreateInput
  property_count: 1
  slug: akash-deployment-alert-create-input
- name: DeploymentAlertsResponse
  property_count: 1
  slug: akash-deployment-alerts-response
- name: NotificationChannelCreateDefaultInput
  property_count: 1
  slug: akash-notification-channel-create-default-input
- name: NotificationChannelCreateInput
  property_count: 1
  slug: akash-notification-channel-create-input
- name: NotificationChannelListOutput
  property_count: 2
  slug: akash-notification-channel-list-output
- name: NotificationChannelOutput
  property_count: 1
  slug: akash-notification-channel-output
- name: NotificationChannelPatchInput
  property_count: 1
  slug: akash-notification-channel-patch-input
- name: Redelegation
  property_count: 4
  slug: akash-redelegation
jsonld:
- class_count: 25
  name: Akash Context
  property_count: 26
  slug: akash-context
- class_count: 6
  name: Apis Context
  property_count: 2
  slug: apis
layout: provider
modified: '2026-06-13'
name: Akash Network
nav: Providers
network: true
overview: 'Akash Network publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 53 APIs, including Addresses API, Alert API, Analytics API, and 50 more. Tagged areas include Cloud Computing, Decentralized, Blockchain, Kubernetes, and GPU.


  The Akash Network catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Akash Network''s developer surface includes pricing, authentication, documentation, GitHub presence, engineering blog, status page, changelog, and 30 more developer resources.'
plans:
- name: Akash Network Plans Pricing
  plan_count: 28
  slug: akash-plans-pricing
- name: Plans
  plan_count: 27
  slug: plans
random_paper: 0
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Akash Network API Rules
  rule_count: 53
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 12
  slug: akash-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 15.1
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.22
  coverage:
    artifact_dirs: 38
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 66.7
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 70.7
      derived: 0
      marker_coverage: 9.8
      total: 41
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/akash/akash-2026-06-20T171446.png
security:
- kind: authentication
  name: Akash Network Authentication
  slug: akash-authentication
  summary_line: apiKey/http · 5 schemes
- kind: domain-security
  name: Akash Network Domain Security
  slug: akash-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 4
skills:
- name: akash-bank-transfer-and-balance
  slug: akash-bank-transfer-and-balance
  url: https://artifacts.apis.io/akash/skills/akash-bank-transfer-and-balance.md
- name: akash-payment-process
  slug: akash-payment-process
  url: https://artifacts.apis.io/akash/skills/akash-payment-process.md
- name: akash-register-and-verify-user
  slug: akash-register-and-verify-user
  url: https://artifacts.apis.io/akash/skills/akash-register-and-verify-user.md
- name: akash-start-trial-and-wallet-setup
  slug: akash-start-trial-and-wallet-setup
  url: https://artifacts.apis.io/akash/skills/akash-start-trial-and-wallet-setup.md
slug: akash
tags:
- Cloud Computing
- Decentralized
- Blockchain
- Kubernetes
- GPU
- Inference
- Cosmos
- Web3
website: https://akash.network
---
