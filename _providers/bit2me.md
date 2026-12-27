---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 48
  human_in_the_loop: 0
  name: Bit2Me Agentic Access
  operation_count: 114
  slug: bit2me-agentic-access
  summary_line: 114 operations · 48 acting
api_count: 2
apis:
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Account API from Bit2Me — 8 operation(s) for account.
  name: Bit2Me Account API
  phrasing_intents:
  - id: deleteV1Account
    intent: Delete my account
    question: How do I permanently delete my Bit2Me account?
  - id: deleteV1AccountAddress
    intent: Remove an address
    question: How do I delete an address from my account?
  - id: putV1AccountAddress
    intent: Update an existing address
    question: How do I change the city on an address I already have?
  - id: getV1AccountDepositEstimation
    intent: List deposit estimation ranges
    question: What deposit ranges can I choose during onboarding?
  - id: getV1AccountSubaccount
    intent: List subaccounts
    question: Which subaccounts are linked to my main account?
  - id: postV1AccountSubaccount
    intent: Create a subaccount
    question: How do I create a subaccount for a family member?
  - id: putV1AccountUpdate
    intent: Update my account details
    question: How do I mark my onboarding as complete?
  - id: putV1AccountUsersPersonIdentity
    intent: Update my identity document
    question: How do I upload my passport or ID number?
  phrasing_ops: 10
  slug: bit2me-account-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Account Deprecated Methods API from Bit2Me — 5 operation(s) for account deprecated methods.
  name: Bit2Me Account Deprecated Methods API
  phrasing_intents:
  - id: getV1AccountEmploymentStatus
    intent: Get the user's employment status (deprecated)
    question: Is the old v1 employment status endpoint still supported?
  - id: getV1AccountFundsOrigin
    intent: Get the user's funds origin (deprecated)
    question: Is the v1 funds origin endpoint deprecated?
  - id: getV1AccountProfessions
    intent: List the user's professions (deprecated)
    question: Is the v1 professions endpoint deprecated?
  - id: getV1AccountPurposes
    intent: List the user's account purposes (deprecated)
    question: Is the v1 account purposes endpoint deprecated?
  - id: getV2AccountAddress
    intent: Get the user's address (deprecated)
    question: Is the v2 address endpoint deprecated?
  phrasing_ops: 5
  slug: bit2me-account-deprecated-methods-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Auth API from Bit2Me — 5 operation(s) for auth.
  name: Bit2Me Auth API
  phrasing_intents:
  - id: postV1AccountSettingsSfa
    intent: Start 2FA setup for the main account
    question: How do I get the QR code and secret to set up 2FA on my main account?
  - id: putV1AccountSettingsSfa
    intent: Complete 2FA setup for the main account
    question: How do I finish setting up Google Authenticator for my main account?
  - id: postV1AccountSubaccountSfa
    intent: Start 2FA setup for a subaccount
    question: How do I get the TOTP secret and QR code for a subaccount?
  - id: putV1AccountSubaccountSfa
    intent: Complete 2FA setup for a subaccount
    question: How do I finish enabling 2FA for a subaccount?
  - id: postV1SigninApikey
    intent: Sign in with an API key
    question: How do I get a JWT access token using my API key?
  - id: postV1SigninEmbed
    intent: Sign in with an embed access token
    question: How do I sign in a user with an embed token?
  - id: getV3SigninSfa
    intent: Check and start two-factor verification
    question: Which 2FA methods are enabled on my account and how do I start verification?
  phrasing_ops: 7
  slug: bit2me-auth-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Blockchain Manager API from Bit2Me — 7 operation(s) for blockchain manager.
  name: Bit2Me Blockchain Manager API
  phrasing_intents:
  - id: getV1BlockchainManagerAddress
    intent: List deposit addresses for a pocket
    question: Which deposit addresses has my wallet pocket received on a given network?
  - id: postV1BlockchainManagerAddress
    intent: Generate a deposit address for a pocket
    question: How do I get a new deposit address for a pocket on a network?
  - id: getV1BlockchainManagerAddressBook
    intent: List my registered withdrawal addresses
    question: What external addresses have I registered for withdrawals?
  - id: postV1BlockchainManagerAddressBook
    intent: Register an external withdrawal address
    question: How do I register an external wallet address for withdrawals?
  - id: getV1BlockchainManagerAddressBookByAddressId
    intent: Get an address book entry
    question: What are the details of one registered withdrawal address?
  - id: postV1BlockchainManagerOrderWithdrawalDraft
    intent: Create a withdrawal draft
    question: How do I draft a withdrawal before submitting it?
  - id: postV1BlockchainManagerOrderWithdrawalDraftAccept
    intent: Accept a withdrawal draft
    question: How do I confirm and submit a withdrawal draft?
  - id: postV1BlockchainManagerTravelRuleOrderByOrderId
    intent: Submit travel rule info (deprecated v1)
    question: How do I submit counterparty details for a transaction on the deprecated v1 path?
  phrasing_ops: 9
  slug: bit2me-blockchain-manager-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Brokerage API from Bit2Me — 4 operation(s) for brokerage.
  name: Bit2Me Brokerage API
  phrasing_intents:
  - id: postV1BrokerageDraft
    intent: Quote and draft a buy or sell
    question: Can I get a price for a buy or sell before committing?
  - id: postV1BrokerageDraftApprove
    intent: Approve a draft brokerage order
    question: How do I turn a brokerage draft into a real order?
  - id: getV1BrokerageOrderSettingByKey
    intent: Get a brokerage order setting
    question: What is the maximum slippage allowed on trades?
  - id: getV1BrokerageOrderByOrderId
    intent: Get a brokerage order
    question: Has my trade gone through?
  phrasing_ops: 4
  slug: bit2me-brokerage-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Compliance API from Bit2Me — 3 operation(s) for compliance.
  name: Bit2Me Compliance API
  phrasing_intents:
  - id: postV1ComplianceAddressBookByAddressBookIdConfirm
    intent: Confirm an address book entry
    question: How do I confirm a destination address in my address book without an email token?
  - id: getV1ComplianceBlockchainAddressConfirmationWalletMovementByWalletMovementId
    intent: Check a wallet movement's address confirmation
    question: Has the destination address for a wallet movement been verified?
  - id: postV1ComplianceBlockchainAddressConfirmationWalletMovementByWalletMovementIdConfirm
    intent: Confirm a wallet movement's destination address
    question: How do I confirm a crypto address linked to a wallet movement?
  phrasing_ops: 3
  slug: bit2me-compliance-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Currency API from Bit2Me — 9 operation(s) for currency.
  name: Bit2Me Currency API
  phrasing_intents:
  - id: getV1CurrencyCatalog
    intent: List supported currency symbols
    question: Which fiat and crypto symbols does the currency service support?
  - id: getV1CurrencyConvert
    intent: Convert amounts using historical rates (deprecated)
    question: Can I still convert amounts from one currency to another at historical rates?
  - id: getV1CurrencyOhlcaBySymbol
    intent: Get OHLC and average price for an asset
    question: What were the open, high, low and close prices of BTC over the last 24 hours?
  - id: getV1CurrencyPrices
    intent: Get current crypto prices by interval
    question: What is the current price of every crypto asset in USD?
  - id: getV1CurrencyRate
    intent: Get USD exchange rates for all currencies
    question: What is the current exchange rate of every supported fiat and crypto against the US dollar?
  - id: getV2CurrencyAssets
    intent: List all known assets
    question: Which fiat and crypto assets does the platform know about?
  - id: getV2CurrencyAssetsBySymbol
    intent: Get metadata for one asset
    question: What is the metadata for a single asset, such as its name and decimals?
  - id: getV3CurrencyChart
    intent: Get a historic price chart for a currency pair
    question: Can I get a time series of base and quote rates against USD for a currency pair?
  phrasing_ops: 9
  slug: bit2me-currency-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Earn API from Bit2Me — 11 operation(s) for earn.
  name: Bit2Me Earn API
  phrasing_intents:
  - id: postV1EarnMovements
    intent: Deposit or withdraw from Earn
    question: How do I move money into or out of my Earn wallet?
  - id: getV1EarnMovementsByTypeSummary
    intent: Summarize Earn movements by type
    question: How much have I deposited or withdrawn in Earn across currencies?
  - id: getV1EarnSummary
    intent: Get my Earn balance and rewards summary
    question: What are my total Earn balances and rewards?
  - id: getV1EarnWalletsRewardsConfig
    intent: Get reward settings for all Earn wallets
    question: Which reward currencies do my Earn wallets pay out in?
  - id: getV1EarnWalletsByWalletId
    intent: Get one Earn wallet
    question: What is the balance of a specific Earn wallet?
  - id: getV1EarnWalletsByWalletIdMovements
    intent: List movements for an Earn wallet
    question: What deposits and withdrawals have happened in one Earn wallet?
  - id: getV1EarnWalletsByWalletIdRewardsConfig
    intent: Get reward settings for one Earn wallet
    question: Which reward currency is one Earn wallet set to?
  - id: patchV1EarnWalletsByWalletIdRewardsConfig
    intent: Change the reward currency of an Earn wallet
    question: How do I get my Earn rewards paid out in a different currency?
  phrasing_ops: 12
  slug: bit2me-earn-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Loan API from Bit2Me — 8 operation(s) for loan.
  name: Bit2Me Loan API
  phrasing_intents:
  - id: getV1LoanLtv
    intent: Preview the guarantee needed for a 50% LTV loan
    question: How much guarantee do I need to open a loan at 50% loan-to-value?
  - id: getV1LoanMovements
    intent: List a user's loan order movements
    question: What movements have happened on my loan orders?
  - id: getV1LoanOrders
    intent: List a user's loan orders
    question: Which of my loans are still active?
  - id: postV1LoanOrders
    intent: Request a new loan
    question: How do I request a new loan with my wallet as collateral?
  - id: getV1LoanOrdersByOrderId
    intent: Get one loan order
    question: What is the current balance and interest state of one loan?
  - id: postV1LoanOrdersByOrderIdGuaranteeIncrease
    intent: Add collateral to an active loan
    question: How do I lower my liquidation price by adding more collateral?
  - id: postV1LoanOrdersByOrderIdPayback
    intent: Pay back part or all of a loan
    question: How do I repay a portion of my active loan?
  - id: postV1LoanPreContract
    intent: Preview a loan contract
    question: Can I read the loan contract before requesting a loan?
  phrasing_ops: 9
  slug: bit2me-loan-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Misc API from Bit2Me — 1 operation(s) for misc.
  name: Bit2Me Misc API
  phrasing_intents:
  - id: getV1MiscCountryByCountryISOCodeRegion
    intent: List a country's first-level regions
    question: What states or autonomous communities make up a country?
  phrasing_ops: 1
  slug: bit2me-misc-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Pay API from Bit2Me — 5 operation(s) for pay.
  name: Bit2Me Pay API
  phrasing_intents:
  - id: getV1SocialPayOrder
    intent: List social payment orders
    question: Which social payment orders have I sent or received?
  - id: postV1SocialPayOrder
    intent: Send a social payment (legacy)
    question: How do I send money to someone by email or phone with the legacy social pay endpoint?
  - id: postV1SocialPayOrderClaim
    intent: Claim pending social pay orders (legacy)
    question: How do I claim social pay orders that are waiting for me?
  - id: postV2SocialPayOrder
    intent: Send a social payment (SCA)
    question: How do I send a social payment with 2FA via the SCA endpoint?
  - id: postV2SocialPayOrderClaim
    intent: Claim social pay orders (SCA)
    question: How do I claim social payments I've received with the SCA endpoint?
  - id: postV3SocialPayOrder
    intent: Send a social payment with two-step verification
    question: How do I send a social payment that requires two-step verification?
  phrasing_ops: 6
  slug: bit2me-pay-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Teller API from Bit2Me — 6 operation(s) for teller.
  name: Bit2Me Teller API
  phrasing_intents:
  - id: getV1TellerIbanValidate
    intent: Validate an IBAN (legacy GET)
    question: Is there an older GET endpoint for validating IBANs?
  - id: postV1TellerIbanValidate
    intent: Validate an IBAN
    question: How do I check that an IBAN is well formed and has correct check digits?
  - id: postV1TellerOrder
    intent: Execute a Teller order
    question: How do I charge a customer's payment method for an order?
  - id: postV1TellerOrderCancel
    intent: Cancel a Teller order
    question: How do I cancel a card payment that is waiting for user confirmation?
  - id: postV1TellerOrderProforma
    intent: Create a Teller order proforma
    question: How do I price an order with fees and discounts before charging?
  - id: getV1TellerOrderStatus
    intent: Get a Teller order's status
    question: What is the current status of my Teller order?
  - id: getV1TellerPocketReference
    intent: Get a pocket's bank deposit reference
    question: Which bank account reference should I use to deposit into a pocket?
  phrasing_ops: 7
  slug: bit2me-teller-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Trading API from Bit2Me — 15 operation(s) for trading.
  name: Bit2Me Trading API
  phrasing_intents:
  - id: getV1TradingCandle
    intent: Get OHLCV candles for a market
    question: Can I get hourly candles for BTC/USD over a date range?
  - id: getV1TradingMarketConfig
    intent: List trading market configurations
    question: What are the minimum order value and price precision for BTC/USD?
  - id: getV1TradingMovement
    intent: List trading wallet movements
    question: Where did my trading funds come from or go to?
  - id: getV1TradingOrder
    intent: List my spot trading orders
    question: What spot orders have I placed on BTC/USD?
  - id: postV1TradingOrder
    intent: Place a spot trading order
    question: How do I buy BTC at a limit price on BTC/USD?
  - id: deleteV1TradingOrderById
    intent: Cancel a trading order
    question: How do I cancel an order that hasn't filled yet?
  - id: getV1TradingOrderById
    intent: Get one of my trading orders
    question: What is the status of a specific order I placed?
  - id: getV1TradingOrderByIdTrades
    intent: List fills for an order
    question: Which trades filled my order?
  phrasing_ops: 17
  slug: bit2me-trading-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Verifier API from Bit2Me — 2 operation(s) for verifier.
  name: Bit2Me Verifier API
  phrasing_intents:
  - id: getV1AccountVerifyIdentity
    intent: Check my identity verification status
    question: Is my ID verification complete?
  - id: getV1VerifierSubaccountFile
    intent: Download a subaccount's ID file
    question: Can I download the selfie or ID image for a subaccount?
  phrasing_ops: 2
  slug: bit2me-verifier-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Verifier Deprecated Methods API from Bit2Me — 2 operation(s) for verifier deprecated methods.
  name: Bit2Me Verifier Deprecated Methods API
  phrasing_intents:
  - id: getV1AccountVerifyIdentityVerificationRetry
    intent: Retry the identity verification (deprecated)
    question: Is there a deprecated way to retry my identity verification?
  - id: postV3AccountVerifyIdentityInit
    intent: Start identity verification (deprecated)
    question: Is there a deprecated way to start identity verification?
  phrasing_ops: 2
  slug: bit2me-verifier-deprecated-methods-api
