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
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 118
  human_in_the_loop: 3
  name: Coinflow Agentic Access
  operation_count: 186
  slug: coinflow-agentic-access
  summary_line: 186 operations · 118 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The authentication API from Coinflow — 3 operation(s) for authentication.
  name: Coinflow Authentication API
  phrasing_intents:
  - id: authentication_GetMessage
    intent: Get the message a user must sign
    question: What message does a user need to sign to authenticate?
  - id: authentication_GetSessionKey
    intent: Get an authentication session key
    question: How do I get a session key for wallet authentication?
  - id: authentication_VerifyToken
    intent: Check if an authentication token is valid
    question: Is my authentication token still valid and not expired?
  phrasing_ops: 3
  slug: coinflow-authentication-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The checkout API from Coinflow — 33 operation(s) for checkout.
  name: Coinflow Checkout API
  phrasing_intents:
  - id: checkout_SetAchAuthorizationStatus
    intent: Send an ACH authorization lifecycle event
    question: How do I mark an ACH authorization as fully filled?
  - id: checkout_AchCheckout
    intent: Pay with ACH
    question: How do I debit a customer's bank account over ACH?
  - id: checkout_ApaCheckout
    intent: Pay with an APA credential
    question: How do I pay a customer's APA credential, like a phone number?
  - id: checkout_ApplePay
    intent: Pay with Apple Pay
    question: How do I accept Apple Pay payments?
  - id: checkout_ValidateMerchant
    intent: Validate an Apple Pay merchant
    question: How do I validate a merchant domain for Apple Pay?
  - id: checkout_CapturePayment
    intent: Capture an authorized payment
    question: How do I capture a payment that was authorized but not yet captured?
  - id: checkout_CardCheckout
    intent: Pay with a credit card
    question: How do I charge a customer's credit card?
  - id: checkout_CardOnFileAuthorized
    intent: Check a saved card for on-file use
    question: Is a customer's saved card authorized for card-on-file transactions?
  phrasing_ops: 40
  slug: coinflow-checkout-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The customers API from Coinflow — 15 operation(s) for customers.
  name: Coinflow Customers API
  phrasing_intents:
  - id: customers_AddBankAccount
    intent: Add a bank account to a customer
    question: How do I add a checking account to a customer?
  - id: customers_PlaidCheck
    intent: Check whether linked bank accounts are still valid
    question: Is the bank account a customer linked still active?
  - id: customers_AddIban
    intent: Create an IBAN account for a customer
    question: How do I add an IBAN account for a customer?
  - id: customers_CreateCardForCustomer
    intent: Add a card to a customer
    question: How do I add a card to a customer?
  - id: customers_CreateCustomer
    intent: Create a customer
    question: How do I create a new customer?
  - id: customers_DeleteBankAccount
    intent: Remove a bank account from a customer
    question: How do I remove a bank account from a customer?
  - id: customers_DeleteCard
    intent: Remove a saved card from a customer
    question: How do I remove a saved card from a customer?
  - id: customers_DeleteIban
    intent: Remove an IBAN account from a customer
    question: How do I remove an IBAN account from a customer?
  phrasing_ops: 15
  slug: coinflow-customers-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The events API from Coinflow — 1 operation(s) for events.
  name: Coinflow Events API
  phrasing_intents:
  - id: events_PostEvent
    intent: Report a customer lifecycle event
    question: How do I report a failed login to chargeback protection?
  phrasing_ops: 1
  slug: coinflow-events-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The marketplace API from Coinflow — 11 operation(s) for marketplace.
  name: Coinflow Marketplace API
  phrasing_intents:
  - id: marketplace_AddUsdcWithdrawRecipient
    intent: Add a USDC withdrawal recipient
    question: How do I let a Solana address receive USDC from my wallet balance?
  - id: marketplace_RemoveUsdcWithdrawRecipient
    intent: Remove a USDC withdrawal recipient
    question: How do I stop a Solana address from withdrawing USDC?
  - id: marketplace_CreateSeller
    intent: Register a seller to the marketplace
    question: How do I register a new seller to my marketplace?
  - id: marketplace_SellerUsdcWithdraw
    intent: Withdraw USDC from a merchant wallet
    question: How do I withdraw USDC from a merchant's wallet balance?
  - id: marketplace_DownloadKyc
    intent: Download a seller's KYC verification report
    question: How do I download the KYC verification report for a seller?
  - id: marketplace_GetPurchaseLink
    intent: Get a link to buy from a seller
    question: How do I get a link for a customer to buy from a seller?
  - id: marketplace_GetPurchaseWithCreditsLink
    intent: Get a link to buy with a user's credits balance
    question: How do I get a link for a user to pay with their credits balance?
  - id: marketplace_GetSellerLoginLink
    intent: Get a link to a seller's dashboard
    question: How do I get a link for a seller to log in to their dashboard?
  phrasing_ops: 12
  slug: coinflow-marketplace-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The merchant API from Coinflow — 49 operation(s) for merchant.
  name: Coinflow Merchant API
  phrasing_intents:
  - id: merchant_AcceptChargeback
    intent: Accept a chargeback
    question: How do I accept a chargeback on a payment?
  - id: merchant_ActivatePassiveDepositAddress
    intent: Activate a passive crypto deposit address
    question: How do I activate a passive deposit address so it accepts new payments?
  - id: merchant_BlockMarketplaceSeller
    intent: Ban a marketplace seller
    question: How do I ban a seller from my marketplace?
  - id: merchant_BatchRefundPayments
    intent: Refund many payments in one request
    question: Can I refund a batch of payments in a single request?
  - id: merchant_UnblockAccount
    intent: Unblock a blocked customer
    question: How do I unblock a customer account?
  - id: merchant_BlockOrUnblockWithdrawer
    intent: Block or unblock a withdrawer
    question: How do I block a withdrawer?
  - id: merchant_Update3DSExemption
    intent: Set 3D Secure exemption for a customer
    question: How do I exempt a customer from 3D Secure?
  - id: merchant_UpdateAttemptLimitSetting
    intent: Set a customer's attempt limit
    question: How do I change how many times a customer can retry a payment?
  phrasing_ops: 59
  slug: coinflow-merchant-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The merchantSubscription API from Coinflow — 4 operation(s) for merchantsubscription.
  name: Coinflow Merchant Subscription API
  phrasing_intents:
  - id: merchantSubscription_CancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  - id: merchantSubscription_GetSubscriptionPayments
    intent: List payments applied to a subscription
    question: Which payments have been applied to a customer's subscription?
  - id: merchantSubscription_CreatePlan
    intent: Create a subscription plan
    question: How do I create a new subscription plan?
  - id: merchantSubscription_GetPlans
    intent: List subscription plans
    question: What subscription plans do I have?
  - id: merchantSubscription_DeactivatePlan
    intent: Deactivate a subscription plan
    question: How do I stop new customers signing up to a plan?
  - id: merchantSubscription_UpdatePlan
    intent: Update a subscription plan
    question: Can I change an existing subscription plan's amount?
  - id: merchantSubscription_GetSubscriptions
    intent: List subscribers to a plan
    question: Who is subscribed to a particular plan?
  phrasing_ops: 7
  slug: coinflow-merchantsubscription-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The redeem API from Coinflow — 4 operation(s) for redeem.
  name: Coinflow Redeem API
  phrasing_intents:
  - id: redeem_GetEvmCreditsAuthMsg
    intent: Get a wallet message to authorize EVM credits
    question: How do I get a wallet message that authorizes a user to spend credits on an EVM chain?
  - id: redeem_SendEvmCreditsGaslessTx
    intent: Send an EVM gasless redeem with a permit
    question: How do I redeem credits on an EVM chain without paying gas?
  - id: redeem_GetMerchantWalletRedeemTransaction
    intent: Create a merchant wallet credit redemption
    question: How do I redeem credits so the stablecoins go straight into the merchant's settlement wallet?
  - id: redeem_GetRedeemTransaction
    intent: Create a credit redemption for a merchant contract
    question: How do I create a redeem transaction that calls a merchant's contract?
  phrasing_ops: 4
  slug: coinflow-redeem-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The refund API from Coinflow — 4 operation(s) for refund.
  name: Coinflow Refund API
  phrasing_intents:
  - id: refund_GetRefunds
    intent: List refunds
    question: Which refunds have been issued on my account?
  - id: refund_RetryRefund
    intent: Retry a failed refund
    question: A refund failed — can I try again?
  - id: refund_GetRefundsViaPaymentId
    intent: List all refunds for a payment
    question: What refunds have been issued against one payment?
  - id: refund_GetRefundViaPaymentId
    intent: Get one refund on a payment
    question: What is the status of the refund on a payment?
  phrasing_ops: 4
  slug: coinflow-refund-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The subMerchant API from Coinflow — 3 operation(s) for submerchant.
  name: Coinflow Sub Merchant API
  phrasing_intents:
  - id: subMerchant_CreateSubmerchant
    intent: Create a sub-merchant
    question: How do I create a sub-merchant with a draft onboarding form?
  - id: subMerchant_GetSubmerchants
    intent: List sub-merchants
    question: Which sub-merchants have I created?
  - id: subMerchant_GetSubmerchant
    intent: Get a sub-merchant
    question: What are the details of one sub-merchant?
  - id: subMerchant_UpdateSubmerchant
    intent: Update a sub-merchant's draft
    question: How do I change a sub-merchant's website URLs?
  - id: subMerchant_GetOnboardingToken
    intent: Get a sub-merchant onboarding token
    question: How do I get a token to create a sub-merchant?
  phrasing_ops: 5
  slug: coinflow-submerchant-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The subscription API from Coinflow — 7 operation(s) for subscription.
  name: Coinflow Subscription API
  phrasing_intents:
  - id: subscription_CancelCustomerSubscription
    intent: Cancel a customer's subscription
    question: How do I cancel a customer's subscription?
  - id: subscription_GetAvailablePlans
    intent: List a merchant's subscription plans
    question: What subscription plans are available to a merchant?
  - id: subscription_GetCustomerSubscriptions
    intent: List a customer's subscriptions
    question: Which subscriptions does a customer have with a merchant?
  - id: subscription_GetPlan
    intent: Get a subscription plan
    question: What are the details of a specific subscription plan?
  - id: subscription_CreateSubscriptionAch
    intent: Subscribe a customer by ACH
    question: How do I charge a customer's bank account for a subscription?
  - id: subscription_CreateSubscriptionToken
    intent: Subscribe a customer with an existing card
    question: How do I subscribe a customer using a card token I already have?
  - id: subscription_CreateSubscriptionCard
    intent: Subscribe a customer with a new card
    question: How do I subscribe a customer with a brand-new credit card?
  phrasing_ops: 7
  slug: coinflow-subscription-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The utilities API from Coinflow — 3 operation(s) for utilities.
  name: Coinflow Utilities API
  phrasing_intents:
  - id: utilities_GetContractAddresses
    intent: Get a contract address on a blockchain
    question: What is the Coinflow contract address on Solana?
  - id: utilities_SendCoinflowTransaction
    intent: Send a pre-signed Solana transaction
    question: How do I send a transaction that was already signed by a Coinflow wallet?
  - id: utilities_SendSolanaTransaction
    intent: Send a Solana transaction over Coinflow's RPC
    question: Can Coinflow send my own signed Solana transaction with retries?
  phrasing_ops: 3
  slug: coinflow-utilities-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The withdraw API from Coinflow — 30 operation(s) for withdraw.
  name: Coinflow Withdraw API
  phrasing_intents:
  - id: withdraw_AddInterac
    intent: Add an Interac e-Transfer account
    question: How do I let a user withdraw to an Interac e-Transfer account?
  - id: withdraw_CreateBankAccount
    intent: Create a bank account (legacy)
    question: How do I add a US bank account for withdrawals with the older endpoint?
  - id: withdraw_CreateBankAccountV2
    intent: Create a bank account (v2)
    question: Can I add a bank account with the v2 endpoint and include the account holder's name?
  - id: withdraw_AddDebitCard
    intent: Add a debit card for withdrawals
    question: How do I let a user withdraw to a debit card?
  - id: withdraw_CreateEftAccount
    intent: Create a Canadian EFT account
    question: How do I add a Canadian bank account for e-Transfer withdrawals?
  - id: withdraw_CreateIbanAccount
    intent: Create an IBAN account
    question: How do I add a European IBAN account for withdrawals?
  - id: withdraw_CreatePixAccount
    intent: Create a Pix account
    question: How do I add a Brazilian Pix account for withdrawals?
  - id: withdraw_CreateSwiftAccount
    intent: Create a SWIFT account
    question: How do I add a SWIFT account for international wire withdrawals?
  phrasing_ops: 37
  slug: coinflow-withdraw-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The merchantAccounts API from Coinflow — 5 operation(s) for merchantaccounts.
  name: Coinflow Merchant Accounts API
  phrasing_intents:
  - id: merchantAccounts_CreateSubsidiary
    intent: Create a subsidiary account
    question: How do I add a new subsidiary to my merchant account?
  - id: merchantAccounts_GetSubsidiaries
    intent: List my merchant account subsidiaries
    question: Which subsidiaries are set up under my merchant account?
  - id: merchantAccounts_CreateTransfer
    intent: Transfer funds between merchant accounts
    question: How do I move funds from one of my merchant accounts to another?
  - id: merchantAccounts_GetAccountTransfers
    intent: List transfers to or from an account
    question: What transfers have gone to or from a particular merchant account?
  - id: merchantAccounts_GetPrimaryAccount
    intent: Get my primary merchant account
    question: What is my primary merchant account?
  - id: merchantAccounts_RemoveSubsidiary
    intent: Remove a subsidiary account
    question: How do I delete a subsidiary from my merchant account?
  phrasing_ops: 6
  slug: coinflow-merchantaccounts-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The Card Tokenization API from Coinflow — 4 operation(s) for card tokenization.
  name: Coinflow Card Tokenization API
  phrasing_intents:
  - id: cardTokenization_AssociateCvv
    intent: Associate a CVV with a token
    question: How do I attach a CVV to a card token?
  - id: cardTokenization_ExtractCard
    intent: Extract card details from a photo
    question: Can I let customers take a photo of their card to fill it in?
  - id: cardTokenization_Tokenize
    intent: Tokenize a card and CVV
    question: How do I tokenize a card number and CVV together?
  - id: cardTokenization_CardOnly
    intent: Tokenize a card without CVV
    question: Can I tokenize a card number without storing the CVV?
  phrasing_ops: 4
  slug: coinflow-card-tokenization-api
