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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 24
apis:
- description: A credit platform used by banks and financial institutions in 20+ countries to manage virtually any type of credit, organised around loan origination, loan life cycle and collection. The developer por
  name: Tietoevry Credit Cloud
  slug: tietoevry-credit-cloud
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations for establish and managing account information consent.
  name: TietoEVRY Account consent service API
  phrasing_intents:
  - id: postConsent
    intent: Establish an account information consent
    question: How does a TPP get a bank to let them read my account data?
  - id: getConsent
    intent: Get an account information consent
    question: What accounts, balances and transactions does an established account consent cover?
  - id: deleteConsent
    intent: Revoke an account information consent
    question: How does a TPP revoke an account consent it established?
  - id: consentsGetAuthorizations
    intent: List authorisation sub-resources of a consent
    question: What authorisation sub-resources has a consent been split into?
  - id: consentsStartAuthorization
    intent: Start the authorisation of an account consent
    question: How does an account consent get its authorisation started?
  - id: consentsGetAuthorizationStatus
    intent: Check the authorisation status of a consent
    question: Has the user completed the authorisation for one of my account consents?
  - id: getConsentStatus
    intent: Check the status of an account consent
    question: Is my account information consent still valid or has it been withdrawn?
  - id: postSandboxXs2aV13Consents
    intent: Establish a sandbox account information consent
    question: How do I test account consent in the sandbox?
  phrasing_ops: 35
  slug: tietoevry-account-consent-service-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations for managing account information.
  name: TietoEVRY Account Information Service API
  phrasing_intents:
  - id: getAccounts
    intent: List a bank account's balances
    question: Which bank accounts does a user have access to, with balances?
  - id: getAccount
    intent: Get one bank account's details
    question: What are the details of a single bank account?
  - id: getAccountBalances
    intent: Get a bank account's balance
    question: What is the current balance of a bank account?
  - id: getAccountTransactions
    intent: List a bank account's transactions
    question: What transactions have been posted to a bank account?
  - id: getSandboxXs2aV13Accounts
    intent: List accounts in the sandbox (v1.3)
    question: Can I list all bank accounts for a consent in sandbox using the v1.3 API?
  - id: getSandboxXs2aV13AccountsByAccountId
    intent: Get one account in the sandbox (v1.3)
    question: How do I read a single account details in sandbox with v1.3?
  - id: getSandboxXs2aV13AccountsByAccountIdBalances
    intent: Get a sandbox account's balance
    question: What is the balance of a sandbox account?
  - id: getSandboxXs2aV13AccountsByAccountIdTransactions
    intent: List sandbox account transactions
    question: What transactions are in a sandbox account?
  phrasing_ops: 27
  slug: tietoevry-account-information-service-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations, which are executed for multiple destination providers.
  name: TietoEVRY Aggregated services API
  phrasing_intents:
  - id: aggregatedPreAuth
    intent: Start pre-step SCA for all providers
    question: How do I kick off a pre-step SCA for every provider an end user has selected?
  - id: aggregatedPreAuthOptions
    intent: Check which providers support pre-step SCA
    question: Which of my end user's providers support pre-step SCA?
  - id: getAggregatedAccounts
    intent: List aggregated accounts for an end user
    question: What bank accounts can I see for an end user across all their providers?
  - id: postAggregatedConsents
    intent: Create consent across all providers
    question: How do I get a single consent established with all of an end user's selected providers at once?
  - id: getAggregatedConsentCreationResult
    intent: Check an aggregated consent creation
    question: Has the consent I created for all providers finished yet?
  phrasing_ops: 5
  slug: tietoevry-aggregated-services-api
- baseURL: http://openbanking.api.tieto.com
  baseurl_source: contract
  description: Operations for bulk payments.
  name: TietoEVRY Bulk Payment Initiation Service API
  phrasing_intents:
  - id: getJSONBulkPayment
    intent: Get a bulk payment initiation
    question: What does a bulk payment initiation contain?
  - id: bulkPaymentsGetAuthorizations
    intent: List authorisations for a bulk payment
    question: Which authorisation sub-resources were generated for a bulk payment?
  - id: bulkPaymentsStartAuthorization
    intent: Start authorisation for a bulk payment
    question: How do I start the SCA authorisation for a bulk payment?
  - id: bulkPaymentsGetAuthorizationStatus
    intent: Check authorisation status of a bulk payment
    question: Has the authorisation for a bulk payment been completed?
  - id: getJSONBulkPaymentStatus
    intent: Check a bulk payment's status
    question: Has a bulk payment been accepted or rejected?
  - id: initiateJSONBulkPayment
    intent: Initiate a bulk payment
    question: How do I send a batch of payments to the bank in one initiation?
  phrasing_ops: 6
  slug: tietoevry-bulk-payment-initiation-service-api
