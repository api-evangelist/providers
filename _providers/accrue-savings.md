---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: 'Banking APIs provide KYC (Know Your Customer) verification functionality to enable users to comply with financial regulations when using banking features. These endpoints manage identity verification '
  name: Accrue Savings Banking API
  phrasing_intents:
  - id: createKycApplication
    intent: Start a user's KYC verification
    question: How do I kick off identity verification for a new user?
  - id: getKycStatus
    intent: Check a user's KYC verification status
    question: Has a user's identity verification been approved yet?
  - id: getDocumentVerificationLink
    intent: Get a link to upload identity documents
    question: How does a user upload their driver's license or passport?
  - id: completeDocumentVerification
    intent: Mark document verification as complete
    question: What do I call after a user finishes uploading documents?
  phrasing_ops: 4
  slug: accrue-savings-banking-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Counterparties define bank accounts where funds are settled for captured payments. Settlement details live on `externalBankAccount`. There can be multiple counterparties.
  name: Accrue Savings Counterparties API
  phrasing_intents:
  - id: createCounterparty
    intent: Create a payout counterparty
    question: How do I add a bank account as a counterparty for payouts?
  - id: listCounterparties
    intent: List all settlement counterparties
    question: Which bank accounts receive settlement for my captured payments?
  - id: getCounterparty
    intent: Get a payout counterparty
    question: What bank details are on a specific counterparty?
  - id: updateCounterparty
    intent: Update a payout counterparty
    question: Can I change the name on a counterparty?
  - id: deleteCounterparty
    intent: Soft-delete a payout counterparty
    question: How do I remove a counterparty without deleting its balance?
  - id: createCounterpartyPayout
    intent: Payout to a counterparty
    question: How do I send money from a counterparty's balance to its bank account?
  - id: listCounterpartyPayouts
    intent: List a counterparty's payouts
    question: What payouts have gone out to a specific counterparty?
  phrasing_ops: 7
  slug: accrue-savings-counterparties-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Counterparty Transfers represent movements of funds between two counterparties owned by the same partner. Use these endpoints to initiate, list, and retrieve counterparty-to-counterparty transfers.
  name: Accrue Savings Counterparty Transfers API
  phrasing_intents:
  - id: createCounterpartyTransfer
    intent: Move money between my counterparties
    question: How do I send funds from one of my partner's counterparties to another?
  - id: listCounterpartyTransfers
    intent: List my counterparty transfers
    question: Which transfers have I sent between my counterparties?
  - id: getCounterpartyTransfer
    intent: Get a counterparty transfer
    question: What are the details of one counterparty transfer?
  phrasing_ops: 3
  slug: accrue-savings-counterpartytransfers-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: External transactions are records of transfers that happened outside the Accrue system. E.g. purchases in an online shop using a non-Accrue payment method.
  name: Accrue Savings External Transactions API
  phrasing_intents:
  - id: addExternalTransactions
    intent: Record an external transaction
    question: How do I record a purchase a customer made with a non-Accrue card?
  - id: listExternalTransactions
    intent: List external transactions
    question: Which external transactions have I recorded for a user?
  - id: getExternalTransaction
    intent: Get an external transaction
    question: What details are stored for one external transaction?
  phrasing_ops: 3
  slug: accrue-savings-externaltransactions-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Gifts expose remaining spendable balance for a scanned lookUpId. Point-of-sale remaining lookup is GET /api/v1/gifts/{lookUpId}. Spend still uses payment intents with the same scanned string as lookUp
  name: Accrue Savings Gifts API
  phrasing_intents:
  - id: getGiftByLookUpId
    intent: Look up a gift card's remaining balance
    question: How much money is left on a gift card I scanned?
  phrasing_ops: 1
  slug: accrue-savings-gifts-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Identity Verification provides knowledge-based authentication for sensitive account changes. Use these endpoints to challenge a user with profile and wallet questions, then apply verified phone or ema
  name: Accrue Savings Identity Verification API
  phrasing_intents:
  - id: createIdentityVerificationChallenge
    intent: Start an identity verification challenge
    question: How do I challenge a user to prove they are who they claim to be before a sensitive change?
  - id: submitIdentityVerificationChallenge
    intent: Submit answers to an identity challenge
    question: How do I submit answers to an identity verification challenge?
  - id: applyVerifiedProfileUpdate
    intent: Apply a verified phone or email update
    question: How do I update a user's phone number or email after they pass identity verification?
  phrasing_ops: 3
  slug: accrue-savings-identity-verification-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Payments are the realization of payment intents, representing the actual transfer or authorization of funds. This resource encapsulates the details of completed transactions, including the payment sta
  name: Accrue Savings Payments API
  phrasing_intents:
  - id: createPayment
    intent: Create a payment
    question: How do I create a payment from a payment intent?
  - id: listPayments
    intent: List payments
    question: Which payments have been captured on a specific payment intent?
  - id: getPayment
    intent: Get a payment
    question: What is the status of a payment?
  - id: updatePayment
    intent: Update a payment
    question: How do I update the attributes of a payment?
  - id: getVirtualDebitCard
    intent: Get a payment's virtual debit card
    question: Where can I get the card details for a payment?
  - id: capturePayment
    intent: Capture a payment
    question: How do I capture the funds from a payment?
  - id: increaseAuthorization
    intent: Increase a payment's authorization amount
    question: Can I raise the authorized amount on a payment?
  - id: cancelPayment
    intent: Cancel a payment
    question: Can I cancel a payment that is still waiting?
  phrasing_ops: 10
  slug: accrue-savings-payments-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Partner-issued rewards let trusted integrations credit customer wallets or create pre-issued rewards for recipients identified by phone number. When a recipient has an active wallet, rewards are depos
  name: Accrue Savings Rewards API
  phrasing_intents:
  - id: issueReward
    intent: Issue a reward to a phone number
    question: How do I credit a customer's wallet with a reward?
  - id: listIssuedRewards
    intent: List rewards issued to a phone number
    question: Has a reward been issued to a particular phone number?
  - id: getIssuedRewardById
    intent: Look up an issued reward
    question: What is the status of a reward I issued?
  - id: updateReward
    intent: Update a pre-issued reward
    question: Can I change the details of a reward before it is credited?
  - id: cancelReward
    intent: Cancel a pre-issued reward
    question: Can I cancel a reward that hasn't been credited yet?
  phrasing_ops: 5
  slug: accrue-savings-rewards-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Simulations are used to simulate payments authorizations and captures for Card Rails (Virtual Debit Cards).
  name: Accrue Savings Simulations API
  phrasing_intents:
  - id: simulateCardAuthorization
    intent: Authorize a card payment amount
    question: How do I simulate a card authorization for a payment?
  - id: getAuthorizationRequestList
    intent: List card authorization requests for a payment
    question: What authorization requests were created for a card payment?
  - id: simulateCardCapture
    intent: Capture funds on a card authorization
    question: How do I capture funds from a card authorization?
  - id: getCapturesList
    intent: List a card payment's captures
    question: Which card captures succeeded for a particular payment?
  - id: simulateCardAuthorizationCapture
    intent: Authorize and capture a card payment in one call
    question: Can I authorize and capture a card payment in a single request?
  - id: createDemoBackupPaymentMethod
    intent: Link a test bank account as a backup payment method
    question: How do I link a test bank account to a wallet for testing?
  - id: clearPendingTransactions
    intent: Clear pending transactions on a wallet
    question: How do I clear pending transactions on a wallet?
  - id: listWalletBarcodes
    intent: List barcodes on a wallet
    question: What barcodes are on a wallet?
  phrasing_ops: 12
  slug: accrue-savings-simulations-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Sweepstakes campaigns give users the chance to win prizes by participating in merchant-sponsored promotions. Each campaign is linked to a specific merchant and tracks user entries. Users can earn entr
  name: Accrue Savings Sweepstakes API
  phrasing_intents:
  - id: addSweepstakesResults
    intent: Record the results of a sweepstakes
    question: How do I record who won a sweepstakes?
  phrasing_ops: 1
  slug: accrue-savings-sweepstakes-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Users represent the end users and are the parent container of Wallets. A user is automatically created when the end-user signs into the Accrue product through various different methods using their pho
  name: Accrue Savings Users API
  phrasing_intents:
  - id: listUsers
    intent: List end users
    question: Which end users have signed up with their phone number?
  - id: createUser
    intent: Create an end user
    question: How do I create a new end user record?
  - id: updateUser
    intent: Update a user's attached profile
    question: Can I update the profile attached to a user?
  - id: getUser
    intent: Get an end user
    question: What details are stored for one end user?
  - id: acceptKycDisclosureDocuments
    intent: Accept KYC disclosure documents
    question: How does a user accept the KYC disclosure documents?
  phrasing_ops: 5
  slug: accrue-savings-users-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Wallets are where users save money and collect rewards for future payments to merchants. Each wallet is linked to a specific merchant and tracks the balance of deposits and rewards. Users can contribu
  name: Accrue Savings Wallets API
  phrasing_intents:
  - id: getWallet
    intent: Get a wallet by ID
    question: How do I look up a wallet's details by its ID?
  - id: getWalletByBarcode
    intent: Get a wallet by barcode
    question: How do I find a wallet using its barcode?
  - id: createWallet
    intent: Create a wallet
    question: How do I create a new wallet for a customer?
  - id: getWalletBalance
    intent: Get a wallet's balance
    question: How much money is in a wallet?
  - id: listWallets
    intent: List wallets
    question: Which wallets exist for a phone number or email?
  - id: createOneTimeDeposit
    intent: Deposit money into a wallet
    question: How do I make a one-time deposit into a customer's wallet?
  - id: listTransactions
    intent: List a wallet's transactions
    question: What transactions have happened in a wallet?
  - id: closedLoopWithdraw
    intent: Withdraw wallet funds to linked accounts
    question: How do I send money back from a wallet to a user's linked accounts?
  phrasing_ops: 9
  slug: accrue-savings-wallets-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Webhook Topics
  name: Accrue Savings Webhook Topics API
  slug: accrue-savings-webhook-topics-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Webhook management APIs
  name: Accrue Savings Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Create a webhook
    question: How do I register a new webhook for my client?
  - id: getWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my client?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook have?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL of an existing webhook?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer use?
  phrasing_ops: 5
  slug: accrue-savings-webhooks-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: <p>Widgets are components that are embedded into applications to enrich the user experience. Some of those require additional data loaded through API endpoints.</p><p>Learn more about the different wi
  name: Accrue Savings Widgets API
  phrasing_intents:
  - id: getWalletWidgetData
    intent: Get a wallet's widget data (v1)
    question: How do I load the widget data for a specific wallet?
  - id: findWalletWidgetData
    intent: Find wallets by user reference (v1)
    question: How do I find a wallet by phone number using the v1 endpoint?
  - id: getLinkedAccountWidgetData
    intent: Get linked account widget data
    question: What does the linked account widget need to display a customer's linked account?
  - id: getWalletWidgetDataV2
    intent: Get a wallet's widget data (v2)
    question: How do I get widget data for a wallet with the v2 endpoint?
  - id: findWalletWidgetDataV2
    intent: Find wallets by user reference (v2)
    question: How do I find a wallet by user reference with the v2 endpoint?
  - id: createWidgetSession
    intent: Create a widget session
    question: How do I authenticate a widget session?
  phrasing_ops: 6
  slug: accrue-savings-widgets-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Linked Accounts represent payment methods that users have connected to their Accrue account. These accounts can be used for funding payments or topping up the wallet.
  name: Accrue Savings Linked Accounts API
  phrasing_intents:
  - id: getLinkedAccounts
    intent: List a user's linked bank accounts
    question: Which bank accounts has a user linked to their savings account?
  - id: deleteLinkedAccount
    intent: Remove a linked bank account
    question: How do I unlink a bank account from a user's savings account?
  phrasing_ops: 2
  slug: accrue-savings-linked-accounts-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Payment Intents represent a commitment to pay a specified amount, allowing for a structured process to handle payments from initiation to completion.
  name: Accrue Savings Payment Intents API
  phrasing_intents:
  - id: createPaymentIntent
    intent: Create a payment intent
    question: How do I create a payment intent from a wallet barcode?
  - id: listPaymentIntents
    intent: List payment intents
    question: Which payment intents have been created for a given wallet?
  - id: getPaymentIntent
    intent: Get a payment intent
    question: What is the status of a specific payment intent?
  - id: authorizePayment
    intent: Authorize a payment intent
    question: How do I authorize a payment intent and create a payment?
  phrasing_ops: 4
  slug: accrue-savings-payment-intents-api
