---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: dLocal Agentic Access
  operation_count: 34
  slug: dlocal-agentic-access
  summary_line: 34 operations · 18 acting
api_count: 4
apis:
- description: Distribute funds globally with multi-currency support and local compliance across 60+ emerging market countries. Includes payout submission and retrieval, balance checking, quote generation for curren
  name: dLocal Payouts API
  slug: dlocal-payouts-api-2
- description: Complete solution for marketplaces and platforms with automated account onboarding, KYC information handling, bank account management, transfer operations, and account status and balance queries.
  name: dLocal Platforms API
  slug: dlocal-platforms-api
- description: Identity verification and document management API supporting verification creation and retrieval, document management, and status updates for compliance workflows across emerging markets.
  name: dLocal Verification API
  slug: dlocal-verification-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Platform sub-account management
  name: dLocal Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Onboard a new sub-account
    question: How do I onboard a new seller or participant to my platform?
  - id: getAccount
    intent: Get a sub-account's status
    question: Is a sub-account onboarding complete and ready to receive funds?
  - id: getAccountBalance
    intent: Get a sub-account's balance
    question: How much money is available in a sub-account?
  phrasing_ops: 3
  slug: dlocal-accounts-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Query account balances
  name: dLocal Balance API
  phrasing_intents:
  - id: getBalance
    intent: Check my account balance
    question: What is my current balance in each currency?
  phrasing_ops: 1
  slug: dlocal-balance-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Bank account registration and management
  name: dLocal Bank Accounts API
  phrasing_intents:
  - id: addBankAccount
    intent: Register a bank account for settlements
    question: How do I add a bank account so a sub-account can receive settlements?
  - id: listBankAccounts
    intent: List a platform sub-account's bank accounts
    question: Which bank accounts are registered for a sub-account?
  - id: deleteBankAccount
    intent: Remove a registered bank account
    question: Can I remove a bank account from a platform sub-account?
  phrasing_ops: 3
  slug: dlocal-bank-accounts-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Manage chargeback disputes
  name: dLocal Chargebacks API
  phrasing_intents:
  - id: getChargeback
    intent: Get a chargeback
    question: What evidence did the cardholder provide in a chargeback?
  - id: uploadChargebackDispute
    intent: Upload evidence to dispute a chargeback
    question: How do I fight a chargeback by submitting proof?
  phrasing_ops: 2
  slug: dlocal-chargebacks-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Document upload and management
  name: dLocal Documents API
  phrasing_intents:
  - id: uploadVerificationDocument
    intent: Upload a document for a verification
    question: How do I upload a passport or ID for a user's verification?
  - id: listVerificationDocuments
    intent: List documents submitted for a verification
    question: Which documents has a user submitted for a verification request?
  phrasing_ops: 2
  slug: dlocal-documents-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Know Your Customer verification
  name: dLocal KYC API
  phrasing_intents:
  - id: submitKyc
    intent: Submit KYC documentation for a sub-account
    question: How do I upload KYC documents for a sub-account?
  - id: getKycStatus
    intent: Check a sub-account's KYC status
    question: Has my sub-account passed KYC verification?
  phrasing_ops: 2
  slug: dlocal-kyc-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Query available local payment methods
  name: dLocal Payment Methods API
  phrasing_intents:
  - id: searchPaymentMethods
    intent: List payment methods available in a country
    question: Which payment methods can I accept in a given country?
  phrasing_ops: 1
  slug: dlocal-payment-methods-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Create and manage payment transactions
  name: dLocal Payments API
  phrasing_intents:
  - id: createPayment
    intent: Pay with a saved card or token
    question: How do I charge a customer's saved card in a country like Brazil?
  - id: createSecurePayment
    intent: Pay with raw card data
    question: How do I charge a card number and CVV myself instead of using a token?
  - id: getPayment
    intent: Check a payment's status
    question: Has a specific payment been completed yet?
  - id: getPaymentByOrderId
    intent: Find a payment by my order ID
    question: Can I look up a payment using the order ID I sent to the customer?
  - id: cancelPayment
    intent: Cancel a pending payment
    question: Can I cancel a payment that hasn't been completed yet?
  phrasing_ops: 5
  slug: dlocal-payments-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Submit and manage disbursements
  name: dLocal Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Submit a payout to a recipient
    question: How do I send money to a freelancer in a country with local payout methods?
  - id: getPayout
    intent: Get a payout's status and details
    question: Has my payout been processed yet?
  - id: getPayoutByRequestId
    intent: Find a payout by my own request ID
    question: Can I look up a payout using the request ID I assigned?
  - id: cancelPayout
    intent: Cancel a pending payout
    question: Can I cancel a payout that hasn't been processed yet?
  - id: releasePayout
    intent: Release a payout held for review
    question: How do I release a payout that was held for compliance review?
  phrasing_ops: 5
  slug: dlocal-payouts-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Reverse payment transactions
  name: dLocal Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a card payment?
  - id: getRefund
    intent: Get a refund
    question: What are the details of a refund?
  phrasing_ops: 2
  slug: dlocal-refunds-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Card tokenization operations
  name: dLocal Tokens API
  phrasing_intents:
  - id: createToken
    intent: Tokenize a card for future payments
    question: How do I tokenize a card so I can charge it later without storing the raw number?
  phrasing_ops: 1
  slug: dlocal-tokens-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Fund transfers between accounts
  name: dLocal Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Transfer funds to a sub-account
    question: How do I move money from my platform account to a sub-account?
  - id: getTransfer
    intent: Check a transfer's status
    question: Has my transfer to a sub-account been processed?
  phrasing_ops: 2
  slug: dlocal-transfers-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Identity verification requests
  name: dLocal Verifications API
  phrasing_intents:
  - id: createVerification
    intent: Start an identity verification
    question: How do I start a payout hold verification for a customer?
  - id: getVerification
    intent: Check a verification's status
    question: Has a customer's verification been approved yet?
  - id: updateVerificationStatus
    intent: Approve or reject a verification
    question: How do I approve a verification during compliance review?
  phrasing_ops: 3
  slug: dlocal-verifications-api