- baseURL: https://api.coinflow.cash/api
  baseurl_source: declared
  description: The API Reference API from Coinflow, for api reference.
  name: Coinflow API Reference API
  slug: coinflow-api-reference-api
artifact_total: 40
asyncapis:
- description: ''
  name: Coinflow Webhooks
  slug: coinflow-webhooks
collections:
- collection_type: open
  name: API Reference authentication API
  slug: open-coinflow-authentication-api
- collection_type: open
  name: API Reference authentication cardTokenization API
  slug: open-coinflow-cardtokenization-api
- collection_type: open
  name: API Reference authentication checkout API
  slug: open-coinflow-checkout-api
- collection_type: open
  name: API Reference authentication customers API
  slug: open-coinflow-customers-api
- collection_type: open
  name: API Reference authentication events API
  slug: open-coinflow-events-api
- collection_type: open
  name: API Reference authentication marketplace API
  slug: open-coinflow-marketplace-api
- collection_type: open
  name: API Reference authentication merchant API
  slug: open-coinflow-merchant-api
- collection_type: open
  name: API Reference authentication merchantSubscription API
  slug: open-coinflow-merchantsubscription-api
- collection_type: open
  name: API Reference authentication redeem API
  slug: open-coinflow-redeem-api
- collection_type: open
  name: API Reference authentication refund API
  slug: open-coinflow-refund-api