- baseURL: https://merchant-api.accruesavings.com
  baseurl_source: declared
  description: Webhook Event management APIs
  name: Accrue Savings Webhook Events API
  phrasing_intents:
  - id: listWebhookEvents
    intent: List webhook events
    question: What webhook events has the platform sent recently?
  - id: getWebhookEvent
    intent: Get a webhook event
    question: How do I look up one webhook event by ID?
  phrasing_ops: 2
  slug: accrue-savings-webhook-events-api
artifact_total: 31
asyncapis:
- description: ''
  name: Accrue Savings Merchant Api Webhooks
  slug: accrue-savings-merchant-api-webhooks
common:
- group: other
  href: https://artifacts.apis.io/accrue-savings/capabilities/accrue-savings-capability-edges.yml
  title: Accrue Savings Business Capability Map
  type: CapabilityMap
  url: capabilities/accrue-savings-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/accrue-savings/overlays/accrue-savings-merchant-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accrue-savings-merchant-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/accrue-savings/security/accrue-savings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accrue-savings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.byaccrue.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.byaccrue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.byaccrue.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.byaccrue.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.byaccrue.com/getting-started-api
- group: operate
  title: ''
  type: Support
  url: https://www.byaccrue.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accrue-savings
- group: commercial
  title: ''
  type: TermsOfService
  url: https://files.byaccrue.com/048c1405-0e96-4033-af8f-ad353e48646f.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://files.byaccrue.com/61d09791-95f0-4030-8490-d7e7d061592c.pdf