- baseURL: https://gateway.bit2me.com
  baseurl_source: declared
  description: The Wallet API from Bit2Me — 8 operation(s) for wallet.
  name: Bit2Me Wallet API
  phrasing_intents:
  - id: deleteV1WalletPocket
    intent: Delete a wallet pocket
    question: How do I close a pocket?
  - id: getV1WalletPocket
    intent: List or get wallet pockets
    question: Which pockets does my wallet hold?
  - id: postV1WalletPocket
    intent: Create a wallet pocket
    question: How do I open a new pocket for an asset?
  - id: getV1WalletSettingsAssets
    intent: List allowed wallet operations per asset
    question: Which operations can I do with each asset?
  - id: postV1WalletTransaction
    intent: Execute a wallet proforma
    question: How do I execute a proforma quote?
  - id: postV1WalletTransactionProforma
    intent: Quote a wallet operation
    question: How much will a transfer cost before I send it?
  - id: getV1WalletTransactionById
    intent: Get a wallet transaction
    question: What are the fees and rate of a specific transaction?
  - id: putV1WalletTransactionById
    intent: Set a note on a wallet transaction
    question: How do I add a note to a transaction?
  phrasing_ops: 11
  slug: bit2me-wallet-api
artifact_total: 32
asyncapis:
- description: ''
  name: Bit2Me Webhooks
  slug: bit2me-webhooks
