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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 1
  name: Algbra Agentic Access
  operation_count: 61
  slug: algbra-agentic-access
  summary_line: 61 operations · 29 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Algbra's UK Open Banking Payment Initiation (PIS) dedicated interface under the OBIE Read/Write Standard v3.1.8, allowing authorised PISP Third Party Providers to initiate payments on a customer's beh
  name: Algbra Payment Initiation API (PIS)
  slug: algbra-payment-initiation-api
- description: Algbra's UK Open Banking Confirmation of Funds (CBPII) dedicated interface under the OBIE Read/Write Standard v3.1.8, allowing authorised CBPII Third Party Providers to confirm the availability of fun
  name: Algbra Confirmation of Funds API (CBPII)
  slug: algbra-confirmation-of-funds-api
- description: Algbra Labs' first-party Partner Banking (Banking-as-a-Service) API for B2B partners, covering customer onboarding and compliance checks, primary and virtual accounts, card issuing, internal/inbound/o
  name: Algbra Partner Banking API
  slug: algbra-partner-banking-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Accounts API from Algbra — 2 operation(s) for accounts.
  name: Algbra Accounts API
  phrasing_intents:
  - id: AccountController_createPrimaryAccount
    intent: Create a primary account
    question: How do I open a primary account for a customer?
  - id: AccountController_createVirtualAccount
    intent: Create a virtual account
    question: Can I create a virtual account under a parent account?
  - id: AccountController_getAllAccounts
    intent: List accounts
    question: Which accounts exist under my partner?
  - id: AccountController_getAccountById
    intent: Get an account
    question: What are the details of a specific account?
  - id: AccountController_getAccountBalance
    intent: Get an account's balance
    question: What is the current balance of an account?
  - id: AccountController_closeVirtualAccount
    intent: Close a virtual account
    question: How do I close a virtual account?
  phrasing_ops: 6
  slug: algbra-accounts-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/aisp
  baseurl_source: declared
  description: The Transactions API from Algbra — 1 operation(s) for transactions.
  name: Algbra Transactions API
  phrasing_intents:
  - id: TransactionController_getTransactions
    intent: List partner transactions
    question: Which transactions have been processed on my partner accounts?
  - id: TransactionController_getTransaction
    intent: Get a partner transaction
    question: What are the details of one partner transaction?
  phrasing_ops: 2
  slug: algbra-transactions-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Automated Payments API from Algbra — 4 operation(s) for automated payments.
  name: Algbra Automated Payments API
  phrasing_intents:
  - id: AutomatedPaymentController_getCustomerAutomatedPayments
    intent: List a customer's automated payments
    question: Which automated payments are set up for a customer?
  - id: AutomatedPaymentController_getCustomerAutomatedPaymentById
    intent: Get one automated payment
    question: What are the details of a single automated payment?
  - id: AutomatedPaymentController_revokeCustomerAutomatedPayment
    intent: Revoke an automated payment
    question: How do I cancel a customer's recurring automated payment?
  - id: AutomatedPaymentController_getCustomerAutomatedPaymentStates
    intent: List an automated payment's states
    question: What state history has an automated payment gone through?
  - id: AutomatedPaymentController_getAccountAutomatedPayments
    intent: List an account's automated payments
    question: Which automated payments are set up at the account level?
  phrasing_ops: 5
  slug: algbra-automated-payments-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Cards API from Algbra — 1 operation(s) for cards.
  name: Algbra Cards API
  phrasing_intents:
  - id: CardFundingController_initiateCardFunding
    intent: Initiate funding for a customer's card
    question: How do I push money onto a card for a specific customer?
  phrasing_ops: 1
  slug: algbra-cards-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Compliance API from Algbra — 4 operation(s) for compliance.
  name: Algbra Compliance API
  phrasing_intents:
  - id: DueDiligenceController_getQuestionnaire
    intent: Get a prospect's compliance questionnaire
    question: What compliance questions does a new prospect need to answer?
  - id: DueDiligenceController_submitQuestionnaire
    intent: Submit a prospect's compliance questionnaire answers
    question: How do I submit a prospect's answers to the compliance questionnaire?
  - id: DueDiligenceController_uploadEvidence
    intent: Upload evidence for a prospect's compliance file
    question: How do I upload a supporting document for a prospect's compliance file?
  - id: DueDiligenceController_getOnboardingChecks
    intent: Get compliance checks for a personal prospect
    question: What compliance checks are still pending for a personal prospect?
  - id: DueDiligenceController_startComplianceChecks
    intent: Start compliance checks for a personal prospect
    question: How do I kick off compliance checks for a personal prospect?
  phrasing_ops: 5
  slug: algbra-compliance-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Customers API from Algbra — 4 operation(s) for customers.
  name: Algbra Customers API
  phrasing_intents:
  - id: CustomerController_getCustomerAccounts
    intent: List a customer's accounts
    question: Which accounts belong to a customer?
  - id: CustomerController_getCustomerAccountById
    intent: Get one customer account
    question: What are the details of a specific customer account?
  - id: CustomerController_getCustomerAccountBalance
    intent: Get a customer account balance
    question: What is the current balance of a customer account?
  - id: CustomerController_getCustomerTransactions
    intent: List a customer's transactions
    question: What transactions has a customer made?
  phrasing_ops: 4
  slug: algbra-customers-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Investments API from Algbra — 5 operation(s) for investments.
  name: Algbra Investments API
  phrasing_intents:
  - id: InvestmentController_getProductVariants
    intent: List investment product variants
    question: Which investment products are available to offer?
  - id: InvestmentController_getProductVariant
    intent: Get one investment product variant
    question: What are the details of a specific investment product?
  - id: InvestmentController_getSubscriptions
    intent: List a customer's investment subscriptions
    question: Which customers have invested in a product?
  - id: InvestmentController_subscribeToProduct
    intent: Subscribe a customer to an investment product
    question: How do I set up a recurring investment for a customer?
  - id: InvestmentController_getSubscription
    intent: Get one investment subscription
    question: What are the details of a single investment subscription?
  - id: InvestmentController_getProductVariantReturns
    intent: Calculate returns for an investment product
    question: How much would a customer earn on an investment product?
  phrasing_ops: 6
  slug: algbra-investments-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Onboarding Prospects - Business API from Algbra — 3 operation(s) for onboarding prospects - business.
  name: Algbra Onboarding Prospects - Business API
  phrasing_intents:
  - id: BusinessProspectController_getBusinessProspects
    intent: List business prospects
    question: Which business prospects have I added through my partner account?
  - id: BusinessProspectController_createBusinessProspect
    intent: Create a business prospect
    question: How do I add a new company prospect to my partner account?
  - id: BusinessProspectController_getBusinessProspectByExternalId
    intent: Get a business prospect by external reference
    question: Can I look up a business prospect using the reference I assigned?
  - id: BusinessProspectController_updateBusinessProspect
    intent: Update a business prospect
    question: Can I change a prospect's phone number or address?
  - id: BusinessProspectController_getBusinessProspectById
    intent: Get a business prospect
    question: How do I see the details of one business prospect by its internal ID?
  phrasing_ops: 5
  slug: algbra-onboarding-prospects-business-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Onboarding Prospects - Personal API from Algbra — 3 operation(s) for onboarding prospects - personal.
  name: Algbra Onboarding Prospects - Personal API
  phrasing_intents:
  - id: PersonalProspectController_getPersonalProspects
    intent: List personal prospects
    question: Which personal prospects have I added for onboarding?
  - id: PersonalProspectController_createPersonalProspect
    intent: Add a personal prospect
    question: How do I add a new personal prospect for onboarding?
  - id: PersonalProspectController_getPersonalProspectByExternalId
    intent: Get a personal prospect by external ID
    question: Can I look up a personal prospect using the reference I gave it?
  - id: PersonalProspectController_updatePersonalProspect
    intent: Update a personal prospect
    question: Can I change a personal prospect's phone number or address?
  - id: PersonalProspectController_getPersonalProspectById
    intent: Retrieve a personal prospect by its prospect ID
    question: How do I pull up one personal prospect using the prospect ID Algbra assigned?
  phrasing_ops: 5
  slug: algbra-onboarding-prospects-personal-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Partner API from Algbra — 2 operation(s) for partner.
  name: Algbra Partner API
  phrasing_intents:
  - id: PersonalProspectControllerDeprecated_getQuestionnaire
    intent: Get a personal prospect's questionnaire
    question: How do I fetch the questionnaire for a personal prospect?
  - id: PersonalProspectControllerDeprecated_submitQuestionnaire
    intent: Submit a personal prospect's questionnaire
    question: How do I submit a personal prospect's answers?
  - id: PersonalProspectControllerDeprecated_startComplianceChecks
    intent: Start compliance checks on a personal prospect
    question: How do I kick off compliance checks for a personal prospect?
  phrasing_ops: 3
  slug: algbra-partner-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Partners API from Algbra — 2 operation(s) for partners.
  name: Algbra Partners API
  phrasing_intents:
  - id: PartnerController_postTest
    intent: Test a partner connection
    question: How do I test that my partner connection works?
  - id: PartnerController_webhookTest
    intent: Test a partner webhook
    question: How do I test that my partner webhook is receiving events?
  phrasing_ops: 2
  slug: algbra-partners-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Payment Simulations API from Algbra — 5 operation(s) for payment simulations.
  name: Algbra Payment Simulations API
  phrasing_intents:
  - id: PaymentSimulationController_simulateInboundPayment
    intent: Simulate a payment into a customer's account
    question: How do I simulate a Faster Payments credit into a customer's account?
  - id: PaymentSimulationController_simulateInboundPaymentForAccount
    intent: Simulate a payment into an account
    question: Can I simulate a payment into a specific account without a customer?
  - id: PaymentSimulationController_simulateDirectDebitMandate
    intent: Simulate setting up a direct debit mandate
    question: How do I simulate a direct debit mandate setup for a customer?
  - id: PaymentSimulationController_simulateDirectDebitPayment
    intent: Simulate a direct debit collection
    question: How can I test a direct debit payment before it hits the customer's bank?
  - id: PaymentSimulationController_simulateDirectCreditPayment
    intent: Simulate a direct credit payment
    question: How do I simulate a direct credit into a customer's account?
  phrasing_ops: 5
  slug: algbra-payment-simulations-api