- baseURL: https://api.dlocal.com
  baseurl_source: declared
  description: Foreign exchange rate queries
  name: dLocal Currency API
  phrasing_intents:
  - id: getFxRate
    intent: Get a foreign exchange rate between currencies
    question: How many local currency units is one US dollar worth in a given country?
  - id: createFxQuote
    intent: Generate a payout exchange quote
    question: Can I lock in an exchange rate for a payout before sending it?
  phrasing_ops: 2
  slug: dlocal-currency-api
arazzos:
- description: Authorize a card transaction, confirm the authorization, then capture the funds.
  name: dLocal Authorize and Capture Payment
  slug: dlocal-authorize-and-capture-payment-workflow
- description: Create an alternative payment, check its status, and cancel it while it is still PENDING.
  name: dLocal Cancel Pending Payment
  slug: dlocal-cancel-pending-payment-workflow
- description: Create a KYC verification, confirm it persisted, then branch on its status to resolve it or list documents.
  name: dLocal Create and Resolve KYC Verification
  slug: dlocal-create-and-resolve-kyc-verification-workflow
- description: Discover a supported payment method, create a payment, then poll its status until it settles.
  name: dLocal Create Payment and Confirm Status
  slug: dlocal-create-payment-and-confirm-status-workflow
- description: Enroll a payer for Pix Automatico, confirm the enrollment is ACTIVE, then place the first recurring charge.
  name: dLocal Enroll and Charge Recurring
  slug: dlocal-enroll-and-charge-recurring-workflow
- description: Preview the exchange rate for a corridor, then create a payment in the local currency.
  name: dLocal FX Preview and Pay
  slug: dlocal-fx-preview-and-pay-workflow
- description: Create a payout, review it, then release or cancel it while it is HELD.
  name: dLocal Hold and Release Payout
  slug: dlocal-hold-and-release-payout-workflow
- description: Confirm a payment, list all refunds raised against it, then retrieve one refund in detail.
  name: dLocal List and Inspect Payment Refunds
  slug: dlocal-list-payment-refunds-workflow
- description: Add a bank account to a sub-merchant, list the account's bank accounts, then remove it.
  name: dLocal Manage Account Bank Accounts
  slug: dlocal-manage-account-bank-accounts-workflow
- description: Create a platform sub-merchant account, attach a bank account, then confirm KYC and balance.
  name: dLocal Onboard Sub-Merchant Account
  slug: dlocal-onboard-submerchant-account-workflow
- description: Check balance, lock an FX quote, request a payout against the quote, then confirm its status.
  name: dLocal Quote and Request Payout
  slug: dlocal-quote-and-request-payout-workflow
- description: Confirm a payment is PAID, issue a refund against it, then verify the refund status.
  name: dLocal Refund Payment and Confirm
  slug: dlocal-refund-payment-and-confirm-workflow
- description: Check the source account balance, transfer funds to another account, then confirm the transfer.
  name: dLocal Settle Transfer Between Accounts
  slug: dlocal-settle-transfer-between-accounts-workflow
- description: Create a payment, simulate a chargeback against it in sandbox, then inspect the chargeback and its status.
  name: dLocal Simulate and Inspect Chargeback
  slug: dlocal-simulate-and-inspect-chargeback-workflow
