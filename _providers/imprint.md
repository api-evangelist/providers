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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 0
  name: Imprint Agentic Access
  operation_count: 56
  slug: imprint-agentic-access
  summary_line: 56 operations · 26 acting
api_count: 1
apis:
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Customer Links API from Imprint — 1 operation(s) for customer links.
  name: Imprint Customer Links API
  phrasing_intents:
  - id: linkCustomerAccount
    intent: Link a partner customer to an Imprint customer
    question: How do I link a partner's customer account to an existing Imprint customer?
  - id: updateCustomerLink
    intent: Change the partner customer ID on a customer link
    question: How do I update the partner customer ID on an existing customer link?
  phrasing_ops: 2
  slug: imprint-customer-links-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Customer Sessions API from Imprint — 2 operation(s) for customer sessions.
  name: Imprint Customer Sessions API
  phrasing_intents:
  - id: createSession
    intent: Start a customer session for profile and card edits
    question: How does a customer start a session to edit their own profile or card?
  - id: getSession
    intent: Get a customer session
    question: What is the status of a customer session I started?
  phrasing_ops: 2
  slug: imprint-customer-sessions-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Customers API from Imprint — 7 operation(s) for customers.
  name: Imprint Customers API
  phrasing_intents:
  - id: searchCustomers
    intent: Find customers by partner ID
    question: How do I look up a customer using the ID my partner system gives them?
  - id: searchCustomersPost
    intent: Search customers with a POST body
    question: Is there a POST search for customers that takes the SSN and DOB in the body?
  - id: getCustomer
    intent: Retrieve a customer
    question: What does a customer record contain, like their name and email?
  - id: listAccounts
    intent: List a customer's card accounts
    question: Which card accounts does a customer hold with my program?
  - id: getAccount
    intent: Get one card account's snapshot
    question: What is the current credit limit and available credit on a customer's card account?
  - id: listRewardCategories
    intent: List an account's reward categories
    question: Which spending categories earn rewards on a card account?
  - id: listStatements
    intent: List an account's billing statements
    question: When did a customer's billing cycle close, and what was charged?
  - id: getRewardsBalance
    intent: Get a customer's current rewards balance
    question: How many reward points does a customer have right now?
  phrasing_ops: 12
  slug: imprint-customers-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Keys API from Imprint — 1 operation(s) for keys.
  name: Imprint Keys API
  phrasing_intents:
  - id: createKey
    intent: Create an API key
    question: How do I generate a new API key with the same permissions as my current key?
  - id: deleteKey
    intent: Delete an API key
    question: How do I revoke an API key I no longer use?
  phrasing_ops: 2
  slug: imprint-keys-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Offers API from Imprint — 1 operation(s) for offers.
  name: Imprint Offers API
  phrasing_intents:
  - id: getOffer
    intent: Get a customer's marketing offer
    question: What marketing placement is shown to a customer?
  phrasing_ops: 1
  slug: imprint-offers-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Order Events API from Imprint — 2 operation(s) for order events.
  name: Imprint Order Events API
  phrasing_intents:
  - id: listOrderEvents
    intent: List order events
    question: What events have happened on a particular order?
  - id: postOrderEvent
    intent: Record an order event
    question: How do I record a charge or refund on an order?
  - id: deleteOrderEvent
    intent: Delete an order event
    question: Can I remove an order event I recorded by mistake?
  phrasing_ops: 3
  slug: imprint-order-events-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Orders API from Imprint — 2 operation(s) for orders.
  name: Imprint Orders API
  phrasing_intents:
  - id: listOrders
    intent: List orders
    question: Which orders have I placed?
  - id: createOrder
    intent: Place a new order
    question: How do I place a new order for a customer?
  - id: putOrder
    intent: Modify an existing order
    question: Can I change the items or amount on an order I already placed?
  - id: deleteOrder
    intent: Delete an order
    question: Can I delete an order I no longer need?
  phrasing_ops: 4
  slug: imprint-orders-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Payment Methods API from Imprint — 2 operation(s) for payment methods.
  name: Imprint Payment Methods API
  phrasing_intents:
  - id: searchPaymentMethods
    intent: List a customer's saved payment methods
    question: Which cards has a customer saved on file?
  - id: searchPaymentMethodsPost
    intent: Find a saved card by its PAN
    question: Can I find a customer's saved card by its card number?
  - id: getPaymentMethod
    intent: Retrieve a saved payment method
    question: What details are stored for one saved card?
  - id: provisionPaymentMethod
    intent: Add a saved card to a device wallet
    question: How do I add a saved card to Apple Pay on a device?
  - id: getPaymentMethodCardDesign
    intent: Get the card design of a saved card
    question: What design is printed on a customer's saved card?
  phrasing_ops: 5
  slug: imprint-payment-methods-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Rewards API from Imprint — 2 operation(s) for rewards.
  name: Imprint Rewards API
  phrasing_intents:
  - id: searchRewards
    intent: Search earned rewards
    question: Which rewards have I earned from a particular transaction?
  - id: listProductRewardCategories
    intent: List a product's reward categories
    question: What are the standard and signup reward categories for my product?
  - id: getReward
    intent: Get a reward
    question: What are the details of one reward?
  - id: patchReward
    intent: Update a pending reward
    question: Can I change the amount or status of a reward I already issued?
  phrasing_ops: 4
  slug: imprint-rewards-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Simulate Reward API from Imprint — 1 operation(s) for simulate reward.
  name: Imprint Simulate Reward API
  phrasing_intents:
  - id: simulateReward
    intent: Simulate a reward webhook in sandbox
    question: How do I trigger a reward webhook for testing in sandbox?
  phrasing_ops: 1
  slug: imprint-simulate-reward-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Simulate Statement Reward API from Imprint — 1 operation(s) for simulate statement reward.
  name: Imprint Simulate Statement Reward API
  phrasing_intents:
  - id: simulateStatementReward
    intent: Trigger a statement reward webhook in sandbox
    question: How do I trigger a statement reward webhook for testing in sandbox?
  phrasing_ops: 1
  slug: imprint-simulate-statement-reward-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Simulate Transaction Event API from Imprint — 1 operation(s) for simulate transaction event.
  name: Imprint Simulate Transaction Event API
  phrasing_intents:
  - id: simulateTransactionEvent
    intent: Simulate a transaction event in sandbox
    question: Can I simulate a declined card authorization in sandbox?
  phrasing_ops: 1
  slug: imprint-simulate-transaction-event-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Transaction Intents API from Imprint — 2 operation(s) for transaction intents.
  name: Imprint Transaction Intents API
  phrasing_intents:
  - id: createTransactionIntent
    intent: Create a transaction intent
    question: How do I start a pending transaction for a customer?
  - id: searchTransactionIntents
    intent: List transaction intents
    question: Which pending transactions have I created?
  - id: getTransactionIntent
    intent: Retrieve a transaction intent
    question: What is the status of a transaction intent?
  - id: updateTransactionIntent
    intent: Update a transaction intent
    question: Can I change the amount or status of a transaction intent?
  phrasing_ops: 4
  slug: imprint-transaction-intents-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Transactions API from Imprint — 1 operation(s) for transactions.
  name: Imprint Transactions API
  phrasing_intents:
  - id: getTransaction
    intent: Get a transaction
    question: What happened in a particular transaction?
  phrasing_ops: 1
  slug: imprint-transactions-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Webhooks API from Imprint — 0 operation(s) for webhooks.
  name: Imprint Webhooks API
  slug: imprint-webhooks-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Applications API from Imprint — 10 operation(s) for applications.
  name: Imprint Applications API
  phrasing_intents:
  - id: getApplicationConfiguration
    intent: Get the application field schema
    question: What fields and verification modes does my program's application ask for?
  - id: createApplication
    intent: Start an application for a customer
    question: How do I start a new application for a customer?
  - id: listApplications
    intent: List a customer's applications
    question: Which applications belong to one of my customers?
  - id: getApplication
    intent: Get an application's status and offers
    question: Has my applicant's application been decided yet?
  - id: updateApplication
    intent: Update an application's applicant data
    question: How do I save the applicant's data from a multi-page form?
  - id: verifyApplicationPhone
    intent: Send or verify an applicant's phone number
    question: How do I send a one-time code to an applicant's phone?
  - id: prefillApplication
    intent: Prefill an application from SSN and phone
    question: Can I look up an applicant's identity data from their phone and SSN?
  - id: verifyApplicationAccountOwnership
    intent: Prove an applicant owns an existing account
    question: How do I prove an applicant owns the account on their phone?
  phrasing_ops: 12
  slug: imprint-applications-api