- baseURL: https://secure.tell.systems/algbra/open-banking/v3.1/pisp
  baseurl_source: declared
  description: The Payments API from Algbra — 12 operation(s) for payments.
  name: Algbra Payments API
  phrasing_intents:
  - id: PaymentController_createInternalPayment
    intent: Pay a customer from a partner account
    question: How do I pay a customer from my own partner account?
  - id: PaymentController_createOutboundPaymentForCustomer
    intent: Pay a customer over a payment rail
    question: How do I pay a customer using a specific payment rail like Faster Payments?
  - id: PaymentController_createOutboundPaymentByAccount
    intent: Pay an external counterparty from an account
    question: How do I pay an external recipient from my own account?
  - id: PaymentController_getPayment
    intent: Get a payment
    question: What is the status of a payment I sent?
  - id: PaymentController_getPaymentByExternalReference
    intent: Find a payment by external reference
    question: Can I find a payment using the reference I gave it?
  - id: PaymentController_validateExternalCounterparty
    intent: Validate a customer's external counterparty
    question: Can I check a customer's bank details before paying them?
  - id: PaymentController_validateExternalCounterpartyV2
    intent: Validate a counterparty with v2
    question: Can I validate a counterparty using the v2 endpoint with name details?
  - id: PaymentController_simulateInboundPayment
    intent: Simulate a payment to a customer
    question: Can I simulate a payment coming in to a customer?
  phrasing_ops: 12
  slug: algbra-payments-api