- baseURL: http://openbanking.api.tieto.com
  baseurl_source: contract
  description: Operations for managing card account information.
  name: TietoEVRY Card account information service API
  phrasing_intents:
  - id: getCardAccounts
    intent: List card accounts
    question: Which card accounts does the user have access to?
  - id: getCardAccount
    intent: Get a card account's details
    question: What are the details of one card account?
  - id: getCardAccountBalances
    intent: Get a card account's balances
    question: What are the current balances of a card account?
  - id: getCardAccountTransactions
    intent: List a card account's transactions
    question: Can I pull the transaction history for a card account?
  - id: getCardAccountTransaction
    intent: Get one card account transaction
    question: What are the details of a single card transaction?
  phrasing_ops: 5
  slug: tietoevry-card-account-information-service-api
- baseURL: http://openbanking.api.tieto.com
  baseurl_source: contract
  description: Operations for managing card information.
  name: TietoEVRY Card information service API
  phrasing_intents:
  - id: getCards
    intent: List a cardholder's cards
    question: Which cards does a cardholder have access to?
  - id: getCard
    intent: Get details of one card
    question: What are the details of a specific card?
  - id: getCardBalances
    intent: Get a card's balance
    question: What is the current balance on a card?
  - id: getCardTransactions
    intent: Read a card's transaction list
    question: Can I pull the recent transactions on a card I have consent for?
  - id: getCardTransaction
    intent: Get one card transaction
    question: What are the details of a single card transaction?
  phrasing_ops: 5
  slug: tietoevry-card-information-service-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations for receiving funds confirmation.
  name: TietoEVRY Confirmation of Funds Service API
  phrasing_intents:
  - id: getFundsConfirmation
    intent: Ask whether a payee has funds
    question: Can my app check whether a payee actually has funds before sending money?
  - id: postFundsConfirmationConsent
    intent: Consent to confirm funds on accounts
    question: How do I get the user's consent to check funds on their accounts?
  - id: getFundsConfirmationConsent
    intent: Get a funds check consent
    question: What accounts is a funds check consent covering?
  - id: deleteFundsConfirmationConsent
    intent: Revoke a funds check consent
    question: Can I cancel a funds check consent early?
  - id: fundsConfirmationConsentsGetAuthorizations
    intent: List authorizations for a funds check consent
    question: Which authorizations were generated for a funds check consent?
  - id: fundsConfirmationConsentsStartAuthorization
    intent: Start authorizing a funds check consent
    question: How do I start the authorization for a funds check consent?
  - id: fundsConfirmationConsentsGetAuthorizationStatus
    intent: Check the SCA status of a funds check authorization
    question: Has the payer completed SCA for a funds check authorization?
  - id: getFundsConfirmationConsentStatus
    intent: Check a funds check consent's status
    question: Is a funds check consent still valid?
  phrasing_ops: 11
  slug: tietoevry-confirmation-of-funds-service-api
- baseURL: http://openbanking.api.tieto.com
  baseurl_source: contract
  description: Operations for establish and managing confirmation of funds consent.
  name: TietoEVRY Confirmation of Funds Service consent API
  slug: tietoevry-confirmation-of-funds-service-consent-api
- baseURL: https://payments.api.tieto.com/sandbox/v1/sepadd
  baseurl_source: contract
  description: Operation for creditors
  name: TietoEVRY Creditor API
  phrasing_intents:
  - id: verifyCreditorAndAccounts
    intent: Handle creditor and account verification callback
    question: How do I host an endpoint that verifies my creditor and its accounts during a SEPA payment?
  - id: createPayment
    intent: Initiate a SEPA direct debit payment
    question: How do I collect a payment from a debtor's account by direct debit?
  - id: receivePaymentStatus
    intent: Receive SEPA payment status notifications
    question: Where does my system receive updates when a SEPA direct debit payment changes state?
  - id: getPayment
    intent: Get a direct debit payment
    question: What is the current status of a direct debit payment I initiated?
  - id: cancelPayment
    intent: Cancel a direct debit payment
    question: How do I reverse a direct debit payment that was collected by mistake?
  - id: createRefund
    intent: Refund a direct debit payment
    question: How do I refund money to a debtor after a direct debit was collected?
  - id: receiveRefundStatus
    intent: Receive SEPA refund status notifications
    question: Where does my system get notified when a SEPA refund changes state?
  - id: getRefund
    intent: Get a direct debit refund
    question: What is the current status of a refund I requested?
  phrasing_ops: 8
  slug: tietoevry-creditor-api
