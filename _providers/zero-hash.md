---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Authenticated WebSocket feed delivering a full account-balance snapshot on subscribe followed by incremental balance-updated events, plus RFQ liquidity bid/ask price levels per subscribed symbol. Ever
  name: zerohash Private WebSocket API
  slug: zerohash-private-websocket-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Create and Manage Accounts
  name: Zero Hash Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List all platform accounts and balances
    question: Which accounts exist on my platform and what are their balances?
  - id: getAccountsByAccountId
    intent: Get one account's details
    question: What are the details of a single account?
  - id: getAccountsByAccountIdMovements
    intent: List an account's movements
    question: What transactions make up the balance of one account?
  - id: getAccountsByAccountIdRunHistory
    intent: List an account's grouped settlement runs
    question: What settlement runs have been applied to an account?
  - id: getAccountsNetDeliveryObligations
    intent: List net delivery obligations across accounts
    question: What net delivery obligations (NDOs) exist across all accounts on my platform?
  phrasing_ops: 5
  slug: zero-hash-accounts-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: View available assets
  name: Zero Hash Assets API
  phrasing_intents:
  - id: getAssets
    intent: List supported assets
    question: Which assets can I deposit or stake?
  - id: getAssetsByAssetStakingInfo
    intent: Get staking parameters for an asset
    question: What APY and activation period does staking an asset offer?
  phrasing_ops: 2
  slug: zero-hash-assets-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Awards Distribution Service
  name: Zero Hash Awards API
  phrasing_intents:
  - id: postAwardsFund
    intent: Fund the awards account before distributing
    question: How do I fund my zerohash awards account before paying out rewards?
  - id: postAwardsDistribute
    intent: Distribute rewards to customers
    question: How do I send the funded crypto to my reward recipients?
  phrasing_ops: 2
  slug: zero-hash-awards-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Central Limit Order Book
  name: Zero Hash CLOB API
  phrasing_intents:
  - id: postClobAccounts
    intent: Create a CLOB trading account
    question: How do I open a new CLOB account for a participant?
  - id: getClobAccounts
    intent: List CLOB trading accounts
    question: Which CLOB trading accounts do I have?
  - id: patchClobAccounts
    intent: Update a CLOB account's prefunded or tier setting
    question: How do I change the prefunded setting on an existing CLOB account?
  - id: postOrdersV1GetAccountBalance
    intent: Get a CLOB account balance and buying power
    question: What is my current CLOB buying power?
  - id: postOrdersV1ListAccountBalances
    intent: List CLOB account balances
    question: Can I list balances and buying power for several CLOB accounts at once?
  - id: postOrdersV1GetOpenOrders
    intent: Get a CLOB account's open orders
    question: Which orders are still working on my CLOB account?
  - id: postOrdersV1SearchOrders
    intent: Search CLOB orders
    question: Can I find a CLOB order by client order ID?
  - id: postOrdersV1SearchExecutions
    intent: Search CLOB order executions
    question: Can I see every fill that happened on my CLOB orders?
  phrasing_ops: 14
  slug: zero-hash-clob-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Convert and Withdraw Services
  name: Zero Hash Convert and Withdraw API
  phrasing_intents:
  - id: getConvertWithdrawRfq
    intent: Get a convert-and-withdraw quote (GET)
    question: How much will it cost to convert and withdraw USDC to Bitcoin with zerohash?
  - id: postConvertWithdrawRfq
    intent: Get a convert-and-withdraw quote
    question: What network fees will I pay if an asset is withdrawn automatically right after I buy it?
  - id: postConvertWithdrawExecute
    intent: Convert and withdraw funds from a quote
    question: How do I turn a quote into a converted and withdrawn payment?
  phrasing_ops: 3
  slug: zero-hash-convert-and-withdraw-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Create and Manage Customer Accounts (MTA)
  name: Zero Hash Customer Accounts (MTA) API
  phrasing_intents:
  - id: postAccounts
    intent: Create a customer account
    question: How do I set up a new customer account for onboarding?
  - id: patchAccountsByZrn
    intent: Set prefunded and tier on an account
    question: How do I change the prefunded model and tier on an existing account?
  - id: getAccountsByZrnDetails
    intent: Get a customer account's details
    question: What are the details of a customer account?
  - id: postAccountsByZrnLock
    intent: Lock a customer account
    question: How do I lock a customer account?
  - id: postAccountsByZrnUnlock
    intent: Unlock a customer account
    question: How do I unlock a locked customer account?
  - id: postAccountsByZrnWithdrawLock
    intent: Lock withdrawals on an account
    question: How do I stop withdrawals from a customer account?
  - id: postAccountsByZrnWithdrawUnlock
    intent: Unlock withdrawals on an account
    question: How do I allow withdrawals again on an account?
  - id: postAccountsByZrnDivest
    intent: Divest a customer account
    question: How do I divest a customer account?
  phrasing_ops: 14
  slug: zero-hash-customer-accounts-mta-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Create deposit addressed and monitor deposits to accounts
  name: Zero Hash Deposits API
  phrasing_intents:
  - id: getDepositsCrypto
    intent: List crypto deposits
    question: Which crypto deposits have been made to my platform?
  - id: getDepositsCryptoByDepositId
    intent: Get a crypto deposit
    question: What is the status of a specific crypto deposit?
  - id: postDepositsDigitalAssetAddresses
    intent: Create a deposit address
    question: How do I get a new deposit address for an asset?
  - id: getDepositsDigitalAssetAddresses
    intent: List deposit addresses
    question: What deposit addresses does my platform hold?
  - id: patchDepositsDigitalAssetAddresses
    intent: Reassign a deposit address
    question: Can I transfer a deposit address to another participant?
  - id: postDepositsBolt11
    intent: Create a Lightning deposit invoice
    question: How do I receive a Lightning deposit into my participant account?
  - id: postDepositsBolt11TestPayment
    intent: Simulate a Lightning payment
    question: Can I simulate a payment to a BOLT11 invoice for testing?
  - id: postDepositsFund
    intent: Fund a fiat account (CERT)
    question: How do I fund a fiat account for testing?
  phrasing_ops: 13
  slug: zero-hash-deposits-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Create and Manage Entity Participants
  name: Zero Hash Entity Participants API
  phrasing_intents:
  - id: postParticipantsEntityNew
    intent: Create an entity customer
    question: How do I affiliate a new legal entity with my platform?
  - id: patchParticipantsEntityByParticipantCode
    intent: Update an entity customer
    question: How do I change an entity customer's address or website?
  - id: patchParticipantsEntityByParticipantCodeUsersByUserCode
    intent: Update a control person or beneficial owner
    question: How do I correct a beneficial owner's date of birth?
  - id: postParticipantsEntityDocuments
    intent: Submit documents for an entity
    question: What documents are required to onboard an entity?
  - id: getParticipantByParticipantCodeBasicInfoCpBo
    intent: Get basic info for a participant user
    question: What basic details are stored for a control person or beneficial owner?
  - id: getParticipantByParticipantCodeSanctionScreeningInfoCpBo
    intent: Get sanction screening for a participant user
    question: Has a participant user passed sanctions screening?
  - id: getParticipantByParticipantCodeFullInfoCpBo
    intent: Get full info for a participant user
    question: What full details are available for a participant user?
  phrasing_ops: 7
  slug: zero-hash-entity-participants-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Fund Services
  name: Zero Hash Fund API
  phrasing_intents:
  - id: postFundRfq
    intent: Get a quote for a fund event
    question: How much will a deposit be honored at for a given participant code and asset?
  - id: getFundTransactions
    intent: List fund deposit transactions
    question: Which fund deposits has a participant made?
  - id: postFundDeposit
    intent: Create a fiat deposit for instant buying power
    question: How do I create a fiat deposit that gives instant buying power?
  phrasing_ops: 3
  slug: zero-hash-fund-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Obtain the index price on an instrument
  name: Zero Hash Index API
  phrasing_intents:
  - id: getIndex
    intent: Get the zerohash index price
    question: What is the zerohash index value for BTC/USD?
  phrasing_ops: 1
  slug: zero-hash-index-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Create and Manage Individual Participants
  name: Zero Hash Individual Participants API
  phrasing_intents:
  - id: postParticipantsCustomersNew
    intent: Submit a new customer for settlement
    question: How do I submit a brand-new customer to my zerohash platform for customer settlements?
  - id: postParticipantsDocuments
    intent: Submit a document for me or a customer
    question: How do I upload a verification document for myself or one of my platform's customers?
  - id: patchParticipantsCustomersByParticipantCode
    intent: Update a platform customer
    question: How do I update a customer profile I already onboarded on my platform?
  - id: postParticipantsCustomersByParticipantCodeLock
    intent: Lock a customer on the platform
    question: How do I alert zerohash when a platform terminates a customer?
  - id: postParticipantsBeneficiariesNew
    intent: Create a beneficiary on the platform
    question: How do I onboard a beneficiary to my platform?
  - id: patchParticipantsBeneficiariesByParticipantCode
    intent: Update a beneficiary
    question: How do I update a beneficiary's details on my platform?
  - id: patchParticipantByParticipantCodeLimits
    intent: Update a participant's transaction limits
    question: How do I set custom transaction limits for a participant?
  phrasing_ops: 7
  slug: zero-hash-individual-participants-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Request For Quote and Execution Services
  name: Zero Hash Liquidity API
  phrasing_intents:
  - id: getLiquidityRfq
    intent: Get a liquidity quote over HTTP GET
    question: How do I get a buy or sell quote for an asset over the GET endpoint?
  - id: postLiquidityRfq
    intent: Get a quote for an asset trade
    question: Can I get a price quote for buying or selling an asset through the liquidity RFQ?
  - id: patchLiquidityRfq
    intent: Update an active quote's total
    question: Can I change the total amount of an active quote before execution?
  - id: postLiquidityExecute
    intent: Execute a liquidity quote
    question: How do I execute a quote I received?
  phrasing_ops: 4
  slug: zero-hash-liquidity-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Market Data Services
  name: Zero Hash Market Data API
  phrasing_intents:
  - id: getMarketDataSymbolData
    intent: List market data for an asset
    question: What is the current market data for BTC/USD?
  - id: getMarketDataOhlcv
    intent: Get OHLCV candles for an asset
    question: Can I get daily candlesticks for BTC/USD?
  - id: getMarketDataNewsLatest
    intent: List market news articles
    question: What are the latest crypto market news articles?
  - id: getMarketDataNewsFeeds
    intent: List news article feeds
    question: Which market data feeds can I pull news articles from?
  - id: getMarketDataNewsCategories
    intent: List news article categories
    question: What categories can I use to filter market data news?
  - id: getMarketDataImageByPath
    intent: Download a news image by path
    question: Can I download an image from a news article by its path?
  phrasing_ops: 6
  slug: zero-hash-market-data-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: The Movements API from Zero Hash — 1 operation(s) for movements.
  name: Zero Hash Movements API
  phrasing_intents:
  - id: getMovements
    intent: List account movements
    question: What has moved on my accounts in the last two months?
  phrasing_ops: 1
  slug: zero-hash-movements-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: The Organization Token API from Zero Hash — 1 operation(s) for organization token.
  name: Zero Hash Organization Token API
  phrasing_intents:
  - id: getAccessToken
    intent: Get an access token for an organization
    question: How do I get an access token for an organization's API sessions?
  phrasing_ops: 1
  slug: zero-hash-organization-token-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Participant jurisdiction endpoints
  name: Zero Hash Participant Jurisdictions API
  phrasing_intents:
  - id: getJurisdictionCountries
    intent: List countries for participant jurisdictions
    question: Which countries can a participant choose for their jurisdiction?
  - id: getJurisdictionSubdivisions
    intent: List a country's subdivisions
    question: What states or provinces exist within a given country?
  - id: postJurisdictionEvaluateOnboarding
    intent: Check if onboarding is allowed in a jurisdiction
    question: Is onboarding permitted in a particular jurisdiction?
  phrasing_ops: 3
  slug: zero-hash-participant-jurisdictions-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Power your checkout with crypto and stablecoins
  name: Zero Hash Payins API
  phrasing_intents:
  - id: postPayRfq
    intent: Request a payin quote
    question: How do I get a deposit address and rate for a shopper's payin?
  - id: postPayByIdRfq
    intent: Refresh an expiring payin quote
    question: Can I get a new rate for a payin quote that is about to expire?
  - id: getPayTransactions
    intent: List payin transactions
    question: Which payin transactions has my platform received?
  - id: getPayLimits
    intent: Check payin authorization limits
    question: What are my payin limits and volume totals?
  - id: deletePayByIdApproval
    intent: Cancel a pending manual approval
    question: How do I withdraw a Tier 4 payin that is awaiting compliance review?
  phrasing_ops: 5
  slug: zero-hash-payins-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Payment Services
  name: Zero Hash Payments API
  phrasing_intents:
  - id: postPaymentsExternalAccounts
    intent: Link an external account to a participant
    question: How do I link a participant's bank account using a Plaid processor token?
  - id: getPaymentsExternalAccounts
    intent: List external accounts
    question: Which external accounts are linked to my platform?
  - id: postPaymentsExternalAccountsByExternalAccountIdClose
    intent: Close an external account
    question: How do I stop a participant from paying out of a linked account?
  - id: postPayments
    intent: Create a fiat pre-fund or crypto payout payment
    question: Can I create a fiat pre-fund or settlement payment?
  - id: getPayments
    intent: List payouts
    question: What payouts has my platform made recently?
  - id: getPaymentsByPaymentId
    intent: Get a payout
    question: What is the status of a specific payout?
  - id: getPaymentsSettlements
    intent: List pending ACH settlements
    question: What ACH settlements are still pending for my platform?
  - id: postPaymentsByTransactionIdRetry
    intent: Retry a failed fiat transaction
    question: How do I retry a fiat transaction that was returned?
  phrasing_ops: 12
  slug: zero-hash-payments-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Crypto payouts
  name: Zero Hash Payouts API
  phrasing_intents:
  - id: getPayouts
    intent: Check a payout's lifecycle state
    question: Has my payout gone through yet?
  - id: postPayouts
    intent: Submit or validate a payout
    question: How do I send a payout to a beneficiary?
  phrasing_ops: 2
  slug: zero-hash-payouts-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Positions and Balances monitoring
  name: Zero Hash Positions API
  phrasing_intents:
  - id: getPositions
    intent: List all positions
    question: What positions do I hold across all platforms?
  - id: getPositionsPlatformByPlatformCode
    intent: List a platform's positions
    question: Which positions does a particular platform hold?
  - id: getPositionsParticipantById
    intent: List a participant's positions
    question: What positions does a specific participant hold?
  phrasing_ops: 3
  slug: zero-hash-positions-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Basic API Endpoints
  name: Zero Hash Public API
  phrasing_intents:
  - id: getTime
    intent: Get the current server time
    question: What is the current server time on the ZeroHash server?
  phrasing_ops: 1
  slug: zero-hash-public-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Generic Participant management endpoints
  name: Zero Hash Query Participants API
  phrasing_intents:
  - id: getParticipants
    intent: List participants I am associated with
    question: Which participants am I associated with?
  - id: getParticipantsByEmail
    intent: Look up a participant by email
    question: How do I find a participant's details from their email address?
  - id: getParticipantByParticipantCodeLimits
    intent: Get a participant's transaction limits
    question: What are the transaction limits for a participant?
  - id: getParticipantByParticipantCodeKycStatus
    intent: Get a participant's KYC status
    question: Has a participant passed KYC?
  - id: getParticipantByParticipantCodeBasicInfo
    intent: Get a participant's basic info
    question: What basic information is stored for a participant?
  - id: getParticipantByParticipantCodeSanctionScreeningInfo
    intent: Get a participant's sanction screening info
    question: Has a participant cleared sanction screening?
  - id: getParticipantByParticipantCodeFullInfo
    intent: Get a participant's full info
    question: Can I get a participant's full profile including KYC and limits?
  - id: getParticipantByParticipantCodeFullInfoDocumentMetadata
    intent: List KYC documents on a participant
    question: Which KYC documents are on file for a participant?
  phrasing_ops: 10
  slug: zero-hash-query-participants-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Rewards Distribution Service
  name: Zero Hash Rewards API
  phrasing_intents:
  - id: postRewards
    intent: Disperse rewards to a participant
    question: How do I disperse tokens as a reward to a participant?
  phrasing_ops: 1
  slug: zero-hash-rewards-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: SDK Authorization Services
  name: Zero Hash SDK Authorization API
  phrasing_intents:
  - id: postClientAuthToken
    intent: Generate a temporary SDK client access token
    question: How do I get a temporary JWT to start a zerohash SDK module for one of my end users?
  - id: postRevokeAuthToken
    intent: Revoke a client access token
    question: How do I invalidate a client token so it can't initialize the SDK?
  phrasing_ops: 2
  slug: zero-hash-sdk-authorization-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Staking, Unstaking and associated Rewards Services
  name: Zero Hash Staking API
  phrasing_intents:
  - id: postStakes
    intent: Stake an asset
    question: How do I stake an asset for my participant?
  - id: postStakesUnstake
    intent: Unstake an asset
    question: How do I withdraw staked assets back to my settlement account?
  - id: postStakesByStakeIdCancel
    intent: Cancel a pending stake
    question: How do I cancel a stake that hasn't been processed yet?
  - id: postStakesUnstakeByUnstakeIdCancel
    intent: Cancel a pending unstake
    question: Can I cancel an unstake request before it is processed?
  - id: getStakesByStakeIdStatus
    intent: Check a stake's status
    question: Has my stake been processed yet?
  - id: getStakesUnstakeByUnstakeIdStatus
    intent: Check an unstake's status
    question: Has my unstake request been processed?
  - id: getStakesByParticipantCode
    intent: List a participant's stakes
    question: What assets is my participant staking and how much?
  - id: getStakesByParticipantCodeRewards
    intent: List a participant's staking rewards
    question: How much staking reward has my participant earned?
  phrasing_ops: 9
  slug: zero-hash-staking-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: The Trade Strategy API from Zero Hash — 13 operation(s) for trade strategy.
  name: Zero Hash Trade Strategy API
  phrasing_intents:
  - id: postStrategies
    intent: Create an investment strategy
    question: How do I create a new investment strategy?
  - id: getStrategies
    intent: List investment strategies
    question: Which investment strategies exist on my platform?
  - id: getStrategiesByStrategyId
    intent: Get an investment strategy
    question: What are the settings of one strategy?
  - id: patchStrategiesByStrategyId
    intent: Update a strategy's metadata
    question: Can I change the metadata on a strategy?
  - id: postStrategiesByStrategyIdEnroll
    intent: Enroll participants into a strategy
    question: How do I enroll new traders into a strategy?
  - id: postStrategiesByStrategyIdTopUp
    intent: Top up participants' positions
    question: How do I add fiat to traders' positions?
  - id: postStrategiesByStrategyIdPartialSell
    intent: Partially sell a participant's holdings
    question: Can I sell only part of a trader's position?
  - id: postStrategiesByStrategyIdLiquidate
    intent: Fully exit participants from a strategy
    question: How do I fully exit traders from a strategy?
  phrasing_ops: 16
  slug: zero-hash-trade-strategy-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Trade Settlement Services
  name: Zero Hash Trades API
  phrasing_intents:
  - id: postTrades
    intent: Submit a trade
    question: How do I submit a trade executed outside zerohash?
  - id: getTrades
    intent: List trades
    question: Which trades did my platform execute?
  - id: postTradesBatch
    intent: Submit a batch of trades
    question: Can I submit many trades in one request?
  - id: getTradesByTradeId
    intent: Get a trade
    question: What are the details of one trade?
  phrasing_ops: 4
  slug: zero-hash-trades-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Initiate and monitor transfers between accounts
  name: Zero Hash Transfers API
  phrasing_intents:
  - id: getTransfers
    intent: List transfers
    question: Which transfers have I made to a particular participant?
  - id: postTransfers
    intent: Transfer an amount between accounts
    question: How do I move currency from one account to another?
  - id: getTransfersById
    intent: Get a transfer
    question: What are the details of one transfer I sent or received?
  phrasing_ops: 3
  slug: zero-hash-transfers-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: The User Token API from Zero Hash — 1 operation(s) for user token.
  name: Zero Hash User Token API
  phrasing_intents:
  - id: startSession
    intent: Start a Connect session
    question: How do I get a JWT to call the Connect API?
  phrasing_ops: 1
  slug: zero-hash-user-token-api