- description: Tokenize a card, then charge the token in a card payment.
  name: dLocal Tokenize Card and Charge
  slug: dlocal-tokenize-card-and-charge-workflow
artifact_total: 89
asyncapis:
- description: ''
  name: Dlocal Webhooks
  slug: dlocal-webhooks
collections:
- collection_type: open
  name: dLocal Payins Accounts API
  slug: open-dlocal-accounts-api
- collection_type: open
  name: dLocal Payins Accounts Balance API
  slug: open-dlocal-balance-api
- collection_type: open
  name: dLocal Payins Accounts Bank Accounts API
  slug: open-dlocal-bank-accounts-api
- collection_type: open
  name: dLocal Payins Accounts Chargebacks API
  slug: open-dlocal-chargebacks-api
- collection_type: open
  name: dLocal Payins Accounts Currency API
  slug: open-dlocal-currency-api
- collection_type: open
  name: dLocal Payins Accounts Documents API
  slug: open-dlocal-documents-api
- collection_type: open
  name: dLocal Payins Accounts KYC API
  slug: open-dlocal-kyc-api
- collection_type: open
  name: dLocal Payins Accounts Payment Methods API
  slug: open-dlocal-payment-methods-api
- collection_type: open
  name: dLocal Payins Accounts Payments API
  slug: open-dlocal-payments-api
- collection_type: open
  name: dLocal Payins Accounts Payouts API
  slug: open-dlocal-payouts-api
- collection_type: open
  name: dLocal Payins Accounts Refunds API
  slug: open-dlocal-refunds-api
- collection_type: open
  name: dLocal Payins Accounts Tokens API
  slug: open-dlocal-tokens-api
- collection_type: open
  name: dLocal Payins Accounts Transfers API
  slug: open-dlocal-transfers-api
- collection_type: open
  name: dLocal Payins Accounts Verifications API
  slug: open-dlocal-verifications-api
common:
- group: build
  href: https://artifacts.apis.io/dlocal/errors/dlocal-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/dlocal-decline-codes.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dlocal.com/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dlocal.com/legal/privacy-notice/
- group: design
  href: https://artifacts.apis.io/dlocal/rules/dlocal-rules.yml
  title: ''
  type: Spectral
  url: rules/dlocal-rules.yml
- group: design
  href: https://artifacts.apis.io/dlocal/rules/dlocal-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/dlocal-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/dlocal/json-ld/dlocal-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dlocal-context.jsonld
- group: design
  href: https://artifacts.apis.io/dlocal/vocabulary/dlocal-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dlocal-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dlocal/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/dlocal/asyncapi/dlocal-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/dlocal-webhooks.yml
- group: design
  href: https://artifacts.apis.io/dlocal/data-model/dlocal-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dlocal-data-model.yml
- group: start
  href: https://artifacts.apis.io/dlocal/sandbox/dlocal-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/dlocal-sandbox.yml
- group: design
  href: https://artifacts.apis.io/dlocal/errors/dlocal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dlocal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dlocal/conformance/dlocal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dlocal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dlocal/llms/dlocal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dlocal-llms.txt
- group: agent
  href: https://artifacts.apis.io/dlocal/mcp/dlocal-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dlocal-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dlocal/well-known/dlocal-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dlocal-support-security.txt
- group: auth
  href: https://artifacts.apis.io/dlocal/well-known/dlocal-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dlocal-intercom-security.txt
- group: auth
  href: https://artifacts.apis.io/dlocal/well-known/dlocal-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dlocal-help-security.txt
- group: auth
  href: https://artifacts.apis.io/dlocal/well-known/dlocal-api-intercom-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dlocal-api-intercom-help-security.txt
- group: agent
  href: https://artifacts.apis.io/dlocal/well-known/dlocal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dlocal-well-known.yml
- group: other
  href: https://artifacts.apis.io/dlocal/hosts/dlocal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dlocal-hosts.yml
- group: build
  href: https://artifacts.apis.io/dlocal/integrations/dlocal-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/dlocal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/dlocal/vendors/dlocal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dlocal-vendors.yml
- group: other
  href: https://artifacts.apis.io/dlocal/capabilities/dlocal-capability-edges.yml
  title: dLocal Business Capability Map
  type: CapabilityMap
  url: capabilities/dlocal-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-cancel-pending-payment-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-cancel-pending-payment-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-create-and-resolve-kyc-verification-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-create-and-resolve-kyc-verification-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-create-payment-and-confirm-status-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-create-payment-and-confirm-status-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-fx-preview-and-pay-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-fx-preview-and-pay-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-hold-and-release-payout-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-hold-and-release-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-manage-account-bank-accounts-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-manage-account-bank-accounts-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-onboard-submerchant-account-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-onboard-submerchant-account-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-quote-and-request-payout-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-quote-and-request-payout-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-refund-payment-and-confirm-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-refund-payment-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-settle-transfer-between-accounts-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-settle-transfer-between-accounts-workflow.yml