arazzos:
- description: Create an OBIE account-access consent, confirm it is authorised, then read the customer's accounts, balances and transactions through Algbra's UK Open Banking (AIS) dedicated interface. All operationI
  name: Algbra OBIE account-access and read
  slug: algbra-account-access-flow
artifact_total: 67
asyncapis:
- description: ''
  name: Algbra Partner Banking Webhooks
  slug: algbra-partner-banking-webhooks
collections:
- collection_type: open
  name: Account and Transaction API Specification
  slug: open-algbra-account-transaction-api
common:
- group: agent
  href: https://artifacts.apis.io/algbra/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/algbra/rules/algbra-rules.yml
  title: ''
  type: Spectral
  url: rules/algbra-rules.yml
- group: design
  href: https://artifacts.apis.io/algbra/json-ld/algbra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/algbra-context.jsonld
- group: design
  href: https://artifacts.apis.io/algbra/vocabulary/algbra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/algbra-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/algbra/security/algbra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/algbra-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/algbra/hosts/algbra-hosts.yml
  title: ''
  type: Hosts
  url: hosts/algbra-hosts.yml
- group: other
  href: https://artifacts.apis.io/algbra/vendors/algbra-vendors.yml
  title: ''
  type: Vendors
  url: vendors/algbra-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.algbra.com/news/category/press/