- baseURL: https://payments.api.tieto.com/sandbox/v1/sepadd
  baseurl_source: contract
  description: Operation for debtors
  name: TietoEVRY Debtor API
  phrasing_intents:
  - id: receiveRefund
    intent: Receive a creditor-initiated refund
    question: How does the debtor system receive a refund initiated by the creditor?
  - id: receivePaymentCharge
    intent: Receive an incoming direct debit
    question: How does the debtor system accept incoming SEPA direct debit payments?
  - id: confirmAvailabilityOfFunds
    intent: Confirm funds before processing a direct debit
    question: How does the debtor confirm funds are available before a direct debit is processed?
  - id: rejectPayment
    intent: Reject an incoming direct debit
    question: How do I reject a direct debit I don't want to pay?
  - id: chargebackPayment
    intent: File a chargeback on a payment
    question: How do I dispute a direct debit as a chargeback?
  - id: receiveChargebackStatus
    intent: Receive a chargeback status callback
    question: How does the debtor get notified of a chargeback's status?
  - id: getChargeback
    intent: Get a chargeback on a payment
    question: What is the status of a chargeback I already filed?
  phrasing_ops: 7
  slug: tietoevry-debtor-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations for managing anonymous End Users.
  name: TietoEVRY End User management API
  phrasing_intents:
  - id: createEndUser
    intent: Create an anonymous end user
    question: How do I create an anonymous user without a name or email?
  - id: deleteEndUser
    intent: Delete an anonymous end user
    question: How do I remove an end user record I no longer need?
  - id: getEndUserProviders
    intent: Get an end user's provider selection
    question: Which providers has an end user selected?
  - id: setEndUserProviders
    intent: Set an end user's provider selection
    question: How do I choose which provider an end user uses?
  phrasing_ops: 4
  slug: tietoevry-end-user-management-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations for payments.
  name: TietoEVRY Payment Initiation Service API
  phrasing_intents:
  - id: getPaymentProducts
    intent: List payment products for a bank
    question: Which payment products can I initiate payments with at a given bank?
  - id: getJSONPayment
    intent: Get a payment initiation
    question: How do I check the details of a payment initiation I started?
  - id: cancelPayment
    intent: Cancel a payment initiation
    question: Can I cancel a payment initiation before it settles?
  - id: paymentsGetAuthorizations
    intent: List authorisations for a payment
    question: Which authorisation steps have been created for a payment?
  - id: paymentsStartAuthorization
    intent: Start authorising a payment
    question: How do I start the SCA authorisation for a payment?
  - id: paymentsGetAuthorizationStatus
    intent: Check a payment authorisation status
    question: Has the SCA authorisation for a payment been completed?
  - id: getJSONPaymentStatus
    intent: Check a payment initiation status
    question: Has my payment been completed yet?
  - id: initiateJSONPayment
    intent: Initiate a payment with JSON
    question: How do I send a payment using a JSON payment instruction?
  phrasing_ops: 34
  slug: tietoevry-payment-initiation-service-api
- baseURL: https://openbanking.api.tieto.com/sandbox
  baseurl_source: contract
  description: Operations for recalling the payments.
  name: TietoEVRY Payment Recall Initiation Service API
  phrasing_intents:
  - id: getJSONPaymentRecall
    intent: Get a payment recall request
    question: What does a payment recall request contain?
  - id: recallpaymentsGetAuthorizations
    intent: List authorisations for a payment recall
    question: Which authorisations were created for a recall?
  - id: PaymentRecallStartAuthorization
    intent: Start authorisation for a payment recall
    question: How do I start the SCA authorisation for a payment recall?
  - id: PaymentRecallGetAuthorizationStatus
    intent: Check a payment recall authorisation
    question: Has the payer authorised the recall yet?
  - id: getJSONPaymentRecallStatus
    intent: Check a payment recall status
    question: Has a payment recall been completed?
  - id: initiateJSONPaymentsRecall
    intent: Initiate a payment recall with JSON
    question: How do I ask the bank to recall a payment?
  phrasing_ops: 6
  slug: tietoevry-payment-recall-initiation-service-api