- collection_type: open
  name: API Reference authentication subMerchant API
  slug: open-coinflow-submerchant-api
- collection_type: open
  name: API Reference authentication subscription API
  slug: open-coinflow-subscription-api
- collection_type: open
  name: API Reference authentication utilities API
  slug: open-coinflow-utilities-api
- collection_type: open
  name: API Reference authentication withdraw API
  slug: open-coinflow-withdraw-api
common:
- group: other
  href: https://artifacts.apis.io/coinflow/capabilities/coinflow-capability-edges.yml
  title: Coinflow Business Capability Map
  type: CapabilityMap
  url: capabilities/coinflow-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://coinflow.cash/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.coinflow.cash/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.coinflow.cash/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.coinflow.cash/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.coinflow.cash/guides/getting-started/quickstart
- group: company
  title: ''
  type: Blog
  url: https://coinflow.cash/blog/
- group: operate
  title: ''
  type: Support
  url: https://coinflow.cash/contact/
- group: start
  title: ''
  type: SignUp
  url: https://app.coinflow.cash/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coinflow.cash/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coinflow.cash/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coinflow.cash/
- group: auth
  title: ''
  type: Security
  url: https://coinflow.cash/bug-bounty
- group: auth
  title: ''
  type: Compliance
  url: https://docs.coinflow.cash/guides/product-overview/key-concepts