- baseURL: https://dev.imprint.co
  baseurl_source: declared
  description: The Card Designs API from Imprint — 1 operation(s) for card designs.
  name: Imprint Card Designs API
  phrasing_intents:
  - id: listCardDesigns
    intent: List card designs available to customers
    question: Which card designs can a customer choose from in my loyalty program?
  phrasing_ops: 1
  slug: imprint-card-designs-api
artifact_total: 79
asyncapis:
- description: ''
  name: Imprint Webhooks
  slug: imprint-webhooks
collections:
- collection_type: open
  name: Public Imprint Customer Links API
  slug: open-imprint-customer-links-api
- collection_type: open
  name: Public Imprint Customer Links Customer Sessions API
  slug: open-imprint-customer-sessions-api
- collection_type: open
  name: Public Imprint Customer Links Customers API
  slug: open-imprint-customers-api
- collection_type: open
  name: Public Imprint Customer Links Keys API
  slug: open-imprint-keys-api
- collection_type: open
  name: Public Imprint Customer Links Offers API
  slug: open-imprint-offers-api
- collection_type: open
  name: Public Imprint Customer Links Order Events API
  slug: open-imprint-order-events-api
- collection_type: open
  name: Public Imprint Customer Links Orders API
  slug: open-imprint-orders-api