- baseURL: https://openbanking.api.tieto.com
  baseurl_source: contract
  description: Operations for periodic payments.
  name: TietoEVRY Periodic Payment Initiation Service API
  phrasing_intents:
  - id: getJSONPeriodicPayment
    intent: Get a periodic payment's details
    question: What are the details of a periodic payment I set up?
  - id: deletePeriodicPayment
    intent: Delete a periodic payment object
    question: Can I delete a periodic payment object I no longer need?
  - id: periodicPaymentsGetAuthorizations
    intent: List authorisation sub-resources of a periodic payment
    question: Which authorisations were generated for a periodic payment?
  - id: periodicPaymentsStartAuthorization
    intent: Start authorisation for a periodic payment
    question: How do I kick off SCA for a standing order?
  - id: periodicPaymentsGetAuthorizationStatus
    intent: Check the SCA status of a periodic payment authorisation
    question: Has the SCA for a periodic payment been completed?
  - id: getJSONPeriodicPaymentStatus
    intent: Check a periodic payment's status
    question: Has a periodic payment been executed yet?
  - id: initiateJSONPeriodicPayment
    intent: Initiate a periodic payment
    question: How do I set up a standing order for a creditor?
  phrasing_ops: 7
  slug: tietoevry-periodic-payment-initiation-service-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Operations for establishing Pre-step SCA
  name: TietoEVRY Pre-step SCA service API
  phrasing_intents:
  - id: preAuth
    intent: Start a pre-step SCA for a payment
    question: How do I start a pre-step SCA for a payment before the actual transaction?
  - id: preAuthOptions
    intent: Check if pre-step SCA is supported
    question: Does a provider support pre-step SCA before I send the real transaction?
  phrasing_ops: 2
  slug: tietoevry-pre-step-sca-service-api
- baseURL: https://aggregation.api.tieto.com
  baseurl_source: contract
  description: Retrieve information about providers.
  name: TietoEVRY Provider information API
  phrasing_intents:
  - id: getProviders
    intent: List providers available to the API key
    question: Which payment providers can I access with my API key?
  - id: getProvider
    intent: Get information about one payment provider
    question: What details are available for a specific payment provider?
  phrasing_ops: 2
  slug: tietoevry-provider-information-api
- baseURL: https://openbanking.api.tieto.com/sandbox
  baseurl_source: contract
  description: Operations to request for payments.
  name: TietoEVRY Request to pay Initiation Service API
  phrasing_intents:
  - id: getJSONPaymentRequest
    intent: Get a request for payment
    question: What does a request for payment contain?
  - id: requesttopayGetAuthorizations
    intent: List authorisations for a payment request
    question: Which authorisations were created for a payment request?
  - id: PaymentRecallStartAuthorization
    intent: Start authorisation for a payment request
    question: How do I start the authorisation process for a payment request?
  - id: RequestToPayGetAuthorizationStatus
    intent: Check the SCA status of a payment authorisation
    question: Has the user passed SCA for a payment request?
  - id: getJSONRequestToPayStatus
    intent: Check the status of a payment request
    question: Has a payment request been processed yet?
  - id: initiateJSONRequestToPay
    intent: Request a payment with a JSON instruction
    question: How do I request a payment from a payer?
  phrasing_ops: 6
  slug: tietoevry-request-to-pay-initiation-service-api
- baseURL: https://openbanking.api.tieto.com
  baseurl_source: contract
  description: Signing Baskets Service
  name: TietoEVRY Signing Baskets Service API
  phrasing_intents:
  - id: getSigningBasket
    intent: Get a signing basket's details
    question: What is the status of a signing basket I created?
  - id: signingBasketsGetAuthorizations
    intent: List authorisations in a signing basket
    question: Which authorisation sub-resources were generated for a signing basket?
  - id: signingBasketsStartAuthorization
    intent: Start authorisation for a signing basket
    question: How do I kick off the SCA authorisation for a signing basket?
  - id: signingBasketsGetAuthorizationStatus
    intent: Check a signing basket authorisation's status
    question: Has the SCA authorisation for a signing basket been completed?
  - id: getSigningBasketStatus
    intent: Check a signing basket's status
    question: Is my signing basket ready for authorisation?
  - id: initiateSigningBasket
    intent: Create a signing basket
    question: How do I create a signing basket to bundle payments or consents?
  phrasing_ops: 6
  slug: tietoevry-signing-baskets-service-api
