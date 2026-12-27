---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 46.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 61
  human_in_the_loop: 3
  name: Paxos Agentic Access
  operation_count: 125
  slug: paxos-agentic-access
  summary_line: 125 operations · 61 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Account Members allow you to associate an Identity with an Account on our Platform. Each Account can be linked to multiple Identities, which supports Joint Accounts (where two Identities have the abil
  name: Paxos Account Members API
  phrasing_intents:
  - id: AddAccountMembers
    intent: Add members to an account
    question: How do I add joint owners to an account?
  - id: DeleteAccountMember
    intent: Remove an account member
    question: How do I remove a joint owner from an account?
  phrasing_ops: 2
  slug: paxos-account-members-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: 'Accounts connect Identities (persons or institutions) to Profiles (asset balances). Key features include: - **Balance Management**: Track and manage profile balances via [Subledgering](https://docs.pa'
  name: Paxos Accounts API
  phrasing_intents:
  - id: ListAccounts
    intent: List accounts
    question: Which accounts have been created by a given identity?
  - id: CreateAccount
    intent: Create an account for an identity
    question: How do I create an account for a client identity?
  - id: UpdateAccount
    intent: Update an existing account
    question: How do I change the description or metadata on an account I already have?
  - id: GetAccount
    intent: Get an account
    question: What are the details of one account?
  phrasing_ops: 4
  slug: paxos-accounts-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Address Verification API from Paxos — 3 operation(s) for address verification.
  name: Paxos Address Verification API
  phrasing_intents:
  - id: ListVerifications
    intent: List address verifications
    question: Which addresses have I verified on a given network?
  - id: CreateVerification
    intent: Verify an address
    question: How do I verify a deposit address is controlled by its owner?
  - id: SubmitSignature
    intent: Submit a signature for address verification
    question: How do I submit the signature proving I control an address?
  - id: GetVerification
    intent: Get an address verification
    question: Has a particular address verification been completed?
  phrasing_ops: 4
  slug: paxos-address-verification-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: API credentials allow programmatic access to Paxos APIs. These endpoints enable you to manage and view your API credentials.
  name: Paxos API Credentials API
  phrasing_intents:
  - id: ListApiCredentials
    intent: List API credentials
    question: Which API credentials have I created?
  - id: DeleteApiCredentials
    intent: Delete API credentials
    question: How do I stop a client from using its API credentials?
  phrasing_ops: 2
  slug: paxos-api-credentials-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Claims represent rewards paid out on-chain. Use claim schedules to automate daily reward claims. *These endpoints are only relevant for whitelisted Rewards partners.*
  name: Paxos Claims API
  phrasing_intents:
  - id: ListClaimSchedules
    intent: List reward claim schedules
    question: Which reward claim schedules are set up for automatic claims?
  - id: CreateClaimSchedule
    intent: Create a reward claim schedule
    question: How do I set up automatic reward claims on a schedule?
  - id: DeleteClaimSchedule
    intent: Delete a reward claim schedule
    question: How do I stop automatic reward claims by deleting a schedule?
  - id: UpdateClaimSchedule
    intent: Update a reward claim schedule
    question: Can I change the days or time of an existing claim schedule?
  - id: ListClaims
    intent: List reward claims
    question: Which reward claims have been made, and what are their statuses?
  phrasing_ops: 5
  slug: paxos-claims-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: For [Paxos Global PTE Ltd](https://help.paxos.com/hc/en-us/articles/9647005243284) users, update or reject a crypto deposit that does not contain the required [travel rule](https://help.paxos.com/hc/e
  name: Paxos Crypto Deposits API
  phrasing_intents:
  - id: RejectCryptoDeposit
    intent: Reject a pending crypto deposit
    question: Can I reject a crypto deposit waiting for travel rule info?
  - id: UpdateCryptoDeposit
    intent: Update a blocked crypto deposit
    question: How do I fix a crypto deposit blocked for travel rule info?
  phrasing_ops: 2
  slug: paxos-crypto-deposits-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Crypto Withdrawals API from Paxos — 3 operation(s) for crypto withdrawals.
  name: Paxos Crypto Withdrawals API
  phrasing_intents:
  - id: PutCryptoDestinationAddress
    intent: Add or update a crypto withdrawal address
    question: How do I add a new address to send crypto to?
  - id: ListCryptoDestinationAddresses
    intent: List crypto withdrawal addresses
    question: Which crypto addresses have I saved for withdrawals?
  - id: CreateCryptoWithdrawal
    intent: Withdraw crypto to a destination address
    question: How do I send crypto from my Paxos account to an address?
  phrasing_ops: 3
  slug: paxos-crypto-withdrawals-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Deposit Addresses API from Paxos — 1 operation(s) for deposit addresses.
  name: Paxos Deposit Addresses API
  phrasing_intents:
  - id: ListDepositAddresses
    intent: List deposit addresses
    question: Which deposit addresses exist for a profile or account?
  - id: CreateDepositAddress
    intent: Create a deposit address
    question: How do I get a deposit address for a profile on a blockchain?
  phrasing_ops: 2
  slug: paxos-deposit-addresses-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Events API allows you to fetch events that occurred on the Paxos platform with the full event payload. This REST API can be used as part of your webhook integrations (including rebuilding your eve
  name: Paxos Events API
  phrasing_intents:
  - id: ListEvents
    intent: List system events
    question: What events has the system created recently?
  - id: GetEvent
    intent: Get a system event
    question: How do I look up one event by its id?
  phrasing_ops: 2
  slug: paxos-events-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The ExchangePublic API from Paxos — 2 operation(s) for exchangepublic.
  name: Paxos ExchangePublic API
  phrasing_intents:
  - id: ListProfileExecutions
    intent: List a profile's trade executions
    question: What trades has a profile executed?
  - id: ListProfileOrders
    intent: List a profile's orders
    question: How do I see all my orders on Paxos Exchange?
  phrasing_ops: 2
  slug: paxos-exchangepublic-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Fees API from Paxos — 1 operation(s) for fees.
  name: Paxos Fees API
  phrasing_intents:
  - id: CreateCryptoWithdrawalFee
    intent: Get a guaranteed fee for a crypto withdrawal
    question: What will a crypto withdrawal cost before I send it?
  phrasing_ops: 1
  slug: paxos-fees-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: 'The Fiat Transfers API allows clients to deposit and withdraw fiat via the following Fiat Networks: Wire (Fedwire and SWIFT) and CUBIX. The supported asset is USD. The full set of Fiat Transfers API e'
  name: Paxos Fiat Transfers API
  phrasing_intents:
  - id: ListFiatAccounts
    intent: List fiat withdrawal accounts
    question: Which bank accounts can I withdraw fiat to?
  - id: CreateFiatAccount
    intent: Create a fiat withdrawal account
    question: How do I add a bank account for fiat withdrawals?
  - id: GetFiatAccount
    intent: Get a fiat withdrawal account
    question: What is the full routing and account number of a fiat account?
  - id: DeleteFiatAccount
    intent: Delete a fiat withdrawal account
    question: Can I remove a bank account so I can't withdraw to it anymore?
  - id: UpdateFiatAccount
    intent: Update a fiat withdrawal account
    question: Can I change the routing details on a fiat account?
  - id: ListFiatDepositInstructions
    intent: List fiat deposit instructions
    question: What deposit instructions exist for my account?
  - id: CreateFiatDepositInstructions
    intent: Create fiat deposit instructions
    question: How do I set up instructions for depositing fiat into a profile?
  - id: GetFiatDepositInstructions
    intent: Get fiat deposit instructions
    question: What are the deposit instructions for a given ID?
  phrasing_ops: 9
  slug: paxos-fiat-transfers-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: An Identity represents a person or institution who is able to take actions on the Paxos Platform. Depending on your integration type you might not need to create Identities for your end users. Identit
  name: Paxos Identity API
  phrasing_intents:
  - id: ListIdentities
    intent: List identities
    question: Which identities have been created or updated recently?
  - id: CreateIdentity
    intent: Create a person or institution identity
    question: How do I create a new person identity on Paxos?
  - id: GetIdentity
    intent: Get an identity
    question: How do I look up one identity by its id?
  - id: UpdateIdentity
    intent: Update an identity
    question: How do I change the details of an existing identity?
  phrasing_ops: 4
  slug: paxos-identity-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Identity Controls API from Paxos — 1 operation(s) for identity controls.
  name: Paxos Identity Controls API
  phrasing_intents:
  - id: ListIdentityControls
    intent: List identity controls on an identity
    question: What identity controls are set on a customer's identity?
  - id: DeleteIdentityControl
    intent: Remove an identity control
    question: How do I lift a hold I placed on an identity?
  - id: CreateIdentityControl
    intent: Set an identity control on an identity
    question: How do I put a hold on a customer's identity?
  phrasing_ops: 3
  slug: paxos-identity-controls-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: 'The Identity Documents API allows clients to send documents to Paxos to validate identities during the KYC process. Files can be updated multiple times by re-sending the document type for processing. '
  name: Paxos Identity Documents API
  phrasing_intents:
  - id: ListIdentityDocuments
    intent: List an identity's documents
    question: Which documents are on file for a customer's identity?
  - id: DocumentUpload
    intent: Get a URL to upload an identity document
    question: How do I upload a document for identity verification?
  phrasing_ops: 2
  slug: paxos-identity-documents-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Institution Members allow you to associate persons with an institution on our Platform. Each institution can have multiple members, with each member representing the relationship to a person identity.
  name: Paxos Institution Members API
  phrasing_intents:
  - id: AddInstitutionMembers
    intent: Add members to an institution
    question: How do I add new people to an institution?
  - id: DeleteInstitutionMember
    intent: Remove an institution member
    question: How do I remove someone from an institution?
  phrasing_ops: 2
  slug: paxos-institution-members-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Internal Transfers API from Paxos — 1 operation(s) for internal transfers.
  name: Paxos Internal Transfers API
  phrasing_intents:
  - id: CreateInternalTransfer
    intent: Move assets between a customer's profiles
    question: How do I move crypto or fiat between two profiles a customer owns?
  phrasing_ops: 1
  slug: paxos-internal-transfers-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Issuer Quotes are "held rates" offered by Paxos to mint or redeem Paxos-issued assets at a specific price within a period of time - for example, the option to buy PAXG within the next 5 seconds for $3
  name: Paxos Issuer Quotes API
  phrasing_intents:
  - id: CreateIssuerQuote
    intent: Request a PAXG mint or redeem quote
    question: How do I get a quote to mint PAXG tokens?
  - id: GetIssuerQuoteSettlementAvailability
    intent: Check PAXG settlement availability
    question: How much PAXG can I buy immediately?
  - id: CreateIssuerQuoteExecution
    intent: Execute an issuer quote
    question: How do I execute a PAXG quote I already requested?
  - id: ListIssuerQuoteExecutions
    intent: List PAXG quote executions
    question: Which PAXG mint and redeem quotes have I executed?
  phrasing_ops: 4
  slug: paxos-issuer-quotes-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Limits API from Paxos — 1 operation(s) for limits.
  name: Paxos Limits API
  phrasing_intents:
  - id: ListTransferLimits
    intent: List transfer limits for a transaction type
    question: What are the daily and monthly transfer limits for a given transaction type?
  phrasing_ops: 1
  slug: paxos-limits-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Market data provides various parameters of the order book and historical order data.
  name: Paxos Market Data API
  phrasing_intents:
  - id: ListMarkets
    intent: List markets available for trading
    question: Which markets are currently available for trading?
  - id: GetOrderBook
    intent: Get the order book for a market
    question: What are the current bids and asks for a market?
  - id: ListRecentExecutions
    intent: List recent trades on a market
    question: Who has been trading on a market recently?
  - id: GetTicker
    intent: Get 24-hour ticker statistics
    question: What are the 24-hour stats for a market?
  phrasing_ops: 4
  slug: paxos-market-data-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: A Monitoring Address is a blockchain address that Paxos monitors daily for eligible stablecoin activity and determines the amount of rewards your organization will earn. We recommend adding any addres
  name: Paxos Monitoring Addresses API
  phrasing_intents:
  - id: ListMonitoringAddress
    intent: List addresses being monitored for rewards
    question: Which addresses is Paxos monitoring for rewards?
  - id: CreateMonitoringAddress
    intent: Add an address to monitor for rewards
    question: How do I start tracking rewards for an address?
  - id: GetMonitoringAddress
    intent: Get a monitored address
    question: What name and network are set on a monitored address?
  - id: UpdateMonitoringAddress
    intent: Rename a monitored address
    question: Can I rename a monitored address?
  phrasing_ops: 4
  slug: paxos-monitoring-addresses-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Orchestration Rules API from Paxos — 2 operation(s) for orchestration rules.
  name: Paxos Orchestration Rules API
  phrasing_intents:
  - id: ListOrchestrationRules
    intent: List orchestration rules
    question: Which orchestration rules are set up to auto-convert deposits?
  - id: CreateOrchestrationRule
    intent: Create an orchestration rule
    question: How do I auto-convert crypto deposits into a bank account?
  - id: DeleteOrchestrationRule
    intent: Delete an orchestration rule
    question: How do I stop an orchestration rule from triggering new conversions?
  phrasing_ops: 3
  slug: paxos-orchestration-rules-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Orchestrations API from Paxos — 2 operation(s) for orchestrations.
  name: Paxos Orchestrations API
  phrasing_intents:
  - id: ListOrchestrations
    intent: List orchestrations
    question: Which orchestrations moved funds from one asset to another?
  - id: CreateOrchestration
    intent: Move funds in a one-off orchestration
    question: How do I move a set amount from a source asset to a destination asset in one workflow?
  - id: GetOrchestration
    intent: Get an orchestration
    question: What is the status of a specific orchestration?
  phrasing_ops: 3
  slug: paxos-orchestrations-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: '<p>There are three types of orders: market, limit and post-only.</p> <p>Market orders guarantee execution at a variable price and quantity. Limit orders guarantee price and quantity at the time of exe'
  name: Paxos Orders API
  phrasing_intents:
  - id: ListExecutions
    intent: List order executions
    question: What has happened to the orders I placed on a profile?
  - id: ListOrders
    intent: List orders on a profile
    question: Which orders have I placed on a profile?
  - id: CreateOrder
    intent: Create a buy or sell order
    question: How do I buy crypto at a set price with a limit order?
  - id: GetOrder
    intent: Get an order's state
    question: Is my order filled yet?
  - id: CancelOrder
    intent: Cancel an order
    question: How do I cancel an order I no longer want?
  phrasing_ops: 5
  slug: paxos-orders-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Move assets between two Entities belonging to the same Organization or to a different Organization on the Paxos platform. > Transferring USD between Entities is prohibited in some jurisdictions. Conta
  name: Paxos Transfers API
  phrasing_intents:
  - id: CreatePaxosTransfer
    intent: Transfer assets between profiles
    question: How do I move crypto or fiat from one profile to another?
  phrasing_ops: 1
  slug: paxos-paxos-transfers-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Payments represent actual transfers of rewards to the payout address associated with a given statement. Payments are made on-chain to a specified payout address. Payments tie 1:1 with a statement amou
  name: Paxos Payments API
  phrasing_intents:
  - id: ListPayments
    intent: List payments
    question: Which payments have been made for a customer?
  phrasing_ops: 1
  slug: paxos-payments-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Payout groups encapsulate common rewards characteristics. All monitored addresses that reference a payout group accumulate rewards at the same rate and claim to the payout destination specified for th
  name: Paxos Payout Groups API
  phrasing_intents:
  - id: ListPayoutGroups
    intent: List rewards payout groups
    question: Which payout groups exist for a given asset type?
  - id: CreatePayoutGroup
    intent: Create a rewards payout group
    question: How do I set up a new payout group for rewards?
  - id: DeletePayoutGroup
    intent: Delete a rewards payout group
    question: How do I remove a rewards payout group?
  - id: UpdatePayoutGroup
    intent: Update a rewards payout group
    question: Can I rename a payout group?
  phrasing_ops: 4
  slug: paxos-payout-groups-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: 'Pricing provides historical data related to charting of asset prices. Note: Some Pricing API markets may be unavailable for trading.'
  name: Paxos Pricing API
  phrasing_intents:
  - id: ListPrices
    intent: Get current and yesterday's prices for markets
    question: What is the current price for a market and what was it yesterday?
  - id: ListHistoricalPrices
    intent: Get average prices over time for a market
    question: Can I get average prices for a market at regular time intervals?
  - id: ListHistoricalCandles
    intent: Get OHLCV candles for a market
    question: Can I get candlestick data for a market over a time range?
  phrasing_ops: 3
  slug: paxos-pricing-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Profiles hold asset balances, and every Paxos transaction is on a particular profile. Depending on your integration type, Profiles may be used to reflect both corporate balances or individual user bal
  name: Paxos Profiles API
  phrasing_intents:
  - id: ListProfiles
    intent: List my account profiles
    question: Which profiles exist on my account?
  - id: CreateProfile
    intent: Create a profile
    question: How do I create a new profile on my account?
  - id: GetProfile
    intent: Get a profile
    question: What are the details of a specific profile?
  - id: UpdateProfile
    intent: Rename a profile
    question: How do I rename an existing profile?
  - id: ListProfileBalances
    intent: List a profile's balances
    question: What are the available and trading balances of a profile?
  - id: GetProfileBalance
    intent: Get one asset balance in a profile
    question: How much of a single asset does a profile hold?
  - id: DeactivateProfile
    intent: Deactivate a profile
    question: How do I deactivate a profile?
  phrasing_ops: 7
  slug: paxos-profiles-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Quote Executions buy or sell assets using a Quote obtained from the [Quotes](#tag/Quotes) flow.
  name: Paxos Quote Executions API
  phrasing_intents:
  - id: ListQuoteExecutions
    intent: List quote executions
    question: Which buy or sell executions has my profile done?
  - id: CreateQuoteExecution
    intent: Execute a quote to buy or sell
    question: How do I buy crypto at a guaranteed price from a quote?
  - id: GetQuoteExecution
    intent: Get a quote execution
    question: What is the status of one quote execution?
  phrasing_ops: 3
  slug: paxos-quote-executions-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Quotes are "held rates" offered by Paxos to buy or sell assets at a specific price within a period of time - for example, the option to buy BTC within the next 30 seconds for $8,000. The typical Quote
  name: Paxos Quotes API
  phrasing_intents:
  - id: ListQuotes
    intent: List buy and sell quotes for assets
    question: What are the latest buy and sell quotes for supported assets?
  phrasing_ops: 1
  slug: paxos-quotes-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: 'Reward addresses are blockchain addresses registered for reward attribution. Custody Rewards: For EVM chains, Paxos registers these addresses on-chain for reward calculation and accrual in the token c'
  name: Paxos Reward Addresses API
  phrasing_intents:
  - id: ListAttributionAddresses
    intent: List reward addresses
    question: Which reward addresses have been set up for my customers?
  - id: CreateAttributionAddress
    intent: Create a reward address
    question: How do I create an address for reward attribution?
  - id: BatchCreateAttributionAddresses
    intent: Create several reward addresses at once
    question: Can I create many reward addresses in one request?
  - id: DeleteAttributionAddress
    intent: Delete a reward address
    question: How do I delete a reward address?
  - id: UpdateAttributionAddress
    intent: Update a reward address
    question: How do I change the name or payout group of an existing reward address?
  phrasing_ops: 5
  slug: paxos-reward-addresses-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Rewards details including current reward rates, next accrual time, lifetime earned amounts, and estimated next accrual. *These endpoints are only relevant for whitelisted Rewards partners.*
  name: Paxos Rewards API
  phrasing_intents:
  - id: GetRewardDetails
    intent: Get current reward rates and earned rewards
    question: What are the current reward rates and how much have I earned?
  - id: GetRewardsRates
    intent: Get reward rates for an asset
    question: What reward rate does a specific asset earn?
  phrasing_ops: 2
  slug: paxos-rewards-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Rewards Statements API from Paxos — 2 operation(s) for rewards statements.
  name: Paxos Rewards Statements API
  phrasing_intents:
  - id: ListRewardsStatements
    intent: List monthly rewards statements
    question: What rewards statements have been generated for my partner account?
  - id: GetRewardsStatement
    intent: Download a rewards statement
    question: Where can I download the PDF and CSV of a rewards statement?
  phrasing_ops: 2
  slug: paxos-rewards-statements-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Sandbox Deposits API from Paxos — 1 operation(s) for sandbox deposits.
  name: Paxos Sandbox Deposits API
  slug: paxos-sandbox-deposits-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Sandbox Fiat Transfers API from Paxos — 1 operation(s) for sandbox fiat transfers.
  name: Paxos Sandbox Fiat Transfers API
  slug: paxos-sandbox-fiat-transfers-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The Sandbox Identity API from Paxos — 4 operation(s) for sandbox identity.
  name: Paxos Sandbox Identity API
  slug: paxos-sandbox-identity-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: 'Use the Settlements API to facilitate simultaneous exchange of pre-funded assets. Automate a variety of use cases that require two-party approval, including net settlement of over-the-counter trades, '
  name: Paxos Settlement API
  phrasing_intents:
  - id: ListTransactions
    intent: List settlement transactions
    question: Which settlement transactions have I created or been alleged against?
  - id: CreateTransaction
    intent: Create a bilateral settlement transaction
    question: How do I create a settlement transaction with legs between two profiles?
  - id: GetTransaction
    intent: Get a settlement transaction
    question: What are the details of a settlement transaction I created or was alleged against?
  - id: CancelTransaction
    intent: Cancel a pending settlement transaction
    question: Can I cancel a settlement transaction before it is affirmed?
  - id: AffirmTransaction
    intent: Affirm a settlement transaction
    question: How does the receiving profile confirm a settlement transaction?
  phrasing_ops: 5
  slug: paxos-settlement-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: <p>Convert between fiat and stablecoin using <a href="#operation/CreateStablecoinConversion">Create Stablecoin Conversion</a> and check the status of a <a href="#operation/GetStablecoinConversion">sin
  name: Paxos Stablecoin Conversion API
  phrasing_intents:
  - id: ListStablecoinConversions
    intent: List stablecoin conversions
    question: Which stablecoin conversions have I made?
  - id: CreateStablecoinConversion
    intent: Convert an asset to a stablecoin
    question: How do I exchange my crypto for a stablecoin?
  - id: GetStablecoinConversion
    intent: Get a stablecoin conversion
    question: What is the status of a stablecoin conversion?
  - id: CancelStablecoinConversion
    intent: Cancel a stablecoin conversion
    question: Can I cancel a stablecoin conversion before it settles?
  phrasing_ops: 4
  slug: paxos-stablecoin-conversion-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: A Statement summarizes all eligible stablecoin rewards for a given organization over a fixed time period. It aggregates earned reward types (e.g., custody, mint, acceptance) and records whether the st
  name: Paxos Statements API
  phrasing_intents:
  - id: ListStatements
    intent: List customer statements
    question: Which statements have been issued to a customer?
  phrasing_ops: 1
  slug: paxos-statements-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: All tax forms are associated to a single account_id. An account_id can have multiple tax forms associated with it. US 1099-B and 1099-Misc tax forms for the previous fiscal year will be available in F
  name: Paxos Tax Forms API
  phrasing_intents:
  - id: ListTaxFormRevisions
    intent: List all revisions of a tax form
    question: What versions of a tax form have been issued for one account and tax year?
  - id: ListTaxForms
    intent: List the most recent tax forms for several accounts
    question: How do I get the latest 1099 forms for a batch of accounts?
  phrasing_ops: 2
  slug: paxos-tax-forms-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: Each deposit to and withdrawal from a Paxos account is a Transfer. A Transfer is associated with a particular Profile, and increases or decreases the available balance of a single asset in that Profil
  name: Paxos Transfers API
  phrasing_intents:
  - id: ListTransfers
    intent: List transfers
    question: Which transfers have been made to a particular account?
  - id: GetTransfer
    intent: Get a transfer's status
    question: Has a particular transfer completed?
  phrasing_ops: 2
  slug: paxos-transfers-api
- baseURL: https://api.paxos.com/v2
  baseurl_source: declared
  description: The TravelRulePublic API from Paxos — 2 operation(s) for travelrulepublic.
  name: Paxos TravelRulePublic API
  phrasing_intents:
  - id: ListVasps
    intent: List VASPs
    question: Which VASPs are on Paxos's travel rule registry?
  - id: GetVasp
    intent: Get a VASP
    question: What details are on file for one VASP?
  phrasing_ops: 2
  slug: paxos-travelrulepublic-api
artifact_total: 96
asyncapis:
- description: ''
  name: Paxos Webhooks
  slug: paxos-webhooks
collections:
- collection_type: open
  name: Paxos Account Members API
  slug: open-paxos-account-members-api
- collection_type: open
  name: Paxos Account Members Accounts API
  slug: open-paxos-accounts-api
- collection_type: open
  name: Paxos Account Members Address Verification API
  slug: open-paxos-address-verification-api
- collection_type: open
  name: Paxos Account Members API Credentials API
  slug: open-paxos-api-credentials-api
- collection_type: open
  name: Paxos Account Members Claims API
  slug: open-paxos-claims-api
- collection_type: open
  name: Paxos Account Members Crypto Deposits API
  slug: open-paxos-crypto-deposits-api
- collection_type: open
  name: Paxos Account Members Crypto Withdrawals API
  slug: open-paxos-crypto-withdrawals-api
- collection_type: open
  name: Paxos Account Members Deposit Addresses API
  slug: open-paxos-deposit-addresses-api
- collection_type: open
  name: Paxos Account Members Events API
  slug: open-paxos-events-api
- collection_type: open
  name: Paxos Account Members ExchangePublic API
  slug: open-paxos-exchangepublic-api
- collection_type: open
  name: Paxos Account Members Fees API
  slug: open-paxos-fees-api
- collection_type: open
  name: Paxos Account Members Fiat Transfers API
  slug: open-paxos-fiat-transfers-api
- collection_type: open
  name: Paxos Account Members Identity API
  slug: open-paxos-identity-api
- collection_type: open
  name: Paxos Account Members Identity Controls API
  slug: open-paxos-identity-controls-api
- collection_type: open
  name: Paxos Account Members Identity Documents API
  slug: open-paxos-identity-documents-api
- collection_type: open
  name: Paxos Account Members Institution Members API
  slug: open-paxos-institution-members-api
- collection_type: open
  name: Paxos Account Members Internal Transfers API
  slug: open-paxos-internal-transfers-api
- collection_type: open
  name: Paxos Account Members Issuer Quotes API
  slug: open-paxos-issuer-quotes-api
- collection_type: open
  name: Paxos Account Members Limits API
  slug: open-paxos-limits-api
- collection_type: open
  name: Paxos Account Members Market Data API
  slug: open-paxos-market-data-api
- collection_type: open
  name: Paxos Account Members Monitoring Addresses API
  slug: open-paxos-monitoring-addresses-api
- collection_type: open
  name: Paxos Account Members Orchestration Rules API
  slug: open-paxos-orchestration-rules-api
- collection_type: open
  name: Paxos Account Members Orchestrations API
  slug: open-paxos-orchestrations-api
- collection_type: open
  name: Paxos Account Members Orders API
  slug: open-paxos-orders-api
- collection_type: open
  name: Paxos Account Members Paxos Transfers API
  slug: open-paxos-paxos-transfers-api
- collection_type: open
  name: Paxos Account Members Payments API
  slug: open-paxos-payments-api
- collection_type: open
  name: Paxos Account Members Payout Groups API
  slug: open-paxos-payout-groups-api
- collection_type: open
  name: Paxos Account Members Pricing API
  slug: open-paxos-pricing-api
- collection_type: open
  name: Paxos Account Members Profiles API
  slug: open-paxos-profiles-api
- collection_type: open
  name: Paxos Account Members Quote Executions API
  slug: open-paxos-quote-executions-api
- collection_type: open
  name: Paxos Account Members Quotes API
  slug: open-paxos-quotes-api
- collection_type: open
  name: Paxos Account Members Reward Addresses API
  slug: open-paxos-reward-addresses-api
- collection_type: open
  name: Paxos Account Members Rewards API
  slug: open-paxos-rewards-api
- collection_type: open
  name: Paxos Account Members Rewards Statements API
  slug: open-paxos-rewards-statements-api
- collection_type: open
  name: Paxos Account Members Sandbox Deposits API
  slug: open-paxos-sandbox-deposits-api
- collection_type: open
  name: Paxos Account Members Sandbox Fiat Transfers API
  slug: open-paxos-sandbox-fiat-transfers-api
- collection_type: open
  name: Paxos Account Members Sandbox Identity API
  slug: open-paxos-sandbox-identity-api
- collection_type: open
  name: Paxos Account Members Settlement API
  slug: open-paxos-settlement-api
- collection_type: open
  name: Paxos Account Members Stablecoin Conversion API
  slug: open-paxos-stablecoin-conversion-api
- collection_type: open
  name: Paxos Account Members Statements API
  slug: open-paxos-statements-api
- collection_type: open
  name: Paxos Account Members Tax Forms API
  slug: open-paxos-tax-forms-api
- collection_type: open
  name: Paxos Account Members Transfers API
  slug: open-paxos-transfers-api
- collection_type: open
  name: Paxos Account Members TravelRulePublic API
  slug: open-paxos-travelrulepublic-api
common:
- group: other
  href: https://artifacts.apis.io/paxos/capabilities/paxos-capability-edges.yml
  title: Paxos Business Capability Map
  type: CapabilityMap
  url: capabilities/paxos-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paxos.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paxos.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paxos.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paxos.com/guides/developer/account
- group: company
  title: ''
  type: Blog
  url: https://paxos.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.paxos.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paxosglobal
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.paxos.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paxos.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.paxos.com/changelog
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.paxos.com/changelog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paxos.com/terms-and-conditions/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paxos.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/paxos/authentication/paxos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paxos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paxos/scopes/paxos-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paxos-scopes.yml
- group: other
  href: https://artifacts.apis.io/paxos/well-known/paxos-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/paxos-openid-configuration.json
- group: agent
  href: https://artifacts.apis.io/paxos/well-known/paxos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paxos-well-known.yml
- group: agent
  href: https://artifacts.apis.io/paxos/mcp/paxos-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paxos-mcp.yml
- group: design
  href: https://artifacts.apis.io/paxos/conventions/paxos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paxos-conventions.yml
- group: design
  href: https://artifacts.apis.io/paxos/conventions/paxos-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paxos-conventions.yml
- group: design
  href: https://artifacts.apis.io/paxos/errors/paxos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paxos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paxos/lifecycle/paxos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paxos-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/paxos/sandbox/paxos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paxos-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paxos/data-model/paxos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paxos-data-model.yml
- group: design
  href: https://artifacts.apis.io/paxos/conformance/paxos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paxos-conformance.yml
- group: design
  href: https://artifacts.apis.io/paxos/asyncapi/paxos-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paxos-webhooks.yml
- group: other
  href: https://artifacts.apis.io/paxos/overlays/paxos-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paxos-v2-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/paxos/agentic-access/paxos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paxos-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paxos/security/paxos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paxos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/paxos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/paxos/changelog/paxos-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paxos-changelog.yml
- group: company
  title: ''
  type: Website
  url: https://paxos.com
- group: commercial
  href: https://artifacts.apis.io/paxos/terms/paxos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paxos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paxos/privacy/paxos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paxos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paxos/eligibility/paxos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paxos-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paxos/ai-preferences/paxos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paxos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paxos/data-license/paxos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paxos-data-license.yml
created: '2026-07-17'
description: Paxos is a regulated blockchain and stablecoin infrastructure company that lets enterprises move any asset, any time, through a single API. The Paxos v2 REST/FIX/WebSocket platform covers stablecoin issuance and 1:1 conversion (USDG, PYUSD, USDP, PAXG), crypto brokerage and order-book trading, held-rate quotes, custody, fiat and crypto transfers, identity/KYC and account onboarding, orchestration workflows, rewards, tax forms, and Travel Rule compliance. Authentication is OAuth 2.0 client credentials, errors are RFC 9457 problem+json, and a full sandbox with test tooling is provided. Paxos issues PayPal USD (PYUSD) and the Global Dollar (USDG).
image: https://framerusercontent.com/assets/vwdNglaGheOU0cQGcNuxFH2LUHQ.jpg
layout: provider
modified: '2026-09-16'
name: Paxos
nav: Providers
network: true
overview: 'Paxos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Account Members API, Accounts API, Address Verification API, and 40 more. Tagged areas include Company, Stablecoins, Cryptocurrency, Payments, and Crypto Brokerage.


  The Paxos catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Paxos'' developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, changelog, and 31 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Paxos API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: paxos-rules
scopes:
- name: Paxos Scopes
  scope_count: 66
  slug: paxos-scopes
  summary_line: 66 scopes · clientCredentials
score:
  band: developing
  composite: 49.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.22
      facet: regulatory
      mean: 19.5
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.91
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 57.7
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 49.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paxos/paxos-2026-08-07T191628.png
security:
- kind: authentication
  name: Paxos Authentication
  slug: paxos-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Paxos Domain Security
  slug: paxos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Buy crypto with a held-rate quote
  slug: paxos-buy-crypto-with-quote
  url: https://artifacts.apis.io/paxos/skills/paxos-buy-crypto-with-quote.md
- name: Convert to a stablecoin and withdraw on-chain
  slug: paxos-convert-and-withdraw-stablecoin
  url: https://artifacts.apis.io/paxos/skills/paxos-convert-and-withdraw-stablecoin.md
- name: Onboard an identity and open an account
  slug: paxos-onboard-identity-and-account
  url: https://artifacts.apis.io/paxos/skills/paxos-onboard-identity-and-account.md
- name: Place and manage an exchange order
  slug: paxos-trade-on-exchange
  url: https://artifacts.apis.io/paxos/skills/paxos-trade-on-exchange.md
slug: paxos
tags:
- Company
- Stablecoins
- Cryptocurrency
- Payments
- Crypto Brokerage
- Trading
- Custody
- Blockchain
- Financial Services
- Digital Assets
- Stablecoin Issuance
website: https://paxos.com
---