- baseURL: https://api.zerohash.com
  baseurl_source: declared
  description: Initiate and monitor withdrawals from accounts
  name: Zero Hash Withdrawals API
  phrasing_intents:
  - id: postWithdrawalsRequests
    intent: Request a withdrawal
    question: How do I request a withdrawal from a payout account?
  - id: getWithdrawalsRequests
    intent: List withdrawal requests
    question: Which withdrawal requests have I created for my participant?
  - id: getWithdrawalsRequestsById
    intent: Get a withdrawal request
    question: What is the status of one withdrawal request?
  - id: deleteWithdrawalsRequestsById
    intent: Reject a pending withdrawal request
    question: How do I cancel a withdrawal request that is still pending?
  - id: postWithdrawalsExecute
    intent: Execute a quoted withdrawal
    question: How do I send a withdrawal using a locked network fee quote?
  - id: postWithdrawalsUma
    intent: Withdraw to a UMA address
    question: How do I send Bitcoin to a recipient's UMA address on Lightning?
  - id: getWithdrawalsUmalookupByRecipient
    intent: Look up a UMA address
    question: Is a recipient's UMA address valid and what currencies can it receive?
  - id: getWithdrawalsDigitalAssetAddresses
    intent: List withdrawal crypto addresses
    question: Which digital asset withdrawal addresses exist for my participant?
  phrasing_ops: 14
  slug: zero-hash-withdrawals-api
