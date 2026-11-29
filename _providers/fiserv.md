---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.5
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: Fiserv Agentic Access
  operation_count: 42
  slug: fiserv-agentic-access
  summary_line: 42 operations · 27 acting
api_count: 4
apis:
- description: Fiserv provides webhook-based event notifications across the payments lifecycle. Merchants can subscribe to webhooks to receive real-time notifications for key events including transaction status chan
  name: Fiserv Payment Events
  slug: payment-events
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Create, retrieve, update, and manage deposit and loan accounts.
  name: Fiserv Accounts API
  phrasing_intents:
  - id: addAccount
    intent: Open a new deposit or loan account
    question: How do I open a checking or savings account for an existing customer?
  - id: getAccount
    intent: Get a deposit or loan account's details
    question: What is the current balance and status of a customer's account?
  - id: updateAccount
    intent: Update an existing account
    question: How do I close or reactivate an existing account?
  - id: postV2AccountsAccount
    intent: Open a new card account
    question: How do I create a new credit card account with a credit limit?
  - id: getV2AccountsByAccountNumber
    intent: Get a card account's details
    question: What is the current balance and credit limit on a card account?
  phrasing_ops: 5
  slug: fiserv-accounts-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Authorize payment transactions against a cardholder account.
  name: Fiserv Authorization API
  phrasing_intents:
  - id: authorizeTransaction
    intent: Authorize a card payment
    question: How do I place a hold on a cardholder's funds before capturing?
  phrasing_ops: 1
  slug: fiserv-authorization-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Create and manage transaction authorizations.
  name: Fiserv Authorizations API
  phrasing_intents:
  - id: createAuthorization
    intent: Authorize a card transaction
    question: How do I put a hold on a cardholder's account for a specific amount?
  - id: cancelAuthorization
    intent: Cancel a card authorization
    question: How do I release the hold on funds from a card authorization?
  phrasing_ops: 2
  slug: fiserv-authorizations-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Look up Bank Identification Number (BIN) data for cards.
  name: Fiserv BIN API
  phrasing_intents:
  - id: lookupBIN
    intent: Look up BIN data for a card
    question: What card brand and issuing country does a BIN number belong to?
  phrasing_ops: 1
  slug: fiserv-bin-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Cancel or void previously authorized transactions.
  name: Fiserv Cancels API
  phrasing_intents:
  - id: cancelCharge
    intent: Cancel or void an authorized transaction
    question: How do I void a card authorization that hasn't been captured yet?
  phrasing_ops: 1
  slug: fiserv-cancels-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Capture previously authorized transactions for settlement.
  name: Fiserv Capture API
  phrasing_intents:
  - id: captureTransaction
    intent: Capture an authorized card transaction
    question: How do I settle a card authorization so the funds move?
  phrasing_ops: 1
  slug: fiserv-capture-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Capture previously authorized transactions for settlement.
  name: Fiserv Captures API
  phrasing_intents:
  - id: captureCharge
    intent: Capture an authorized payment
    question: How do I settle a payment that was previously authorized?
  phrasing_ops: 1
  slug: fiserv-captures-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Issue, activate, manage, and retrieve card details.
  name: Fiserv Cards API
  phrasing_intents:
  - id: issueCard
    intent: Issue a new card
    question: How do I issue a new card for an existing account?
  - id: getCard
    intent: Get a card's details
    question: What is the status and expiration of a card?
  - id: updateCard
    intent: Activate, deactivate or block a card
    question: How do I activate a card?
  phrasing_ops: 3
  slug: fiserv-cards-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Process payment charges including authorizations, sales, and pre-authorizations.
  name: Fiserv Charges API
  phrasing_intents:
  - id: createCharge
    intent: Charge a customer's card
    question: How do I charge a customer's card through CommerceHub?
  phrasing_ops: 1
  slug: fiserv-charges-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Retrieve funding information for settled transactions.
  name: Fiserv Funding API
  phrasing_intents:
  - id: getFundingInfo
    intent: Get funding information for a date
    question: How much money was deposited for my CardPointe merchant on a given day?
  phrasing_ops: 1
  slug: fiserv-funding-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Inquire about the status of transactions and merchant information.
  name: Fiserv Inquire API
  phrasing_intents:
  - id: inquireTransaction
    intent: Check a transaction's status by retrieval reference
    question: Has the transaction with retrieval reference 123456 been settled?
  - id: inquireTransactionByOrderId
    intent: Check a transaction's status by order ID
    question: Can I find a transaction's status using my own order ID?
  phrasing_ops: 2
  slug: fiserv-inquire-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Manage credit, temporary credit, and cash limits.
  name: Fiserv Limits API
  phrasing_intents:
  - id: getLimits
    intent: Get an account's credit and cash limits
    question: What is the credit limit on a card account?
  - id: updateLimits
    intent: Update an account's credit or cash limits
    question: How do I raise the credit limit on an account?
  phrasing_ops: 2
  slug: fiserv-limits-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Manage customer and party information including personal details and contact information.
  name: Fiserv Parties API
  phrasing_intents:
  - id: addParty
    intent: Create a customer party
    question: How do I add a new customer to the party database?
  - id: getParty
    intent: Get a customer party's details
    question: What personal and contact details are stored for a customer party?
  - id: updateParty
    intent: Update a customer party's details
    question: How do I change a customer's phone number or address?
  phrasing_ops: 3
  slug: fiserv-parties-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Process payment transactions including credits, debits, and bill payments.
  name: Fiserv Payments API
  phrasing_intents:
  - id: createPayment
    intent: Process a payment through the payments hub
    question: How do I pay a vendor from my business account through the payments hub?
  - id: reversePayment
    intent: Reverse a payment
    question: How do I reverse a payment I processed by mistake?
  phrasing_ops: 2
  slug: fiserv-payments-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Manage stored customer payment profiles for recurring or future transactions.
  name: Fiserv Profile API
  phrasing_intents:
  - id: createOrUpdateProfile
    intent: Create or update a stored customer profile
    question: How do I store a cardholder's card details for recurring payments?
  - id: getProfile
    intent: Retrieve a stored customer profile
    question: How do I look up a stored customer profile by its ID?
  - id: deleteProfile
    intent: Delete a stored customer profile
    question: How do I remove a customer's stored card details?
  phrasing_ops: 3
  slug: fiserv-profile-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Refund previously captured and settled transactions.
  name: Fiserv Refund API
  phrasing_intents:
  - id: refundTransaction
    intent: Refund a settled transaction
    question: How do I refund a settled CardPointe transaction?
  phrasing_ops: 1
  slug: fiserv-refund-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Process refunds against previously captured transactions.
  name: Fiserv Refunds API
  phrasing_intents:
  - id: refundCharge
    intent: Refund a captured transaction
    question: How do I refund a settled card transaction?
  phrasing_ops: 1
  slug: fiserv-refunds-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Retrieve settlement status for processed transactions.
  name: Fiserv Settlement API
  phrasing_intents:
  - id: getSettlementStatus
    intent: Get the settlement status for a date
    question: Has my settlement for a given day gone through?
  phrasing_ops: 1
  slug: fiserv-settlement-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Submit signature capture data for completed transactions.
  name: Fiserv Signature Capture API
  phrasing_intents:
  - id: submitSignatureCapture
    intent: Submit a signature capture for a transaction
    question: How do I attach a signed receipt image to a completed transaction?
  phrasing_ops: 1
  slug: fiserv-signature-capture-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Retrieve account statements and statement transactions.
  name: Fiserv Statements API
  phrasing_intents:
  - id: listStatements
    intent: List a card account's statements
    question: What statements exist for a card account?
  phrasing_ops: 1
  slug: fiserv-statements-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Create, manage, and use payment tokens for secure storage of payment credentials.
  name: Fiserv Tokens API
  phrasing_intents:
  - id: createToken
    intent: Tokenize a card number
    question: How do I turn a card number into a token so I don't store it?
  phrasing_ops: 1
  slug: fiserv-tokens-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Retrieve and manage account transaction history and details.
  name: Fiserv Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions on a bank account
    question: What transactions have been posted to a checking account?
  - id: getV1AccountsByAccountNumberTransactions
    intent: List card account transactions
    question: What transactions has a card account posted?
  phrasing_ops: 2
  slug: fiserv-transactions-api