- group: design
  href: https://artifacts.apis.io/dlocal/arazzo/dlocal-tokenize-card-and-charge-workflow.yml
  title: ''
  type: Arazzo
  url: arazzo/dlocal-tokenize-card-and-charge-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://dlocal.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.dlocal.com/reference/api
- group: auth
  title: ''
  type: Compliance
  url: https://docs.dlocal.com/docs/pci-compliance
- group: build
  title: ''
  type: SDKs
  url: https://docs.dlocal.com/reference/postman-api-collection
- group: start
  title: ''
  type: Signup
  url: https://dlocal.com/contact-sales/
- group: other
  title: ''
  type: Resources
  url: https://dlocal.com/careers/
- group: company
  title: ''
  type: Newsletter
  url: https://dlocal.com/press-releases/
- group: other
  title: ''
  type: Resources
  url: https://investor.dlocal.com/
- group: operate
  title: ''
  type: Support
  url: http://intercom.help/end-user-team-faqs/en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dlocal
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/dlocal-direct-ios-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/dlocal-direct-android-sdk
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/mobile-checkout-sdk-ios
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/mobile-checkout-sdk-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/web-drop-in-sdk-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/data-collector-sdk-ios
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/data-collector-sdk-android
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/dlocal-data-collector-capacitor-plugin
- group: build
  title: ''
  type: SDKs
  url: https://github.com/dlocal/dlocal-direct-js-native-integration
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/dlocal/smart-fields-examples
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/dlocal/Starter-Code-Examples
- group: build
  title: ''
  type: SDKs
  url: https://docs.dlocal.com/reference/including-dlocaljs
- group: other
  title: ''
  type: Troubleshooting
  url: https://docs.dlocal.com/reference/troubleshooting-integration
- group: other
  title: ''
  type: Troubleshooting
  url: https://docs.dlocal.com/reference/troubleshooting-signature
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.dlocal.com/reference/http-errors-payments
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.dlocal.com/reference/http-errors-refunds
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.dlocal.com/reference/http-errors-cards
- group: design
  title: ''
  type: ErrorCodes
  url: https://docs.dlocal.com/reference/error-codes-payouts-v3
- group: design
  href: https://artifacts.apis.io/dlocal/rules/dlocal-rules.yml
  title: ''
  type: SpectralRules
  url: rules/dlocal-rules.yml
- group: agent
  href: https://artifacts.apis.io/dlocal/agentic-access/dlocal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dlocal-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dlocal/security/dlocal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dlocal-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dlocal/authentication/dlocal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dlocal-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.dlocal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.dlocal.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.dlocal.com/docs/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.dlocal.com/reference/payins-security
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/dlocal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dlocal
- group: company
  title: ''
  type: Blog
  url: https://www.dlocal.com/blog/
- group: operate
  title: ''
  type: StatusPage
  url: https://dlocal.statuspage.io/
- group: other
  title: ''
  type: X
  url: https://twitter.com/dLocalPayments
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/dlocal-dev
- group: commercial
  href: https://artifacts.apis.io/dlocal/plans/dlocal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dlocal-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/dlocal/finops/dlocal-finops.yml
  title: ''
  type: FinOps
  url: finops/dlocal-finops.yml
- group: other
  href: https://artifacts.apis.io/dlocal/compliance/dlocal-compliance.yml
  title: ''
  type: Attestations
  url: compliance/dlocal-compliance.yml
created: '2026-06-13'
description: dLocal is an emerging markets payment platform that enables global merchants to accept and disburse local payment methods and currencies through a single REST API. The platform covers 60+ countries across Africa, Asia, and Latin America, providing payins, payouts, and platform-as-a-service capabilities with 1,000+ local payment methods including cards, cash, bank transfers, mobile money, and eWallets.
examples:
- key_count: 4
  name: Create Payment
  slug: create-payment
- key_count: 4
  name: Create Payout
  slug: create-payout
finops:
- has_sources: false
  method: generated
  name: dLocal Finops
  primary_unit: ''
  service_category: ''
  slug: dlocal-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dlocal.png
json_schemas:
- name: Account
  property_count: 9
  slug: dlocal-account
- name: Balance
  property_count: 4
  slug: dlocal-balance