artifact_total: 73
asyncapis:
- description: ''
  name: Zero Hash Webhooks
  slug: zero-hash-webhooks
collections:
- collection_type: open
  name: zerohash Accounts API
  slug: open-zero-hash-accounts-api
- collection_type: open
  name: zerohash Assets API
  slug: open-zero-hash-assets-api
- collection_type: open
  name: zerohash Awards API
  slug: open-zero-hash-awards-api
- collection_type: open
  name: zerohash CLOB API
  slug: open-zero-hash-clob-api
- collection_type: open
  name: zerohash Convert and Withdraw API
  slug: open-zero-hash-convert-and-withdraw-api
- collection_type: open
  name: zerohash Customer Accounts (MTA) Customer Accounts (MTA) API
  slug: open-zero-hash-customer-accounts-mta-api
- collection_type: open
  name: zerohash Deposits API
  slug: open-zero-hash-deposits-api
- collection_type: open
  name: zerohash Entity Participants API
  slug: open-zero-hash-entity-participants-api
- collection_type: open
  name: zerohash Fund API
  slug: open-zero-hash-fund-api
- collection_type: open
  name: zerohash Index API
  slug: open-zero-hash-index-api
- collection_type: open
  name: zerohash Individual Participants API
  slug: open-zero-hash-individual-participants-api