- baseURL: https://cert.api.fiservapps.com
  baseurl_source: spec
  description: Initiate and manage fund transfers between accounts.
  name: Fiserv Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Transfer funds between accounts
    question: How do I move money from one of my accounts to another?
  - id: getTransfer
    intent: Check a fund transfer's status
    question: Has my transfer gone through yet?
  phrasing_ops: 2
  slug: fiserv-transfers-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Verify payment cards or tokens before processing a transaction.
  name: Fiserv Verifications API
  phrasing_intents:
  - id: verifyAccount
    intent: Verify a card or token before a transaction
    question: How do I confirm a card number and CVV are valid before charging?
  phrasing_ops: 1
  slug: fiserv-verifications-api
- baseURL_template: https://{site}-uat.cardconnect.com/cardconnect/rest
  baseurl_source: spec_template
  description: Void previously authorized transactions before settlement.
  name: Fiserv Void API
  phrasing_intents:
  - id: voidTransaction
    intent: Void an authorized but unsettled transaction
    question: How do I cancel a card transaction that hasn't settled yet?
  phrasing_ops: 1
  slug: fiserv-void-api
- baseURL: https://connect-cert.fiservapis.com/ch
  baseurl_source: spec
  description: Manage 3-D Secure authentication flows for cardholder verification.
  name: Fiserv 3D Secure API
  phrasing_intents:
  - id: authenticate3DS
    intent: Start 3-D Secure cardholder authentication
    question: How do I verify a cardholder's identity before charging their card?
  phrasing_ops: 1
  slug: fiserv-3d-secure-api