- collection_type: open
  name: Public Imprint Customer Links Payment Methods API
  slug: open-imprint-payment-methods-api
- collection_type: open
  name: Public Imprint Customer Links Rewards API
  slug: open-imprint-rewards-api
- collection_type: open
  name: Public Imprint Customer Links Simulate Reward API
  slug: open-imprint-simulate-reward-api
- collection_type: open
  name: Public Imprint Customer Links Simulate Statement Reward API
  slug: open-imprint-simulate-statement-reward-api
- collection_type: open
  name: Public Imprint Customer Links Simulate Transaction Event API
  slug: open-imprint-simulate-transaction-event-api
- collection_type: open
  name: Public Imprint Customer Links Transaction Intents API
  slug: open-imprint-transaction-intents-api
- collection_type: open
  name: Public Imprint Customer Links Transactions API
  slug: open-imprint-transactions-api
common:
- group: agent
  href: https://artifacts.apis.io/imprint/agentic-access/imprint-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/imprint-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/imprint/rules/imprint-rules.yml
  title: ''
  type: Spectral
  url: rules/imprint-rules.yml
- group: design
  href: https://artifacts.apis.io/imprint/json-ld/imprint-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imprint-context.jsonld
- group: design
  href: https://artifacts.apis.io/imprint/vocabulary/imprint-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imprint-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/imprint/changelog/imprint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/imprint-changelog.yml
- group: design
  href: https://artifacts.apis.io/imprint/conventions/imprint-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/imprint-conventions.yml
- group: other
  href: https://artifacts.apis.io/imprint/a2a/imprint-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/imprint-a2a.yml
- group: build
  href: https://artifacts.apis.io/imprint/integrations/imprint-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/imprint-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/imprint/vendors/imprint-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imprint-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.imprint.co/changelog