- collection_type: open
  name: zerohash Liquidity API
  slug: open-zero-hash-liquidity-api
- collection_type: open
  name: zerohash Market Data API
  slug: open-zero-hash-market-data-api
- collection_type: open
  name: zerohash Movements API
  slug: open-zero-hash-movements-api
- collection_type: open
  name: Connect Organization Token API
  slug: open-zero-hash-organization-token-api
- collection_type: open
  name: zerohash Participant Jurisdictions API
  slug: open-zero-hash-participant-jurisdictions-api
- collection_type: open
  name: zerohash Payins API
  slug: open-zero-hash-payins-api
- collection_type: open
  name: zerohash Payments API
  slug: open-zero-hash-payments-api
- collection_type: open
  name: zerohash Payouts API
  slug: open-zero-hash-payouts-api
- collection_type: open
  name: zerohash Positions API
  slug: open-zero-hash-positions-api
- collection_type: open
  name: zerohash Public API
  slug: open-zero-hash-public-api
- collection_type: open
  name: zerohash Query Participants API
  slug: open-zero-hash-query-participants-api
- collection_type: open
  name: zerohash Rewards API
  slug: open-zero-hash-rewards-api
- collection_type: open
  name: zerohash SDK Authorization API
  slug: open-zero-hash-sdk-authorization-api