artifact_total: 72
asyncapis:
- description: Fiserv provides webhook-based event notifications across the payments lifecycle. Merchants can subscribe to webhooks to receive real-time notifications for key events including transaction status chan
  name: Fiserv Payment Events
  slug: fiserv-payment-events-asyncapi
collections:
- collection_type: open
  name: Fiserv BankingHub 3-D Secure API
  slug: open-fiserv-3-d-secure-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Accounts API
  slug: open-fiserv-accounts-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Authorization API
  slug: open-fiserv-authorization-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Authorizations API
  slug: open-fiserv-authorizations-api
- collection_type: open
  name: Fiserv BankingHub API
  slug: open-fiserv-bankinghub
- collection_type: open
  name: Fiserv BankingHub 3-D Secure BIN API
  slug: open-fiserv-bin-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Cancels API
  slug: open-fiserv-cancels-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Capture API
  slug: open-fiserv-capture-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Captures API
  slug: open-fiserv-captures-api
- collection_type: open
  name: Fiserv CardDeveloper API
  slug: open-fiserv-carddeveloper
- collection_type: open
  name: Fiserv CardPointe Gateway API
  slug: open-fiserv-cardpointe-gateway
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Cards API
  slug: open-fiserv-cards-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Charges API
  slug: open-fiserv-charges-api
- collection_type: open
  name: Fiserv CommerceHub API
  slug: open-fiserv-commercehub
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Funding API
  slug: open-fiserv-funding-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Inquire API
  slug: open-fiserv-inquire-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Limits API
  slug: open-fiserv-limits-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Parties API
  slug: open-fiserv-parties-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Payments API
  slug: open-fiserv-payments-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Profile API
  slug: open-fiserv-profile-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Refund API
  slug: open-fiserv-refund-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Refunds API
  slug: open-fiserv-refunds-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Settlement API
  slug: open-fiserv-settlement-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Signature Capture API
  slug: open-fiserv-signature-capture-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Statements API
  slug: open-fiserv-statements-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Tokens API
  slug: open-fiserv-tokens-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Transactions API
  slug: open-fiserv-transactions-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Transfers API
  slug: open-fiserv-transfers-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Verifications API
  slug: open-fiserv-verifications-api
- collection_type: open
  name: Fiserv BankingHub 3-D Secure Void API
  slug: open-fiserv-void-api
common:
- group: commercial
  href: https://artifacts.apis.io/fiserv/plans/fiserv-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fiserv-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fiserv/rate-limits/fiserv-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fiserv-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fiserv/finops/fiserv-finops.yml
  title: ''
  type: FinOps
  url: finops/fiserv-finops.yml
- group: other
  href: https://artifacts.apis.io/fiserv/capabilities/fiserv-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/fiserv-capability-edges.yml