common:
- group: design
  href: https://artifacts.apis.io/bit2me/json-ld/bit2me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bit2me-context.jsonld
- group: agent
  href: https://artifacts.apis.io/bit2me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bit2me/asyncapi/bit2me-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/bit2me-webhooks.yml
- group: design
  href: https://artifacts.apis.io/bit2me/data-model/bit2me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bit2me-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bit2me/well-known/bit2me-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bit2me-status-security.txt
- group: other
  href: https://artifacts.apis.io/bit2me/capabilities/bit2me-capability-edges.yml
  title: Bit2Me Business Capability Map
  type: CapabilityMap
  url: capabilities/bit2me-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bit2me/agentic-access/bit2me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bit2me-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bit2me/rate-limits/bit2me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bit2me-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/bit2me/rules/bit2me-rules.yml
  title: ''
  type: Spectral
  url: rules/bit2me-rules.yml
- group: design
  href: https://artifacts.apis.io/bit2me/vocabulary/bit2me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bit2me-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/bit2me/changelog/bit2me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bit2me-changelog.yml
- group: design
  href: https://artifacts.apis.io/bit2me/conventions/bit2me-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/bit2me-conventions.yml
- group: design
  href: https://artifacts.apis.io/bit2me/conventions/bit2me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bit2me-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://bit2me.safebase.us/