- group: other
  href: https://artifacts.apis.io/algbra/capabilities/algbra-capability-edges.yml
  title: Algbra Business Capability Map
  type: CapabilityMap
  url: capabilities/algbra-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/algbra/agentic-access/algbra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/algbra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/algbra/security/algbra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/algbra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/algbra/scopes/algbra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/algbra-scopes.yml
- group: auth
  href: https://artifacts.apis.io/algbra/authentication/algbra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/algbra-authentication.yml
- group: design
  href: https://artifacts.apis.io/algbra/conventions/algbra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/algbra-conventions.yml
- group: design
  href: https://artifacts.apis.io/algbra/conventions/algbra-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/algbra-conventions.yml
- group: design
  href: https://artifacts.apis.io/algbra/conformance/algbra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/algbra-conformance.yml
- group: design
  href: https://artifacts.apis.io/algbra/errors/algbra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/algbra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/algbra/lifecycle/algbra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/algbra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/algbra/data-model/algbra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/algbra-data-model.yml
- group: start
  href: https://artifacts.apis.io/algbra/sandbox/algbra-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/algbra-sandbox.yml
- group: other
  href: https://artifacts.apis.io/algbra/overlays/algbra-account-transaction-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/algbra-account-transaction-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/algbra/llms/algbra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/algbra-llms.txt
- group: auth
  title: ''
  type: Security
  url: https://www.algbra.com/responsible-disclosure/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.algbralabs.com/partner-banking/getting-started
- group: company
  title: ''
  type: Website
  url: https://www.algbra.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.algbralabs.com/home
- group: docs
  title: ''
  type: Documentation
  url: https://developer.algbralabs.com/open-banking-uk/introduction
- group: start
  title: ''
  type: SignUp
  url: https://developer.algbralabs.com/partner-banking/getting-started/partner-onboarding
- group: company
  title: ''
  type: Blog
  url: https://www.algbra.com/news/category/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.algbra.com/fees-and-charges/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.algbra.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.algbra.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.algbra.com/help/
- group: auth
  title: ''
  type: VulnerabilityDisclosure
  url: https://www.algbra.com/responsible-disclosure/
- group: company
  title: ''
  type: LinkedIn
  url: https://algbra.com/socials/linkedin
- group: commercial
  href: https://artifacts.apis.io/algbra/terms/algbra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/algbra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/algbra/eligibility/algbra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/algbra-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/algbra/data-license/algbra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/algbra-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: Documentation is provided as markdown via GitBook but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://developer.algbralabs.com/open-banking-uk/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-23'