- collection_type: open
  name: zerohash Staking API
  slug: open-zero-hash-staking-api
- collection_type: open
  name: zerohash Trade Strategy API
  slug: open-zero-hash-trade-strategy-api
- collection_type: open
  name: zerohash Trades API
  slug: open-zero-hash-trades-api
- collection_type: open
  name: zerohash Transfers API
  slug: open-zero-hash-transfers-api
- collection_type: open
  name: Connect User Token API
  slug: open-zero-hash-user-token-api
- collection_type: open
  name: zerohash Withdrawals API
  slug: open-zero-hash-withdrawals-api
common:
- group: other
  href: https://artifacts.apis.io/zero-hash/capabilities/zero-hash-capability-edges.yml
  title: Zero Hash Business Capability Map
  type: CapabilityMap
  url: capabilities/zero-hash-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zero-hash/mcp/zero-hash-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zero-hash-mcp.yml
- group: other
  href: https://artifacts.apis.io/zero-hash/overlays/zero-hash-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zero-hash-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/zero-hash/security/zero-hash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zero-hash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zerohash.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zerohash.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zerohash.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zerohash.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zerohash.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://zerohash.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://zerohash.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seedcx
- group: commercial
  title: ''
  type: Pricing
  url: https://zerohash.com/disclosures/pricing-and-fees