- group: auth
  href: https://artifacts.apis.io/bit2me/authentication/bit2me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bit2me-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bit2me/scopes/bit2me-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bit2me-scopes.yml
- group: design
  href: https://artifacts.apis.io/bit2me/lifecycle/bit2me-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bit2me-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bit2me/errors/bit2me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bit2me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bit2me/conformance/bit2me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bit2me-conformance.yml
- group: other
  href: https://artifacts.apis.io/bit2me/overlays/bit2me-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bit2me-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/bit2me/llms/bit2me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bit2me-llms.txt
- group: agent
  href: https://artifacts.apis.io/bit2me/well-known/bit2me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bit2me-well-known.yml
- group: other
  href: https://artifacts.apis.io/bit2me/hosts/bit2me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bit2me-hosts.yml
- group: other
  href: https://artifacts.apis.io/bit2me/vendors/bit2me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bit2me-vendors.yml
- group: build
  href: https://artifacts.apis.io/bit2me/packages/bit2me-packages.yml
  title: ''
  type: SDKs
  url: packages/bit2me-packages.yml
- group: build
  href: https://artifacts.apis.io/bit2me/packages/bit2me-packages.yml
  title: ''
  type: Packages
  url: packages/bit2me-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bit2me.com
- group: auth
  title: ''
  type: Security
  url: https://bit2me.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://bit2me.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.bit2me.com/docs/wallet/changelog
