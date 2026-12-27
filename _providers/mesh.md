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
  band: agent-ready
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
  score: 32.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The Assets API from Mesh — 2 operation(s) for assets.
  name: Mesh Assets API
  phrasing_intents:
  - id: getApiV1AssetsByAssetType
    intent: List available assets of a type
    question: What assets are available for a given asset type?
  - id: getApiV1AssetsEquityBySymbolPrice
    intent: Get the price of an equity symbol
    question: What is the current price of a stock symbol?
  phrasing_ops: 2
  slug: mesh-assets-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```ETrade``` ```Alpaca``` ```WeBull``` ```Stash``` ```InteractiveBrokers``` ```Public``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Bi'
  name: Mesh Balance API
  phrasing_intents:
  - id: postApiV1BalanceGet
    intent: Get real-time fiat balances
    question: What are my real-time fiat balances across connected accounts?
  - id: getApiV1BalancePortfolio
    intent: Get cached aggregated fiat portfolio
    question: What is my total fiat value across all connected accounts?
  phrasing_ops: 2
  slug: mesh-balance-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The BrokerAccountDetail API from Mesh — 1 operation(s) for brokeraccountdetail.
  name: Mesh BrokerAccountDetail API
  phrasing_intents:
  - id: postApiV1AccountVerify
    intent: Verify a connected account's identity
    question: How do I confirm the KYC details of a user's connected account?
  phrasing_ops: 1
  slug: mesh-brokeraccountdetail-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The recommended approach for account authentication. Front manages multiple authentication flows and handles all authentication steps such as MFA codes and OAuth redirect through our web and mobile SD
  name: Mesh Managed Account Authentication API
  phrasing_intents:
  - id: postApiV1Linktoken
    intent: Get a Link token for a user
    question: How do I get a short-lived token to start a Link session for a user?
  - id: postApiV1TokenRefresh
    intent: Refresh a connected institution's auth token
    question: How do I refresh the access token for a connected brokerage?
  - id: deleteApiV1Account
    intent: Disconnect and erase a connection
    question: How do I disconnect a user's brokerage connection and delete all its data?
  - id: getApiV1Status
    intent: Check the health of supported institutions
    question: Are the supported financial institutions up and running?
  - id: getApiV1Integrations
    intent: List supported integrations
    question: Which brokerage and bank integrations are available?
  - id: getApiV1Cataloglink
    intent: Get a personalized Link catalog link
    question: How do I send a user to the Link catalog with their transfers pre-filled?
  - id: postApiV1Cataloglink
    intent: Get a catalog link with transfer parameters
    question: Can I pre-fill a transfer amount and destination on a catalog link?
  phrasing_ops: 7
  slug: mesh-managed-account-authentication-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The Managed Transfers API from Mesh — 10 operation(s) for managed transfers.
  name: Mesh Managed Transfers API
  phrasing_intents:
  - id: getApiV1TransfersManagedNetworks
    intent: List networks and tokens for transfers
    question: Which networks and tokens can I transfer crypto to?
  - id: getApiV1TransfersManagedIntegrations
    intent: List integrations for transfers
    question: Which exchanges and wallets can I send crypto to?
  - id: getApiV1TransfersManagedTokens
    intent: List supported tokens
    question: What tokens can I transfer, and on which networks?
  - id: getApiV1TransfersManagedVerify
    intent: Check a transfer before authenticating
    question: Is my target address valid for a given network and token?
  - id: postApiV1TransfersManagedConfigure
    intent: List eligible transfer networks and tokens
    question: Which networks and tokens can I transfer from a connected account?
  - id: postApiV1TransfersManagedPreview
    intent: Preview a transfer and calculate fees
    question: How much will a transfer cost and how long will it take?
  - id: postApiV1TransfersManagedExecute
    intent: Commit a previewed transfer
    question: How do I actually send the crypto after previewing it?
  - id: postApiV1TransfersManagedAddressGet
    intent: Get a deposit address for an exchange
    question: How do I get a deposit address for a brokerage account?
  phrasing_ops: 13
  slug: mesh-managed-transfers-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```ETrade``` ```Alpaca``` ```WeBull``` ```Stash``` ```InteractiveBrokers``` ```Public``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Op'
  name: Mesh Portfolio API
  phrasing_intents:
  - id: postApiV1HoldingsGet
    intent: Get crypto holdings from a connected account
    question: What assets are in my connected crypto investment account?
  - id: postApiV1HoldingsValue
    intent: Get the value and performance of holdings
    question: What is the total value and performance of my holdings?
  - id: getApiV1HoldingsPortfolio
    intent: Get the user's aggregated portfolio
    question: What is my overall crypto portfolio value across all connected accounts?
  phrasing_ops: 3
  slug: mesh-portfolio-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: Not recommended approach. Using this approach, the API client is responsible for handling multiple authentication flows and supporting future updates and changes.
  name: Mesh Self Managed Account Authentication API
  phrasing_intents:
  - id: getApiV1AuthenticationSchemes
    intent: List authentication schemes for integrations
    question: Which authentication schemes are available for programmatically connecting a brokerage account?
  - id: postApiV1Authenticate
    intent: Authenticate a user's brokerage or exchange account
    question: How do I authenticate a user's brokerage account programmatically without the Web Catalog UI?
  - id: getApiV1AuthenticateByBrokerType
    intent: Get an OAuth link for an integration
    question: How do I get an OAuth link to connect a brokerage account for a user?
  phrasing_ops: 3
  slug: mesh-self-managed-account-authentication-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```ETrade``` ```Alpaca``` ```WeBull``` ```Stash``` ```InteractiveBrokers``` ```Public``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Bi'
  name: Mesh Transactions API
  phrasing_intents:
  - id: postApiV1TransactionsList
    intent: List executed and pending orders
    question: What trades have been executed and which are still pending on my account?
  - id: postApiV1TransactionsDetails
    intent: Get details of an executed order
    question: Has my executed order settled yet?
  - id: postApiV1TransactionsFeatureList
    intent: List supported order features for an institution
    question: Which order types and time-in-force values does my brokerage support?
  - id: postApiV1TransactionsPreviewBySide
    intent: Preview an order before executing it
    question: Will I have enough balance to buy this amount at my chosen price?
  - id: postApiV1TransactionsBySide
    intent: Execute a buy or sell order
    question: How do I actually place a buy or sell order through the institution?
  - id: postApiV1TransactionsCancel
    intent: Cancel a pending order
    question: How do I cancel an order that is still in progress?
  - id: postApiV1TransactionsSymbolinfo
    intent: Check trading allowance for a symbol
    question: Can I trade this symbol fractionally on my brokerage?
  phrasing_ops: 7
  slug: mesh-transactions-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: '### Supported integrations: ```Robinhood``` ```Coinbase``` ```Kraken``` ```CoinbasePro``` ```CryptoCom``` ```Binance``` ```Gemini``` ```OkCoin``` ```KuCoin``` ```BinanceInternational``` ```Bitstamp```'
  name: Mesh Transfers API
  phrasing_intents:
  - id: postApiV1TransfersAddressGet
    intent: Get a deposit address for an exchange
    question: How do I get a deposit address for a supported exchange?
  - id: postApiV1TransfersList
    intent: List transfer history from an exchange
    question: What withdrawals and deposits have I made from an exchange?
  - id: postApiV1TransfersDetails
    intent: Get details of one exchange transfer
    question: How do I look up a single withdrawal or deposit on an exchange?
  - id: postApiV1Transfers
    intent: Send a cryptocurrency transfer (legacy)
    question: How do I send a cryptocurrency transfer through the older transfers endpoint?
  - id: postApiV1TransfersSymbolDetails
    intent: Get deposit or withdrawal details for an asset
    question: Which blockchain deposit address does Coinbase support for USDT?
  phrasing_ops: 5
  slug: mesh-transfers-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The BlockchainQuery API from Mesh — 4 operation(s) for blockchainquery.
  name: Mesh Blockchain Query API
  phrasing_intents:
  - id: postApiV1CatalogSolanaGetLatestBlockhash
    intent: Get the latest Solana blockhash
    question: What is the most recent blockhash on Solana?
  - id: postApiV1CatalogSolanaGetTokenProgram
    intent: Get a token program address on Solana
    question: Where is the program address for a token on Solana?
  - id: postApiV1CatalogSolanaIsTokenAddressCreated
    intent: Check if a token address exists on Solana
    question: Has a token address been created on Solana yet?
  - id: postApiV1CatalogTonGetTokenInfo
    intent: Get token information on TON
    question: What is the name and symbol of a token on TON?
  phrasing_ops: 4
  slug: mesh-blockchainquery-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The CatalogGasSponsorship API from Mesh — 3 operation(s) for cataloggassponsorship.
  name: Mesh Catalog Gas Sponsorship API
  phrasing_intents:
  - id: postApiV1SponsorshipBuild
    intent: Build a sponsored transaction for the client to sign
    question: How does a client sign a transaction that a sponsor will pay for?
  - id: postApiV1SponsorshipSubmit
    intent: Submit a client-signed sponsored transaction
    question: How do I broadcast a transaction the client already signed for a sponsor?
  - id: getApiV1SponsorshipByTrackingId
    intent: Check a sponsored transaction's status
    question: Has my sponsored transaction been broadcast yet?
  phrasing_ops: 3
  slug: mesh-cataloggassponsorship-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The CatalogSubscription API from Mesh — 5 operation(s) for catalogsubscription.
  name: Mesh Catalog Subscription API
  phrasing_intents:
  - id: postApiV1SubscriptionBuildSubscribe
    intent: Build a subscription create transaction
    question: How do I build the unsigned transaction to start a recurring delegation?
  - id: postApiV1SubscriptionRegisterSubscribe
    intent: Record a subscription create transaction
    question: How do I confirm a subscription was created on-chain?
  - id: postApiV1SubscriptionBuildUnsubscribe
    intent: Build a subscription revoke transaction
    question: How do I build the unsigned transaction to cancel a recurring delegation?
  - id: postApiV1SubscriptionRegisterUnsubscribe
    intent: Record a subscription revoke transaction
    question: How do I confirm a subscription was cancelled on-chain?
  - id: getApiV1SubscriptionGet
    intent: List recurring delegations on a wallet
    question: Which recurring delegations are set up on my wallet?
  phrasing_ops: 5
  slug: mesh-catalogsubscription-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: Mesh's cross-chain bridging engine as a pure API, with no Mesh-hosted UI or SDK. Discover bridged routes, quote a pay-in amount and generate a single-use deposit address that bridges funds to the dest
  name: Mesh Headless Bridging API
  phrasing_intents:
  - id: postApiV1BridgingRoutesDeposit
    intent: Find pay-in bridging routes
    question: Which bridging routes can I use to send funds to a destination chain?
  - id: postApiV1BridgingRoutesWithdrawal
    intent: Find payout bridging routes
    question: What payout routes exist for a fixed omnibus source?
  - id: postApiV1BridgingAddress
    intent: Create a bridging deposit address
    question: How do I get a deposit address for a bridging transfer?
  - id: postApiV1BridgingQuote
    intent: Get a bridging quote
    question: What will I get on the destination chain for a bridging amount?
  phrasing_ops: 4
  slug: mesh-headless-bridging-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The Integrations account information API from Mesh — 1 operation(s) for integrations account information.
  name: Mesh Integrations account information API
  phrasing_intents:
  - id: postApiV1ExchangeVerify
    intent: Get basic profile data for an exchange account
    question: What basic profile data does Mesh return for an exchange account?
  phrasing_ops: 1
  slug: mesh-integrations-account-information-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The RampKyc API from Mesh — 1 operation(s) for rampkyc.
  name: Mesh Ramp Kyc API
  phrasing_intents:
  - id: postApiV1OnrampSessionsBySessionIdInitiateKyc
    intent: Start KYC for an onboarding session
    question: How do I kick off identity verification for a user's onboarding session?
  phrasing_ops: 1
  slug: mesh-rampkyc-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The RampPayment API from Mesh — 3 operation(s) for ramppayment.
  name: Mesh Ramp Payment API
  phrasing_intents:
  - id: postApiV1OnrampSessionsBySessionIdInitiatePayment
    intent: Start an on-ramp payment from a session
    question: How do I kick off a payment from an on-ramp session?
  - id: getApiV1OnrampQuote
    intent: Get an on-ramp quote
    question: What will an on-ramp purchase cost me in my country?
  - id: postApiV1OnrampSessionsBySessionIdRefreshPaymentStatus
    intent: Refresh an on-ramp payment status
    question: Has my on-ramp payment gone through yet?
  phrasing_ops: 3
  slug: mesh-ramppayment-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The RampSession API from Mesh — 2 operation(s) for rampsession.
  name: Mesh Ramp Session API
  phrasing_intents:
  - id: postApiV1OnrampSession
    intent: Start a crypto buy session
    question: How do I let a user buy crypto through a ramp session?
  - id: getApiV1OnrampSessionBySessionId
    intent: Get a ramp session
    question: What is the status of a ramp session I started?
  phrasing_ops: 2
  slug: mesh-rampsession-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  description: The TokenNetworkPairs API from Mesh — 1 operation(s) for tokennetworkpairs.
  name: Mesh Token Network Pairs API
  phrasing_intents:
  - id: getApiV1TokenNetworkPairs
    intent: List token-network pairs for transfers
    question: Which tokens can I transfer on which blockchains?
  phrasing_ops: 1
  slug: mesh-tokennetworkpairs-api
- baseURL: https://integration-api.meshconnect.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Wallets API from Mesh — 2 operation(s) for wallets.
  name: Mesh Wallets API
  phrasing_intents:
  - id: getApiV1WalletsVerify
    intent: Get verified wallet addresses
    question: Which wallet addresses have been verified for a user?
  - id: getApiV1WalletsWalletsV2Json
    intent: List TON Connect compatible wallets
    question: Which wallets are compatible with TON Connect?
  phrasing_ops: 2
  slug: mesh-wallets-api
artifact_total: 36
asyncapis:
- description: ''
  name: Mesh Transfers Webhooks
  slug: mesh-transfers-webhooks
collections:
- collection_type: open
  name: Mesh Connect Integration Assets API
  slug: open-mesh-assets-api
- collection_type: open
  name: Mesh Connect Integration Assets Balance API
  slug: open-mesh-balance-api
- collection_type: open
  name: Mesh Connect Integration Assets BrokerAccountDetail API
  slug: open-mesh-brokeraccountdetail-api
- collection_type: open
  name: Mesh Connect Integration Assets Managed Account Authentication API
  slug: open-mesh-managed-account-authentication-api
- collection_type: open
  name: Mesh Connect Integration Assets Managed Transfers API
  slug: open-mesh-managed-transfers-api
- collection_type: open
  name: Mesh Connect Integration Assets Portfolio API
  slug: open-mesh-portfolio-api
- collection_type: open
  name: Mesh Connect Integration Assets Self Managed Account Authentication API
  slug: open-mesh-self-managed-account-authentication-api
- collection_type: open
  name: Mesh Connect Integration Assets Transactions API
  slug: open-mesh-transactions-api
- collection_type: open
  name: Mesh Connect Integration Assets Transfers API
  slug: open-mesh-transfers-api
common:
- group: company
  title: ''
  type: Website
  url: https://meshconnect.com
- group: other
  href: https://artifacts.apis.io/mesh/capabilities/mesh-capability-edges.yml
  title: Mesh Business Capability Map
  type: CapabilityMap
  url: capabilities/mesh-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mesh/overlays/mesh-integration-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mesh-integration-api-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.meshconnect.com/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meshconnect.com/overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meshconnect.com/api-reference/managed-transfers/get-integrations
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meshconnect.com/build/15min-quickstart
- group: start
  title: ''
  type: Login
  url: https://dashboard.meshconnect.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.meshpay.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FrontFin
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meshconnect.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.meshpay.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.meshpay.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.meshpay.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.meshpay.com/security
- group: auth
  href: https://artifacts.apis.io/mesh/authentication/mesh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mesh-authentication.yml
- group: design
  href: https://artifacts.apis.io/mesh/conventions/mesh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mesh-conventions.yml
- group: design
  href: https://artifacts.apis.io/mesh/errors/mesh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mesh-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mesh/lifecycle/mesh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mesh-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mesh/changelog/mesh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mesh-changelog.yml
- group: design
  href: https://artifacts.apis.io/mesh/conformance/mesh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mesh-conformance.yml
- group: design
  href: https://artifacts.apis.io/mesh/data-model/mesh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mesh-data-model.yml
- group: start
  href: https://artifacts.apis.io/mesh/sandbox/mesh-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mesh-sandbox.yml
- group: design
  href: https://artifacts.apis.io/mesh/asyncapi/mesh-transfers-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mesh-transfers-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mesh/mcp/mesh-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mesh-mcp.yml
- group: build
  href: https://artifacts.apis.io/mesh/packages/mesh-packages.yml
  title: ''
  type: Packages
  url: packages/mesh-packages.yml
- group: build
  href: https://artifacts.apis.io/mesh/packages/mesh-packages.yml
  title: ''
  type: SDKs
  url: packages/mesh-packages.yml
- group: design
  href: https://artifacts.apis.io/mesh/components/mesh-components.yml
  title: ''
  type: Components
  url: components/mesh-components.yml
- group: agent
  href: https://artifacts.apis.io/mesh/llms/mesh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mesh-llms.txt
- group: agent
  href: https://artifacts.apis.io/mesh/well-known/mesh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mesh-well-known.yml
- group: auth
  href: https://artifacts.apis.io/mesh/security/mesh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mesh-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mesh/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/mesh/terms/mesh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mesh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mesh/privacy/mesh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mesh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mesh/compliance/mesh-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mesh-compliance.yml
- group: other
  href: https://artifacts.apis.io/mesh/eligibility/mesh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mesh-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mesh/ai-preferences/mesh-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mesh-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mesh/data-license/mesh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mesh-data-license.yml
created: '2026-07-17'
description: Mesh is the first global crypto payments network, connecting hundreds of exchanges, wallets, and financial platforms into a single, unified infrastructure layer so businesses can let users pay, get paid, deposit, and transfer digital assets from any wallet on any chain. The Mesh Connect Integration API lets developers programmatically generate Link tokens for Mesh's hosted connection UX, initiate managed crypto transfers (deposit, payment, onramp, withdrawal), read holdings, balances, and transaction history across connected exchange and self-custody accounts, verify wallet ownership, and receive HMAC-signed transfer-status webhooks. Mesh handles credential validation, MFA, OAuth, and per-integration error handling on the developer's behalf. Formerly Front Finance. SOC 2 Type II certified. Backed by Anthemis and General Catalyst.
image: https://cdn.prod.website-files.com/656cc624086b77872a31a084/68d8116f8f0a10f661523cea_Favicon_new.png
layout: provider
modified: '2026-09-16'
name: Mesh
nav: Providers
network: true
overview: 'Mesh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Assets API, Balance API, BrokerAccountDetail API, and 16 more. Tagged areas include Company, Cryptocurrency, Payments, Digital Assets, and Financial Services.


  The Mesh catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Mesh''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, changelog, sandbox, and 31 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Mesh API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 6
  slug: mesh-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.95
      facet: regulatory
      mean: 19.5
      score: 25.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.12
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.1
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 68.4
      total: 19
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mesh/mesh-2026-08-07T172618.png
security:
- kind: authentication
  name: Mesh Authentication
  slug: mesh-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Mesh Domain Security
  slug: mesh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mesh Trust Center
  slug: mesh-trust-center
  summary_line: SOC 2 Type II
skill_count: 3
skills:
- name: Connect an account and take a crypto deposit
  slug: mesh-connect-and-deposit
  url: https://artifacts.apis.io/mesh/skills/mesh-connect-and-deposit.md
- name: Quote, preview, and execute a managed transfer
  slug: mesh-managed-transfer
  url: https://artifacts.apis.io/mesh/skills/mesh-managed-transfer.md
- name: Read a connected account's holdings and balances
  slug: mesh-read-holdings-and-balances
  url: https://artifacts.apis.io/mesh/skills/mesh-read-holdings-and-balances.md
slug: mesh
tags:
- Company
- Cryptocurrency
- Payments
- Digital Assets
- Financial Services
- Wallets
- Exchange
- Transfers
- Stablecoins
- Embedded Finance
- Fintech
- On-Ramp
- Blockchain
website: https://meshconnect.com
---