- baseURL: https://openbanking.api.tieto.com/sandbox
  baseurl_source: contract
  description: Operations to create subscription.
  name: TietoEVRY Subscription Initiation Service API
  phrasing_intents:
  - id: getJSONSubscriptionStatus
    intent: Check a request-to-pay subscription
    question: Has the bank received the payment request I sent for a subscription?
  - id: initiateJSONSubscription
    intent: Request a payment for a subscription
    question: How do I ask the bank to pay a recurring subscription?
  phrasing_ops: 2
  slug: tietoevry-subscription-initiation-service-api
- baseURL: https://openbanking.api.tietoevry.com
  baseurl_source: declared
  description: Operations for managing user roles.
  name: TietoEVRY User Roles service API
  phrasing_intents:
  - id: listUserRoles
    intent: List user roles defined for the bank
    question: Which user roles are defined for our bank?
  - id: getUserRole
    intent: Get a user role's details
    question: What are the details of a specific user role?
  phrasing_ops: 2
  slug: tietoevry-user-roles-service-api
- baseURL: https://openbanking.api.tietoevry.com
  baseurl_source: declared
  description: Operations for managing users.
  name: TietoEVRY Users service API
  phrasing_intents:
  - id: listUsers
    intent: List users in the bank
    question: Which users are defined for the bank?
  - id: createUser
    intent: Create a user
    question: How do I add a new user to the bank?
  - id: getUser
    intent: Get a user's details
    question: What are the details of a specific user?
  - id: editUser
    intent: Edit a user
    question: How do I update an existing user's details?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the bank?
  phrasing_ops: 5
  slug: tietoevry-users-service-api
artifact_total: 32
asyncapis:
- description: ''
  name: Tietoevry Sepa Direct Debit Webhooks
  slug: tietoevry-sepa-direct-debit-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tietoevry/capabilities/tietoevry-capability-edges.yml
  title: TietoEVRY Business Capability Map
  type: CapabilityMap
  url: capabilities/tietoevry-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tietoevry/overlays/tietoevry-tieto-xs2a-accounts-v1-3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tietoevry-tieto-xs2a-accounts-v1-3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tietoevry/overlays/tietoevry-tieto-xs2a-payments-v1-3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tietoevry-tieto-xs2a-payments-v1-3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tietoevry/overlays/tietoevry-openbanking-xs2a-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tietoevry-openbanking-xs2a-swagger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tietoevry/overlays/tietoevry-financial-api-aggregation-swagger-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tietoevry-financial-api-aggregation-swagger-overlay.yaml
- group: other
  href: https://artifacts.apis.io/tietoevry/overlays/tietoevry-sepa-direct-debit-api-gateway-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tietoevry-sepa-direct-debit-api-gateway-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tietoevry/security/tietoevry-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tietoevry-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tietoevry/authentication/tietoevry-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tietoevry-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tietoevry.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.tietoevry.com/
- group: docs
  title: ''
  type: Documentation
  url: https://openbanking.api.tietoevry.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://openbanking.api.tietoevry.com/documentation/xs2a
- group: start
  title: ''
  type: GettingStarted
  url: https://openbanking.api.tietoevry.com/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://openbanking.api.tietoevry.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://openbanking.api.tietoevry.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://openbanking.api.tietoevry.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://openbanking.api.tietoevry.com/faq
- group: other
  title: ''
  type: Glossary
  url: https://openbanking.api.tietoevry.com/documentation/glossary
- group: company
  title: ''
  type: Blog
  url: https://www.tieto.com/en/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tietoevry
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tietoevry.com/en/legal-notice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tietoevry.com/en/privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tietoevry
- group: build
  href: https://artifacts.apis.io/tietoevry/packages/tietoevry-packages.yml
  title: ''
  type: Packages
  url: packages/tietoevry-packages.yml
- group: agent
  href: https://artifacts.apis.io/tietoevry/llms/tietoevry-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tietoevry-llms.txt
- group: design
  href: https://artifacts.apis.io/tietoevry/conformance/tietoevry-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tietoevry-conformance.yml
- group: design
  href: https://artifacts.apis.io/tietoevry/errors/tietoevry-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tietoevry-problem-types.yml
- group: build
  href: https://artifacts.apis.io/tietoevry/errors/tietoevry-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/tietoevry-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/tietoevry/lifecycle/tietoevry-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tietoevry-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/tietoevry/sandbox/tietoevry-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tietoevry-sandbox.yml