- group: agent
  href: https://artifacts.apis.io/coinflow/llms/coinflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coinflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/coinflow/well-known/coinflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coinflow-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coinflow/well-known/coinflow-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/coinflow-security.txt
- group: build
  href: https://artifacts.apis.io/coinflow/packages/coinflow-packages.yml
  title: ''
  type: Packages
  url: packages/coinflow-packages.yml
- group: build
  href: https://artifacts.apis.io/coinflow/packages/coinflow-packages.yml
  title: ''
  type: SDKs
  url: packages/coinflow-packages.yml
- group: design
  href: https://artifacts.apis.io/coinflow/components/coinflow-components.yml
  title: ''
  type: Components
  url: components/coinflow-components.yml
- group: agent
  href: https://artifacts.apis.io/coinflow/mcp/coinflow-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/coinflow-mcp.yml
- group: start
  href: https://artifacts.apis.io/coinflow/sandbox/coinflow-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/coinflow-sandbox.yml
- group: design
  href: https://artifacts.apis.io/coinflow/conventions/coinflow-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coinflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinflow/conventions/coinflow-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/coinflow-conventions.yml
- group: design
  href: https://artifacts.apis.io/coinflow/lifecycle/coinflow-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coinflow-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coinflow/errors/coinflow-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coinflow-problem-types.yml