- group: build
  href: https://artifacts.apis.io/accrue-savings/packages/accrue-savings-packages.yml
  title: ''
  type: Packages
  url: packages/accrue-savings-packages.yml
- group: build
  href: https://artifacts.apis.io/accrue-savings/packages/accrue-savings-packages.yml
  title: ''
  type: SDKs
  url: packages/accrue-savings-packages.yml
- group: agent
  href: https://artifacts.apis.io/accrue-savings/mcp/accrue-savings-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/accrue-savings-mcp.yml
- group: agent
  href: https://artifacts.apis.io/accrue-savings/llms/accrue-savings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accrue-savings-llms.txt
- group: design
  href: https://artifacts.apis.io/accrue-savings/conformance/accrue-savings-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accrue-savings-conformance.yml
- group: design
  href: https://artifacts.apis.io/accrue-savings/errors/accrue-savings-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accrue-savings-problem-types.yml
- group: build
  href: https://artifacts.apis.io/accrue-savings/errors/accrue-savings-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/accrue-savings-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/accrue-savings/lifecycle/accrue-savings-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accrue-savings-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.accruesavings.com/
- group: auth
  href: https://artifacts.apis.io/accrue-savings/authentication/accrue-savings-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accrue-savings-authentication.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.byaccrue.com/