- group: other
  href: https://artifacts.apis.io/imprint/capabilities/imprint-capability-edges.yml
  title: Imprint Business Capability Map
  type: CapabilityMap
  url: capabilities/imprint-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://imprint.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.imprint.co/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.imprint.co/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.imprint.co/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.imprint.co/welcome
- group: operate
  title: ''
  type: Support
  url: https://imprint.co/support
- group: company
  title: ''
  type: Blog
  url: https://tech.imprint.co/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Imprint-Tech
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imprint.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imprint.co/privacy-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://status.imprint.co/partners
- group: auth
  href: https://artifacts.apis.io/imprint/security/imprint-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/imprint-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.imprint.co/
- group: auth
  href: https://artifacts.apis.io/imprint/authentication/imprint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/imprint-authentication.yml
- group: design
  href: https://artifacts.apis.io/imprint/components/imprint-components.yml
  title: ''
  type: Components
  url: components/imprint-components.yml
- group: agent
  href: https://artifacts.apis.io/imprint/mcp/imprint-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/imprint-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imprint/llms/imprint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imprint-llms.txt
- group: other
  href: https://artifacts.apis.io/imprint/overlays/imprint-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/imprint-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/imprint/conformance/imprint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imprint-conformance.yml
- group: design
  href: https://artifacts.apis.io/imprint/errors/imprint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/imprint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/imprint/lifecycle/imprint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/imprint-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/imprint/conventions/imprint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/imprint-conventions.yml
- group: design
  href: https://artifacts.apis.io/imprint/data-model/imprint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imprint-data-model.yml
- group: start
  href: https://artifacts.apis.io/imprint/sandbox/imprint-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/imprint-sandbox.yml
- group: design
  href: https://artifacts.apis.io/imprint/asyncapi/imprint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/imprint-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/imprint/well-known/imprint-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imprint-well-known.yml
- group: auth
  href: https://artifacts.apis.io/imprint/security/imprint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imprint-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/imprint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/imprint/terms/imprint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imprint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imprint/privacy/imprint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imprint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imprint/compliance/imprint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/imprint-compliance.yml
- group: other
  href: https://artifacts.apis.io/imprint/eligibility/imprint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imprint-eligibility.yml
created: '2026-07-17'
description: Imprint is a financial technology company that builds bespoke co-branded credit cards, deposit accounts, and installment loans for consumer brands such as Shell, Rakuten, and Booking.com. Its Imprint Core platform powers the full lifecycle of a co-branded program - application, card issuance, transactions, rewards, and account management. The public Imprint API (v2) lets partners create customer sessions that hand a client_secret to embeddable Web/iOS/Android SDKs, manage customers and payment methods, track transaction intents and transactions, run reward programs, manage orders, and receive HMAC-signed webhook event notifications. Authentication is via environment-specific API keys (HTTP Basic or Bearer), with separate sandbox and production environments.
image: https://framerusercontent.com/assets/CVGaxWn2JW3mV5KWWXmkzXVM.png
json_schemas:
- name: Account
  property_count: 11
  slug: imprint-account
- name: Address
  property_count: 6
  slug: imprint-address
- name: ApplicationConfiguration
  property_count: 8
  slug: imprint-application-configuration
- name: ApplicationOrigin
  property_count: 0
  slug: imprint-application-origin
- name: Application
  property_count: 17
  slug: imprint-application
- name: CardDesignListResponse
  property_count: 4
  slug: imprint-card-design-list-response
- name: CreateApplicationRequest
  property_count: 5
  slug: imprint-create-application-request
- name: CustomerAccountHistory
  property_count: 12
  slug: imprint-customer-account-history
- name: CustomerLink
  property_count: 6
  slug: imprint-customer-link
- name: Customer
  property_count: 15
  slug: imprint-customer
- name: CustomerSession
  property_count: 18
  slug: imprint-customer-session
- name: Key
  property_count: 3
  slug: imprint-key
- name: Merchant
  property_count: 5
  slug: imprint-merchant
- name: Offer
  property_count: 4
  slug: imprint-offer
- name: OrderBase
  property_count: 13
  slug: imprint-order-base