- group: start
  title: ''
  type: SignUp
  url: https://zerohash.com/contact
- group: start
  title: ''
  type: Login
  url: https://portal.zerohash.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.zerohash.com/page/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.zerohash.com/page/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zerohash.com
- group: operate
  href: https://artifacts.apis.io/zero-hash/changelog/zero-hash-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zero-hash-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.zerohash.com/changelog
- group: auth
  title: ''
  type: Compliance
  url: https://zerohash.com/security
- group: auth
  href: https://artifacts.apis.io/zero-hash/security/zero-hash-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zero-hash-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zero-hash/security/zero-hash-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/zero-hash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zero-hash/security/zero-hash-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zero-hash-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zero-hash/well-known/zero-hash-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zero-hash-security.txt
- group: agent
  href: https://artifacts.apis.io/zero-hash/well-known/zero-hash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zero-hash-well-known.yml
- group: agent
  href: https://artifacts.apis.io/zero-hash/llms/zero-hash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zero-hash-llms.txt
- group: build
  href: https://artifacts.apis.io/zero-hash/packages/zero-hash-packages.yml
  title: ''
  type: Packages
  url: packages/zero-hash-packages.yml
- group: build
  href: https://artifacts.apis.io/zero-hash/packages/zero-hash-packages.yml
  title: ''
  type: SDKs
  url: packages/zero-hash-packages.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/components/zero-hash-components.yml
  title: ''
  type: Components
  url: components/zero-hash-components.yml