description: Algbra is a UK values-based, sustainability-focused fintech operated by Algbra FS UK Limited (company number 12629086), an electronic money institution authorised by the Financial Conduct Authority under the Electronic Money Regulations 2011 (FRN 952360); its parent, Algbra Group Limited, is a certified B Corporation. Rather than a licensed clearing bank or building society, Algbra is a challenger provider of ethical multi-currency accounts, cards, savings and Banking-as-a-Service infrastructure. Through the Algbra Labs developer platform it exposes two API surfaces - a first-party Partner Banking (BaaS) API for onboarding, accounts, cards, payments and transactions, and a UK Open Banking dedicated interface conformant to the Open Banking Implementation Entity (OBIE) Read/Write Standard v3.1.8 covering Account & Transaction Information (AIS), Payment Initiation (PIS) and Confirmation of Funds (CBPII), delivered via the Tell Money (Tell Connect) platform. As a non-CMA9 ASPSP
  it meets PSD2 access-to-account obligations, securing the interface with FAPI-grade OAuth2/OIDC, mutual-TLS using OBIE OBWAC/OBSEAL eIDAS certificates, PS256 request-object signing, Dynamic Client Registration (DCR v3.2) and PSD2 strong customer authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Pagination
  property_count: 0
  slug: algbra-pagination
- name: PartnerAccountBalanceResponse
  property_count: 4
  slug: algbra-partner-account-balance-response
- name: PartnerAutomatedPaymentResponse
  property_count: 13
  slug: algbra-partner-automated-payment-response
- name: PartnerAutomatedPaymentStateResponse
  property_count: 5
  slug: algbra-partner-automated-payment-state-response
- name: PartnerBusinessProspectDetailedResponse
  property_count: 12
  slug: algbra-partner-business-prospect-detailed-response
- name: PartnerBusinessProspectResponse
  property_count: 9
  slug: algbra-partner-business-prospect-response
- name: PartnerCardFundingInitiatePayload
  property_count: 20
  slug: algbra-partner-card-funding-initiate-payload
- name: PartnerCardFundingResponse
  property_count: 6
  slug: algbra-partner-card-funding-response
- name: PartnerCreateBusinessProspectRequest
  property_count: 9
  slug: algbra-partner-create-business-prospect-request
- name: PartnerCreatePersonalProspectRequest
  property_count: 10
  slug: algbra-partner-create-personal-prospect-request
- name: PartnerCreatePrimaryAccountRequest
  property_count: 4
  slug: algbra-partner-create-primary-account-request
- name: PartnerCreateSubscriptionRequest
  property_count: 6
  slug: algbra-partner-create-subscription-request
- name: PartnerCreateVirtualAccountRequest
  property_count: 6
  slug: algbra-partner-create-virtual-account-request
- name: PartnerPaymentExternalPayload
  property_count: 12
  slug: algbra-partner-payment-external-payload
- name: PartnerPaymentFundingInitiatePayload
  property_count: 6
  slug: algbra-partner-payment-funding-initiate-payload
- name: PartnerPaymentInternalPayload
  property_count: 8
  slug: algbra-partner-payment-internal-payload
- name: PartnerPaymentResponse
  property_count: 6
  slug: algbra-partner-payment-response
- name: PartnerPersonalProspectDetailedResponse
  property_count: 13
  slug: algbra-partner-personal-prospect-detailed-response
- name: PartnerPersonalProspectDueDiligenceInfo
  property_count: 2
  slug: algbra-partner-personal-prospect-due-diligence-info
- name: PartnerPersonalProspectResponse
  property_count: 11
  slug: algbra-partner-personal-prospect-response
- name: PartnerPrimaryAccountResponse
  property_count: 11
  slug: algbra-partner-primary-account-response