- group: design
  href: https://artifacts.apis.io/tietoevry/conventions/tietoevry-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tietoevry-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tietoevry/changelog/tietoevry-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tietoevry-changelog.yml
- group: design
  href: https://artifacts.apis.io/tietoevry/data-model/tietoevry-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tietoevry-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tietoevry/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/tietoevry/plans/tietoevry-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tietoevry-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tietoevry/rate-limits/tietoevry-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tietoevry-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tietoevry/terms/tietoevry-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tietoevry-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tietoevry/privacy/tietoevry-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tietoevry-privacy-policy.yml
created: '2026-09-02'
description: 'TietoEVRY (Tietoevry Corporation, listed as TIETO on Nasdaq Helsinki and Stockholm, rebranded to "Tieto" in 2026) is a Nordic software and technology company of roughly 14,000 people operating in 20+ countries, serving banking, healthcare, public sector and industry. Its public API surface is published by the banking business (Tieto Banktech / Tietoevry Banking) through the Tietoevry Banking API Hub at api.tietoevry.com, which fronts three developer portals: an Open Banking PSD2/XS2A platform built on the Berlin Group NextGenPSD2 framework with a free self-service sandbox, a Financial API Aggregation service offering one integration to Nordic and Baltic banks, and a Credit Cloud platform for loan origination and loan life-cycle management. 24 machine-readable Swagger 2.0 / OpenAPI 3.0 contracts covering 211 operations are published unauthenticated from the Open Banking and Aggregation portals, including account information, payment initiation, confirmation of funds, bulk and
  periodic payments, payment recall, request-to-pay, signing baskets, virtual account management, card account information and a SEPA Direct Debits gateway with a webhook event-notification surface.'
finops:
- has_sources: true
  method: derived
  name: TietoEVRY Finops
  primary_unit: ''
  service_category: ''
  slug: tietoevry-finops
  template: true
image: https://www.tieto.com/images/tieto-logo.svg
layout: provider
modified: '2026-09-02'
name: TietoEVRY
nav: Providers
network: true
overview: 'TietoEVRY publishes 24 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account consent service API, Account Information Service API, Aggregated services API, and 19 more. Tagged areas include Company, Banking, Open Banking, PSD2, and XS2A.


  The TietoEVRY catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  TietoEVRY''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, engineering blog, and 31 more developer resources.'
plans:
- name: TietoEVRY Plans Pricing
  plan_count: 0
  slug: tietoevry-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 1
  name: TietoEVRY Rate Limits
  slug: tietoevry-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: TietoEVRY API Rules
  rule_count: 57
  severity_counts:
    error: 34
    hint: 0
    info: 7
    warn: 16
  slug: tietoevry-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 20.4
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.36
  coverage:
    artifact_dirs: 34
    catalog_earned: 47.5
    catalog_earned_first_party: 8.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 30.9
    contract_governance: 31.8
    contract_quality: 55.1
    developer_ergonomics: 43.6
    discoverability: 69.6
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    conformance: first-party
    contracts:
      callable: 90.5
      derived: 0
      marker_coverage: 19.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: eidas
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tietoevry/tietoevry-2026-10-11T130940.png
security:
- kind: authentication
  name: TietoEVRY Authentication
  slug: tietoevry-authentication
  summary_line: apiKey/openIdConnect/mutualTLS · 7 schemes
- kind: domain-security
  name: TietoEVRY Domain Security
  slug: tietoevry-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: tietoevry-initiate-payment
  slug: tietoevry-initiate-payment
  url: https://artifacts.apis.io/tietoevry/skills/tietoevry-initiate-payment.md
- name: tietoevry-read-account-data
  slug: tietoevry-read-account-data
  url: https://artifacts.apis.io/tietoevry/skills/tietoevry-read-account-data.md
- name: tietoevry-reverse-sepa-direct-debit
  slug: tietoevry-reverse-sepa-direct-debit
  url: https://artifacts.apis.io/tietoevry/skills/tietoevry-reverse-sepa-direct-debit.md
slug: tietoevry
tags:
- Company
- Banking
- Open Banking
- PSD2
- XS2A
- Berlin Group
- Payments
- SEPA
- Account Information
- Financial Services
- Aggregation
- Credit
- Fintech
- Nordic
- Finland
website: https://www.tietoevry.com/en/
---