- group: start
  href: https://artifacts.apis.io/zero-hash/sandbox/zero-hash-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zero-hash-sandbox.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/conventions/zero-hash-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zero-hash-conventions.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/conventions/zero-hash-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/zero-hash-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zero-hash/authentication/zero-hash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zero-hash-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zero-hash/scopes/zero-hash-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zero-hash-scopes.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/errors/zero-hash-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zero-hash-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/lifecycle/zero-hash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zero-hash-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/conformance/zero-hash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zero-hash-conformance.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/data-model/zero-hash-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zero-hash-data-model.yml
- group: design
  href: https://artifacts.apis.io/zero-hash/asyncapi/zero-hash-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zero-hash-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/zero-hash/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/zero-hash/terms/zero-hash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zero-hash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zero-hash/privacy/zero-hash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zero-hash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zero-hash/compliance/zero-hash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zero-hash-compliance.yml
- group: other
  href: https://artifacts.apis.io/zero-hash/eligibility/zero-hash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zero-hash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zero-hash/ai-preferences/zero-hash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zero-hash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zero-hash/data-license/zero-hash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zero-hash-data-license.yml
created: '2026-08-05'
description: Zero Hash is a regulated digital-asset infrastructure provider that lets banks, brokerages, fintechs, payroll platforms and payment service providers embed crypto, stablecoin and tokenized-asset capability without holding licenses or running blockchain infrastructure themselves. The platform covers trading (RFQ liquidity and a central limit order book reachable over REST and FIX 5.0), qualified custody, staking, rewards and portfolio strategies, plus a Transact side that handles on/off ramps, account funding, payins, payouts, remittances and settlement across 100+ assets and 40+ chains. Participant onboarding, KYC, sanctions screening, jurisdiction evaluation and travel-rule handling are exposed as first-class API resources, and a Tokenize product line covers a tokenization engine and tokenization payment rails. Integration surfaces include a 167-operation REST API secured with HMAC-SHA256 request signing, a private WebSocket feed for balances and RFQ prices, a FIX gateway for
  CLOB order entry and market data, an outbound webhook catalog, and a large family of embeddable JavaScript/React SDK modules for buy, sell, onboarding, funding, withdrawals and account linking.