- group: start
  href: https://artifacts.apis.io/accrue-savings/sandbox/accrue-savings-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/accrue-savings-sandbox.yml
- group: design
  href: https://artifacts.apis.io/accrue-savings/conventions/accrue-savings-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accrue-savings-conventions.yml
- group: design
  href: https://artifacts.apis.io/accrue-savings/conventions/accrue-savings-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/accrue-savings-conventions.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.byaccrue.com/changelog
- group: design
  href: https://artifacts.apis.io/accrue-savings/components/accrue-savings-components.yml
  title: ''
  type: Components
  url: components/accrue-savings-components.yml
- group: design
  href: https://artifacts.apis.io/accrue-savings/data-model/accrue-savings-data-model.yml
  title: ''
  type: DataModel
  url: data-model/accrue-savings-data-model.yml
- group: design
  href: https://artifacts.apis.io/accrue-savings/asyncapi/accrue-savings-merchant-api-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/accrue-savings-merchant-api-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/accrue-savings/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/accrue-savings/plans/accrue-savings-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/accrue-savings-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/accrue-savings/rate-limits/accrue-savings-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/accrue-savings-rate-limits.yml
- group: other
  href: https://artifacts.apis.io/accrue-savings/compliance/accrue-savings-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accrue-savings-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/accrue-savings/terms/accrue-savings-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accrue-savings-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accrue-savings/privacy/accrue-savings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accrue-savings-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accrue-savings/eligibility/accrue-savings-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accrue-savings-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accrue-savings/ai-preferences/accrue-savings-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accrue-savings-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/accrue-savings/data-license/accrue-savings-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accrue-savings-data-license.yml