- group: build
  href: https://artifacts.apis.io/coinflow/errors/coinflow-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/coinflow-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/coinflow/conformance/coinflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coinflow-conformance.yml
- group: design
  href: https://artifacts.apis.io/coinflow/data-model/coinflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/coinflow-data-model.yml
- group: design
  href: https://artifacts.apis.io/coinflow/asyncapi/coinflow-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/coinflow-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/coinflow/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/coinflow/overlays/coinflow-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coinflow-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/coinflow/security/coinflow-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coinflow-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coinflow/security/coinflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coinflow-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coinflow/agentic-access/coinflow-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coinflow-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coinflow/authentication/coinflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coinflow-authentication.yml
- group: commercial
  href: https://artifacts.apis.io/coinflow/terms/coinflow-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coinflow-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coinflow/privacy/coinflow-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coinflow-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coinflow/eligibility/coinflow-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coinflow-eligibility.yml
created: '2026-07-17'
description: Coinflow is a stablecoin-native payments platform (backed by Pantera Capital) that lets software companies and marketplaces accept card, ACH, and crypto/USDC payments and send instant payouts across Solana, EVM, and Stellar rails. Its API covers checkout / pay-ins, PCI-compliant tokenized card-on-file, subscriptions, marketplace sub-merchant onboarding with KYC/KYB, refunds, withdrawals and merchant payouts, and HMAC-signed webhooks. Coinflow ships pre-built UI SDKs for React, React Native, Swift, Android, and Flutter, plus a sandbox environment with published test cards and 3DS triggers.
image: https://coinflow.cash/coinflow-og-image.jpg
layout: provider
modified: '2026-07-18'
name: Coinflow
nav: Providers
network: true
overview: 'Coinflow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Authentication API, Checkout API, Customers API, and 13 more. Tagged areas include Company, Cryptocurrency, Payments, Stablecoins, and USDC.


  The Coinflow catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Coinflow''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, sandbox, and 32 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Coinflow API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 11
  slug: coinflow-rules
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.24
      facet: regulatory
      mean: 19.5
      score: 47.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 50.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.1
  coverage:
    artifact_dirs: 35
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 71.5
    discoverability: 71.7
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 93.8
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/coinflow/coinflow-2026-07-25T210028.png
security:
- kind: authentication
  name: Coinflow Authentication
  slug: coinflow-authentication
  summary_line: apiKey · 7 schemes
- kind: domain-security
  name: Coinflow Domain Security
  slug: coinflow-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Coinflow Vulnerability Disclosure
  slug: coinflow-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: Create a customer and subscribe them to a plan
  slug: coinflow-create-subscription
  url: https://artifacts.apis.io/coinflow/skills/coinflow-create-subscription.md
- name: Quote and execute a merchant payout
  slug: coinflow-merchant-payout
  url: https://artifacts.apis.io/coinflow/skills/coinflow-merchant-payout.md
- name: Refund a payment and reconcile via webhooks
  slug: coinflow-refund-and-webhooks
  url: https://artifacts.apis.io/coinflow/skills/coinflow-refund-and-webhooks.md
- name: Take a card payment with Coinflow
  slug: coinflow-take-card-payment
  url: https://artifacts.apis.io/coinflow/skills/coinflow-take-card-payment.md
slug: coinflow
tags:
- Company
- Cryptocurrency
- Payments
- Stablecoins
- USDC
- Checkout
- Payouts
- Marketplace
- Web3
- Fintech
website: https://coinflow.cash/
---