- group: auth
  href: https://artifacts.apis.io/bit2me/security/bit2me-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bit2me-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bit2me/security/bit2me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bit2me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bit2me.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.bit2me.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.bit2me.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.bit2me.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.bit2me.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://support.bit2me.com
- group: company
  title: ''
  type: Blog
  url: https://blog.bit2me.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bit2me
- group: start
  title: ''
  type: SignUp
  url: https://app.bit2me.com/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.bit2me.com/en/support/solutions/articles/35000292850-general-terms-and-conditions-for-bit2me-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.bit2me.com/en/support/solutions/articles/35000291559-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/bit2me/terms/bit2me-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bit2me-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bit2me/privacy/bit2me-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bit2me-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bit2me/compliance/bit2me-compliance.yml
  title: ''
  type: Attestations
  url: compliance/bit2me-compliance.yml
- group: other
  href: https://artifacts.apis.io/bit2me/eligibility/bit2me-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bit2me-eligibility.yml
created: '2026-10-28'
description: Bit2Me is a Spanish fintech founded in 2014 that offers a comprehensive cryptocurrency platform, including a regulated exchange, wallet services, merchant payments, and a public RESTful API for developers. The company provides tools for buying, selling, earning, and managing crypto assets, supports MiCA licensing, and serves individuals, businesses, and institutions across Europe. Its API enables access to wallets, trading, payments, custody, and compliance features, documented at https://api.bit2me.com/docs.
image: https://bit2me.com/assets/img/header/brand/bit2me-logo-light.svg
json_schemas:
- name: GetV1CurrencyRateResponse
  property_count: 2
  slug: bit2me-get-v1-currency-rate-response