- name: PartnerProductVariantResponse
  property_count: 36
  slug: algbra-partner-product-variant-response
- name: PartnerProductVariantReturnsResponse
  property_count: 8
  slug: algbra-partner-product-variant-returns-response
- name: PartnerProgramAccountResponse
  property_count: 10
  slug: algbra-partner-program-account-response
- name: PartnerQuestionnaireQuestionAnswerRequest
  property_count: 4
  slug: algbra-partner-questionnaire-question-answer-request
- name: PartnerQuestionnaireResponse
  property_count: 2
  slug: algbra-partner-questionnaire-response
- name: PartnerRevokeAutomatedPaymentRequest
  property_count: 2
  slug: algbra-partner-revoke-automated-payment-request
- name: PartnerSimulateDirectCreditPaymentRequest
  property_count: 7
  slug: algbra-partner-simulate-direct-credit-payment-request
- name: PartnerSimulateDirectDebitMandateRequest
  property_count: 4
  slug: algbra-partner-simulate-direct-debit-mandate-request
- name: PartnerSimulateDirectDebitPaymentRequest
  property_count: 4
  slug: algbra-partner-simulate-direct-debit-payment-request
- name: PartnerSimulateInboundPaymentPayload
  property_count: 2
  slug: algbra-partner-simulate-inbound-payment-payload
- name: PartnerStartPersonalComplianceChecksRequest
  property_count: 1
  slug: algbra-partner-start-personal-compliance-checks-request
- name: PartnerSubscriptionResponse
  property_count: 20
  slug: algbra-partner-subscription-response
- name: PartnerTestRequest
  property_count: 1
  slug: algbra-partner-test-request
- name: PartnerTransactionResponse
  property_count: 22
  slug: algbra-partner-transaction-response
- name: PartnerUpdateBusinessProspectRequest
  property_count: 7
  slug: algbra-partner-update-business-prospect-request
- name: PartnerUpdatePersonalProspectRequest
  property_count: 8
  slug: algbra-partner-update-personal-prospect-request
- name: PartnerValidateCounterpartyPayload
  property_count: 8
  slug: algbra-partner-validate-counterparty-payload
- name: PartnerValidateCounterpartyPayloadV2
  property_count: 16
  slug: algbra-partner-validate-counterparty-payload-v2
- name: PartnerVirtualAccountResponse
  property_count: 12
  slug: algbra-partner-virtual-account-response
jsonld:
- class_count: 112
  name: Algbra Context
  property_count: 299
  slug: algbra-context
layout: provider
modified: '2026-07-23'
name: Algbra
nav: Providers
network: true
overview: 'Algbra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Accounts API, Transactions API, Automated Payments API, and 13 more. Tagged areas include Financial Services, Banking, Open Banking, PSD2, and OBIE.


  The Algbra catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Algbra''s developer surface includes authentication, sandbox, getting-started guide, documentation, signup flow, engineering blog, pricing, and 31 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Algbra API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 4
    warn: 5
  slug: algbra-rules
scopes:
- name: Algbra Scopes
  scope_count: 4
  slug: algbra-scopes
  summary_line: 4 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.56
      facet: regulatory
      mean: 20.4
      score: 44.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.45
  coverage:
    artifact_dirs: 38
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: obie
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 44.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/algbra/algbra-2026-07-25T195604.png
security:
- kind: authentication
  name: Algbra Authentication
  slug: algbra-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Algbra Domain Security
  slug: algbra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Algbra Vulnerability Disclosure
  slug: algbra-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 1
skills:
- name: access-algbra-account-transaction-data-obie-ais
  slug: algbra-account-access
  url: https://artifacts.apis.io/algbra/skills/algbra-account-access.md
slug: algbra
tags:
- Financial Services
- Banking
- Open Banking
- PSD2
- OBIE
- United Kingdom
- Payments
- Account Information
- Fintech
- Ethical Finance
- Banking as a Service
website: https://www.algbra.com/
---