- name: BankAccountRecord
  property_count: 9
  slug: dlocal-bank-account-record
- name: BankAccountRequest
  property_count: 6
  slug: dlocal-bank-account-request
- name: Chargeback
  property_count: 10
  slug: dlocal-chargeback
- name: CreateAccountRequest
  property_count: 8
  slug: dlocal-create-account-request
- name: CreatePaymentRequest
  property_count: 23
  slug: dlocal-create-payment-request
- name: CreatePayoutRequest
  property_count: 13
  slug: dlocal-create-payout-request
- name: CreateRefundRequest
  property_count: 10
  slug: dlocal-create-refund-request
- name: CreateTransferRequest
  property_count: 5
  slug: dlocal-create-transfer-request
- name: CreateVerificationRequest
  property_count: 6
  slug: dlocal-create-verification-request
- name: DocumentRecord
  property_count: 7
  slug: dlocal-document-record
- name: DocumentUploadRequest
  property_count: 4
  slug: dlocal-document-upload-request
- name: FxQuote
  property_count: 7
  slug: dlocal-fx-quote
- name: KycRequest
  property_count: 2
  slug: dlocal-kyc-request
- name: KycStatus
  property_count: 3
  slug: dlocal-kyc-status
- name: PaymentMethod
  property_count: 5
  slug: dlocal-payment-method
- name: Payment
  property_count: 18
  slug: dlocal-payment
- name: Payout
  property_count: 13
  slug: dlocal-payout
- name: Refund
  property_count: 12
  slug: dlocal-refund
- name: Transfer
  property_count: 8
  slug: dlocal-transfer
- name: Verification
  property_count: 11
  slug: dlocal-verification
- name: dLocal Payment
  property_count: 16
  slug: payment
- name: dLocal Payout
  property_count: 13
  slug: payout
jsonld:
- class_count: 2
  name: Dlocal Context
  property_count: 56
  slug: dlocal-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dlocal.com over HTTP; 1 tool listed.
  name: dLocal MCP Server
  slug: dlocal
modified: '2026-06-13'
name: dLocal
nav: Providers
network: true
overview: 'dLocal publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Accounts API, Balance API, Bank Accounts API, and 14 more. Tagged areas include Payments, Emerging Markets, Pay-In, Payouts, and Fintech.


  The dLocal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  dLocal''s developer surface includes sandbox, developer portal, API reference, signup flow, support, code examples, authentication, and 73 more developer resources.'
plans:
- name: dLocal Plans Pricing
  plan_count: 1
  slug: dlocal-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: dLocal Rate Limits
  slug: dlocal-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: dLocal — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: dlocal-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: dLocal API Rules
  rule_count: 6
  severity_counts:
    error: 5
    hint: 2
    info: 0
    warn: 6
  slug: dlocal-rules
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.33
  coverage:
    artifact_dirs: 40
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 45.5
    contract_quality: 71.5
    developer_ergonomics: 73.8
    discoverability: 90.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - latin-america
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dlocal/dlocal-2026-06-20T180058.png
security:
- kind: authentication
  name: dLocal Authentication
  slug: dlocal-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: dLocal Domain Security
  slug: dlocal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 6
skills:
- name: dlocal-chargeback-dispute
  slug: dlocal-chargeback-dispute
  url: https://artifacts.apis.io/dlocal/skills/dlocal-chargeback-dispute.md
- name: dlocal-create-account-and-check-balance
  slug: dlocal-create-account-and-check-balance
  url: https://artifacts.apis.io/dlocal/skills/dlocal-create-account-and-check-balance.md
- name: dlocal-create-retrieve-cancel-payment
  slug: dlocal-create-retrieve-cancel-payment
  url: https://artifacts.apis.io/dlocal/skills/dlocal-create-retrieve-cancel-payment.md
- name: make-payment
  slug: dlocal-make-payment
  url: https://artifacts.apis.io/dlocal/skills/dlocal-make-payment.md
- name: dlocal-payout-create-and-retrieve
  slug: dlocal-payout-create-and-retrieve
  url: https://artifacts.apis.io/dlocal/skills/dlocal-payout-create-and-retrieve.md
- name: dlocal-refunds-create-and-retrieve
  slug: dlocal-refunds-create-and-retrieve
  url: https://artifacts.apis.io/dlocal/skills/dlocal-refunds-create-and-retrieve.md
slug: dlocal
tags:
- Payments
- Emerging Markets
- Pay-In
- Payouts
- Fintech
- Latin America
- Africa
- Asia
- Local Payment Methods
- Payment Processing
- Cross-Border Payments
website: https://www.dlocal.com/
---