- name: GetV1WalletPocketResponse
  property_count: 4
  slug: bit2me-get-v1-wallet-pocket-response
- name: GetV1WalletTransactionIdResponse
  property_count: 10
  slug: bit2me-get-v1-wallet-transaction-id-response
- name: PostV1WalletTransactionProformaRequest
  property_count: 4
  slug: bit2me-post-v1-wallet-transaction-proforma-request
- name: PostV1WalletTransactionResponse
  property_count: 6
  slug: bit2me-post-v1-wallet-transaction-response
- name: PostV2BlockchainManagerTravelRuleOrder550E8400E29B41D4A71644
  property_count: 7
  slug: bit2me-post-v2-blockchain-manager-travel-rule-order550-e8400-e29-b41-d4-a71644
jsonld:
- class_count: 13
  name: Bit2Me Context
  property_count: 35
  slug: bit2me-context
layout: provider
modified: '2026-10-28'
name: Bit2Me
nav: Providers
network: true
overview: 'Bit2Me publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account API, Account Deprecated Methods API, Auth API, and 13 more. Tagged areas include Company, Cryptocurrency, Fintech, Exchange, and Payments.


  The Bit2Me catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Bit2Me''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 40 more developer resources.'
plans:
- name: Bit2Me Plans Pricing
  plan_count: 0
  slug: bit2me-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 3
  name: Bit2Me Rate Limits
  slug: bit2me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Bit2Me API Rules
  rule_count: 52
  severity_counts:
    error: 39
    hint: 0
    info: 3
    warn: 10
  slug: bit2me-rules
scopes:
- name: Bit2Me Scopes
  scope_count: 3
  slug: bit2me-scopes
  summary_line: 3 scopes
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 19.5
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.11
  coverage:
    artifact_dirs: 45
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 22.0
    contract_quality: 54.1
    developer_ergonomics: 66.7
    discoverability: 85.7
    operational_transparency: 78.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 20.0
      derived: 4
      marker_coverage: 20.0
      total: 20
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bit2me/bit2me-2026-11-03T121746.png
security:
- kind: authentication
  name: Bit2Me Authentication
  slug: bit2me-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Bit2Me Domain Security
  slug: bit2me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Bit2Me Trust Center
  slug: bit2me-trust-center
  summary_line: ISO 27001, GDPR
slug: bit2me
tags:
- Company
- Cryptocurrency
- Fintech
- Exchange
- Payments
website: https://bit2me.com/
---