- name: OrderEventBase
  property_count: 9
  slug: imprint-order-event-base
- name: OrderEvent
  property_count: 9
  slug: imprint-order-event
- name: OrderEventsResponse
  property_count: 3
  slug: imprint-order-events-response
- name: Order
  property_count: 13
  slug: imprint-order
- name: OrdersResponse
  property_count: 1
  slug: imprint-orders-response
- name: PartnerCustomerId
  property_count: 0
  slug: imprint-partner-customer-id
- name: PaymentMethodCardDesignResponse
  property_count: 2
  slug: imprint-payment-method-card-design-response
- name: PaymentMethod
  property_count: 11
  slug: imprint-payment-method
- name: PhoneVerificationRequest
  property_count: 4
  slug: imprint-phone-verification-request
- name: ProvisionPaymentMethodRequest
  property_count: 0
  slug: imprint-provision-payment-method-request
- name: ProvisionPaymentMethodResponse
  property_count: 0
  slug: imprint-provision-payment-method-response
- name: PurchaseMethod
  property_count: 0
  slug: imprint-purchase-method
- name: RewardCategoriesResponse
  property_count: 3
  slug: imprint-reward-categories-response
- name: Reward
  property_count: 10
  slug: imprint-reward
- name: RewardStatus
  property_count: 0
  slug: imprint-reward-status
- name: TransactionCurrency
  property_count: 0
  slug: imprint-transaction-currency
- name: TransactionEvent
  property_count: 5
  slug: imprint-transaction-event
- name: TransactionIntent
  property_count: 11
  slug: imprint-transaction-intent
- name: TransactionIntentStatus
  property_count: 0
  slug: imprint-transaction-intent-status
- name: Transaction
  property_count: 16
  slug: imprint-transaction
- name: TransactionStatus
  property_count: 0
  slug: imprint-transaction-status
- name: UpdateApplicationRequest
  property_count: 5
  slug: imprint-update-application-request
- name: VerifyAccountOwnershipRequest
  property_count: 3
  slug: imprint-verify-account-ownership-request
jsonld:
- class_count: 115
  name: Imprint Context
  property_count: 228
  slug: imprint-context
layout: provider
modified: '2026-07-19'
name: Imprint
nav: Providers
network: true
overview: 'Imprint publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Customer Links API, Customer Sessions API, Customers API, and 14 more. Tagged areas include Company, Financial Services, Fintech, Credit Cards, and Co-Branded Cards.


  The Imprint catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Imprint''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, authentication, and 36 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Imprint API Rules
  rule_count: 57
  severity_counts:
    error: 42
    hint: 0
    info: 4
    warn: 11
  slug: imprint-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.96
      facet: regulatory
      mean: 19.5
      score: 25.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.11
  coverage:
    artifact_dirs: 42
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 80.6
    developer_ergonomics: 69.1
    discoverability: 73.2
    operational_transparency: 40.5
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 94.1
      total: 17
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/imprint/imprint-2026-07-25T222200.png
security:
- kind: authentication
  name: Imprint Authentication
  slug: imprint-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Imprint Domain Security
  slug: imprint-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Imprint Trust Center
  slug: imprint-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
skill_count: 3
skills:
- name: apply-for-an-imprint-card-or-loan
  slug: imprint-apply-for-card
  url: https://artifacts.apis.io/imprint/skills/imprint-apply-for-card.md
- name: manage-imprint-rewards
  slug: imprint-manage-rewards
  url: https://artifacts.apis.io/imprint/skills/imprint-manage-rewards.md
- name: reconcile-imprint-transactions
  slug: imprint-reconcile-transactions
  url: https://artifacts.apis.io/imprint/skills/imprint-reconcile-transactions.md
slug: imprint
tags:
- Company
- Financial Services
- Fintech
- Credit Cards
- Co-Branded Cards
- Payments
- Loans
- Rewards
- Loyalty
- Embedded Finance
website: https://imprint.co/
---