- group: operate
  title: ''
  type: Community
  url: https://www.fiserv.com/en/forum
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fiserv.com/en/about-fiserv/privacy-notice.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fiserv.com/en/about-fiserv/terms-of-use.html
- group: agent
  href: https://artifacts.apis.io/fiserv/agentic-access/fiserv-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fiserv-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fiserv/security/fiserv-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiserv-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fiserv/authentication/fiserv-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fiserv-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Fiserv
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fiserv
- group: company
  title: ''
  type: Website
  url: https://www.fiserv.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.fiserv.com/
- group: start
  title: ''
  type: Signup
  url: https://developer.fiserv.com/
- group: design
  href: https://artifacts.apis.io/fiserv/json-ld/fiserv-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fiserv-context.jsonld
- group: docs
  href: https://artifacts.apis.io/fiserv/json-schema/fiserv-payment-transaction-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fiserv-payment-transaction-schema.json
- group: docs
  href: https://artifacts.apis.io/fiserv/json-schema/fiserv-account-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/fiserv-account-schema.json
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.fiserv.dev/llms.txt
- group: commercial
  href: https://artifacts.apis.io/fiserv/terms/fiserv-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fiserv-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fiserv/privacy/fiserv-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fiserv-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fiserv/eligibility/fiserv-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fiserv-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fiserv/ai-preferences/fiserv-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fiserv-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fiserv/data-license/fiserv-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fiserv-data-license.yml
created: '2025-02-17'
description: Fiserv is a global provider of financial services technology solutions, offering a wide range of products and services to help clients in the banking, payments, and wealth management industries.
features:
- 'Fiserv: API access via partner / B2B contracts only'
- No public API pricing published — contact enterprise sales
- Fiserv (Clover + Carat + First Data) APIs sold via commercial agreements.
finops:
- has_sources: true
  method: generated
  name: Fiserv Finops
  primary_unit: ''
  service_category: Payment Processing
  slug: fiserv-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fiserv.png
json_schemas:
- name: Fiserv Account
  property_count: 13
  slug: fiserv-account
- name: Fiserv Payment Transaction
  property_count: 14
  slug: fiserv-payment-transaction
jsonld:
- class_count: 0
  name: Fiserv Context
  property_count: 8
  slug: fiserv-context
layout: provider
modified: '2026-05-19'
name: Fiserv
nav: Providers
network: true
overview: 'Fiserv publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Payment Events, Accounts API, Authorization API, and 24 more. Tagged areas include Banking, Finance, Payments, Wealth Management, and Fortune 500.


  The Fiserv catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Fiserv''s developer surface includes authentication, documentation, signup flow, and 21 more developer resources.'
plans:
- name: Fiserv Plans Pricing
  plan_count: 1
  slug: fiserv-plans-pricing
press:
- date: ''
  title: 'Fiserv: Financial Services Technology, Mobile Banking ...'
  url: https://www.fiserv.com/en.html
- date: ''
  title: Fiserv (@fiserv) • Instagram photos and videos
  url: https://www.instagram.com/fiserv/?hl=en
- date: ''
  title: Fiserv, Inc. (FISV) Stock Price, News, Quote & History
  url: https://finance.yahoo.com/quote/FISV/
- date: ''
  title: Fiserv
  url: https://www.linkedin.com/company/fiserv
- date: ''
  title: Fiserv
  url: https://en.wikipedia.org/wiki/Fiserv
random_paper: 5
rate_limits:
- limit_count: 1
  name: Fiserv Rate Limits
  slug: fiserv-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Fiserv — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: fiserv-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Fiserv — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: fiserv-jsonschema-spectral-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 20.4
      score: 15.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 43.5
    catalog_earned_first_party: 0.0
    catalog_gap: 71.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 64.4
    developer_ergonomics: 16.7
    discoverability: 60.7
    operational_transparency: 9.5
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.0
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/fiserv/fiserv-2026-08-17T083418.png
security:
- kind: authentication
  name: Fiserv Authentication
  slug: fiserv-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Fiserv Domain Security
  slug: fiserv-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiserv
tags:
- Banking
- Finance
- Payments
- Wealth Management
- Fortune 500
- Payment Processing
website: https://www.fiserv.com/
---