image: https://cdn.prod.website-files.com/68c59605946d2fed8ac8bcbd/6a0c76136695e559d8cffe0f_zerohash%20-%20512.png
layout: provider
modified: '2026-08-05'
name: Zero Hash
nav: Providers
network: true
overview: 'Zero Hash publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Accounts API, Assets API, Awards API, and 28 more. Tagged areas include Company, Crypto Infrastructure, Digital Assets, Stablecoins, and Payments.


  The Zero Hash catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Zero Hash''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 40 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Zero Hash API Rules
  rule_count: 65
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 23
  slug: zero-hash-rules
scopes:
- name: Zero Hash Scopes
  scope_count: 4
  slug: zero-hash-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 19.5
      score: 41.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.91
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 62.2
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 50.0
  previous_composite: 61.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 41.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zero-hash/zero-hash-2026-08-17T083054.png
security:
- kind: authentication
  name: Zero Hash Authentication
  slug: zero-hash-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Zero Hash Domain Security
  slug: zero-hash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Zero Hash Vulnerability Disclosure
  slug: zero-hash-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Zero Hash Trust Center
  slug: zero-hash-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 1, SOC 2 Type 2, ISO/IEC 27001:2022, Regulation SCI, DORA, GDPR, CCPA, 23 NYCRR 500
skill_count: 5
skills:
- name: zero-hash-account-funding
  slug: zero-hash-account-funding
  url: https://artifacts.apis.io/zero-hash/skills/zero-hash-account-funding.md
- name: zero-hash-crypto-withdrawal
  slug: zero-hash-crypto-withdrawal
  url: https://artifacts.apis.io/zero-hash/skills/zero-hash-crypto-withdrawal.md
- name: zero-hash-onboard-participant
  slug: zero-hash-onboard-participant
  url: https://artifacts.apis.io/zero-hash/skills/zero-hash-onboard-participant.md
- name: zero-hash-payout
  slug: zero-hash-payout
  url: https://artifacts.apis.io/zero-hash/skills/zero-hash-payout.md
- name: zero-hash-rfq-trade
  slug: zero-hash-rfq-trade
  url: https://artifacts.apis.io/zero-hash/skills/zero-hash-rfq-trade.md
slug: zero-hash
tags:
- Company
- Crypto Infrastructure
- Digital Assets
- Stablecoins
- Payments
- Payouts
- Tokenization
- Custody
- Staking
- Settlement
- Embedded Finance
- On-Off Ramp
- Liquidity
- FIX Protocol
- Webhook
- WebSocket
- KYC
- Compliance
- Remittances
- Agentic Finance
website: https://zerohash.com/
---