created: '2026-09-06'
description: Accrue Savings (legally Accrue Money, Inc., now trading as Accrue at byaccrue.com) is a New York fintech that powers customer loyalty at the payment layer with a branded stored-value wallet merchants embed in their own checkout. Its platform lets brands hold customer funds in a wallet, accept payments over wallet and bank rails, run a rules-driven reward engine, return refunds as closed-loop credit, and let shoppers pre-fund or crowdfund a future purchase. The Accrue Merchant API is a public, JSON:API-shaped OpenAPI 3.1 contract covering wallets, payment intents, payments, users, KYC and identity verification, counterparties and payouts, linked accounts, rewards, gifts, sweepstakes, external transactions and webhooks, with a sandbox environment, mobile SDKs for iOS/Android/React Native/Expo, and embeddable web wallet widgets. Banking services are provided by Cross River Bank, Member FDIC.
finops:
- has_sources: true
  method: derived
  name: Accrue Savings Finops
  primary_unit: ''
  service_category: ''
  slug: accrue-savings-finops
  template: true
image: https://docs.byaccrue.com/img/accrue-logo.svg
layout: provider
modified: '2026-09-06'
name: Accrue Savings
nav: Providers
network: true
overview: 'Accrue Savings publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Banking API, Counterparties API, Counterparty Transfers API, and 15 more. Tagged areas include Company, Payments, Loyalty, Wallets, and Stored Value.


  The Accrue Savings catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Accrue Savings'' developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, changelog, and 32 more developer resources.'
plans:
- name: Accrue Savings Plans Pricing
  plan_count: 0
  slug: accrue-savings-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 1
  name: Accrue Savings Rate Limits
  slug: accrue-savings-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Accrue Savings API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 10
  slug: accrue-savings-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 19.5
      score: 24.7
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 55.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 40
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 57.0
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 58.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/accrue-savings/accrue-savings-2026-10-11T092538.png
security:
- kind: authentication
  name: Accrue Savings Authentication
  slug: accrue-savings-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Accrue Savings Domain Security
  slug: accrue-savings-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Accrue Savings Trust Center
  slug: accrue-savings-trust-center
  summary_line: trust center published
skill_count: 5
skills:
- name: accrue-savings-counterparty-payouts
  slug: accrue-savings-counterparty-payouts
  url: https://artifacts.apis.io/accrue-savings/skills/accrue-savings-counterparty-payouts.md
- name: accrue-savings-onboard-user-kyc
  slug: accrue-savings-onboard-user-kyc
  url: https://artifacts.apis.io/accrue-savings/skills/accrue-savings-onboard-user-kyc.md
- name: accrue-savings-refund-payment
  slug: accrue-savings-refund-payment
  url: https://artifacts.apis.io/accrue-savings/skills/accrue-savings-refund-payment.md
- name: accrue-savings-wallet-checkout
  slug: accrue-savings-wallet-checkout
  url: https://artifacts.apis.io/accrue-savings/skills/accrue-savings-wallet-checkout.md
- name: accrue-savings-webhooks
  slug: accrue-savings-webhooks
  url: https://artifacts.apis.io/accrue-savings/skills/accrue-savings-webhooks.md
slug: accrue-savings
tags:
- Company
- Payments
- Loyalty
- Wallets
- Stored Value
- Rewards
- Banking
- Fintech
- Webhook
- Loyalty & Incentives
website: https://www.byaccrue.com/
---
