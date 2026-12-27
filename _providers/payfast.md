---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: PayFast Agentic Access
  operation_count: 17
  slug: payfast-agentic-access
  summary_line: 17 operations · 9 acting
api_count: 1
apis:
- description: REST API for managing recurring billing subscriptions, including fetching subscription details, pausing, unpausing, cancelling, updating subscription parameters, and processing adhoc charges against e
  name: PayFast Subscriptions API
  slug: payfast-subscriptions-api-2
- description: REST API for managing tokenized recurring card payment agreements, allowing merchants to charge customers at future dates and amounts without storing card details directly. Supports adhoc charges on s
  name: PayFast Tokenization API
  slug: payfast-tokenization-api-2
- description: REST API for querying merchant transaction history with support for date range queries, daily summaries, weekly aggregations, and monthly aggregations, enabling merchants to reconcile payments program
  name: PayFast Transaction History API
  slug: payfast-transaction-history-api-2
- description: REST API for querying individual credit card transaction details by transaction ID, giving merchants programmatic access to card payment records.
  name: PayFast Credit Card Transactions API
  slug: payfast-credit-card-transactions-api-2
- description: REST API for merchants to initiate and track refunds on completed transactions, specifying refund amount, reason, and account type for disbursement back to the customer.
  name: PayFast Refunds API
  slug: payfast-refunds-api-2
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Query individual credit card transaction details
  name: PayFast Credit Card Transactions API
  phrasing_intents:
  - id: fetchCreditCardTransaction
    intent: Get a credit card transaction
    question: How do I look up a credit card transaction by its token?
  phrasing_ops: 1
  slug: payfast-credit-card-transactions-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Validate ITN (Instant Transaction Notification) webhooks
  name: PayFast Notifications API
  phrasing_intents:
  - id: validateITN
    intent: Validate a PayFast webhook notification
    question: How do I check that a PayFast Instant Transaction Notification really came from PayFast?
  phrasing_ops: 1
  slug: payfast-notifications-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Generate payment identifiers for embedded (onsite) checkout flows
  name: PayFast Onsite Checkout API
  phrasing_intents:
  - id: generatePaymentIdentifier
    intent: Generate an onsite payment identifier
    question: How do I get a UUID to render the PayFast embedded checkout form?
  phrasing_ops: 1
  slug: payfast-onsite-checkout-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Standard redirect-based payment form integration
  name: PayFast Payment Form API
  phrasing_intents:
  - id: initiatePayment
    intent: Start a payment redirect checkout
    question: How do I send a customer to PayFast to pay for an order?
  phrasing_ops: 1
  slug: payfast-payment-form-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Initiate and track refunds on completed transactions
  name: PayFast Refunds API
  phrasing_intents:
  - id: fetchRefund
    intent: Get a refund's details
    question: What are the details of a refund I already issued?
  - id: createRefund
    intent: Refund a completed transaction
    question: How do I refund a customer's completed transaction?
  phrasing_ops: 2
  slug: payfast-refunds-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Manage recurring billing subscription agreements
  name: PayFast Subscriptions API
  phrasing_intents:
  - id: fetchSubscription
    intent: Get a recurring billing subscription
    question: What are the current details of a recurring billing subscription?
  - id: pauseSubscription
    intent: Pause a recurring billing subscription
    question: How do I pause a customer's subscription for a few billing cycles?
  - id: unpauseSubscription
    intent: Resume a paused subscription
    question: How do I resume a subscription that was paused?
  - id: cancelSubscription
    intent: Cancel a recurring billing subscription
    question: How do I permanently cancel a customer's subscription?
  - id: updateSubscription
    intent: Change a subscription's billing amount or frequency
    question: How do I change the amount a customer pays on a recurring subscription?
  - id: adhocSubscriptionCharge
    intent: Charge a subscription token once
    question: How do I bill a customer a one-off charge against their subscription token?
  phrasing_ops: 6
  slug: payfast-subscriptions-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Manage tokenized card payment agreements (adhoc charges)
  name: PayFast Tokenization API
  phrasing_intents:
  - id: adhocSubscriptionCharge
    intent: Charge a subscription token ad hoc
    question: How do I bill a customer's tokenized card for a one-off item?
  phrasing_ops: 1
  slug: payfast-tokenization-api
- baseURL: https://api.payfast.co.za
  baseurl_source: declared
  description: Query merchant transaction history with date range and aggregations
  name: PayFast Transaction History API
  phrasing_intents:
  - id: getTransactionHistoryRange
    intent: Get a merchant's transaction history for a date range
    question: How do I pull all my transactions between two dates?
  - id: getDailyTransactionHistory
    intent: Get the daily transaction summary for a date
    question: What were my total transactions for one day?
  - id: getWeeklyTransactionHistory
    intent: Get the weekly transaction summary for a week
    question: How much did I take in payments for the week containing a given date?
  - id: getMonthlyTransactionHistory
    intent: Get the monthly transaction summary for a month
    question: What were my total transactions for a whole month?
  phrasing_ops: 4
  slug: payfast-transaction-history-api
artifact_total: 52
collections:
- collection_type: open
  name: PayFast Credit Card Transactions API
  slug: open-payfast-credit-card-transactions-api
- collection_type: open
  name: PayFast Credit Card Transactions Notifications API
  slug: open-payfast-notifications-api
- collection_type: open
  name: PayFast Credit Card Transactions Onsite Checkout API
  slug: open-payfast-onsite-checkout-api
- collection_type: open
  name: PayFast Credit Card Transactions Payment Form API
  slug: open-payfast-payment-form-api
- collection_type: open
  name: PayFast Credit Card Transactions Refunds API
  slug: open-payfast-refunds-api
- collection_type: open
  name: PayFast Credit Card Transactions Subscriptions API
  slug: open-payfast-subscriptions-api
- collection_type: open
  name: PayFast Credit Card Transactions Tokenization API
  slug: open-payfast-tokenization-api
- collection_type: open
  name: PayFast Credit Card Transactions Transaction History API
  slug: open-payfast-transaction-history-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.payfast.co.za/docs#step_1_form_fields
- group: design
  href: https://artifacts.apis.io/payfast/rules/payfast-rules.yml
  title: ''
  type: Spectral
  url: rules/payfast-rules.yml
- group: design
  href: https://artifacts.apis.io/payfast/rules/payfast-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/payfast-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/payfast/json-ld/payfast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/payfast-context.jsonld
- group: design
  href: https://artifacts.apis.io/payfast/vocabulary/payfast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/payfast-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/payfast/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payfast/data-model/payfast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payfast-data-model.yml
- group: design
  href: https://artifacts.apis.io/payfast/errors/payfast-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payfast-problem-types.yml
- group: design
  href: https://artifacts.apis.io/payfast/conformance/payfast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payfast-conformance.yml
- group: other
  href: https://artifacts.apis.io/payfast/overlays/payfast-credit-card-transactions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payfast-credit-card-transactions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/payfast/llms/payfast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payfast-llms.txt
- group: other
  href: https://artifacts.apis.io/payfast/hosts/payfast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/payfast-hosts.yml
- group: build
  href: https://artifacts.apis.io/payfast/integrations/payfast-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/payfast-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/payfast/vendors/payfast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/payfast-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payfast.io/privacy-policy/
- group: start
  title: ''
  type: Login
  url: https://payfast.io/user/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.payfast.co.za/documentation/
- group: other
  href: https://artifacts.apis.io/payfast/capabilities/payfast-capability-edges.yml
  title: PayFast Business Capability Map
  type: CapabilityMap
  url: capabilities/payfast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/payfast/agentic-access/payfast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payfast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payfast/security/payfast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payfast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/payfast/authentication/payfast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payfast-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://payfast.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.payfast.co.za/documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Payfast
- group: commercial
  title: ''
  type: Pricing
  url: https://payfast.io/fees
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payfast.io
- group: company
  title: ''
  type: Blog
  url: https://payfast.io/resources
- group: operate
  title: ''
  type: Support
  url: https://support.payfast.help
- group: commercial
  href: https://artifacts.apis.io/payfast/plans/payfast-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payfast-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/payfast/rate-limits/payfast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/payfast-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/payfast/finops/payfast-finops.yml
  title: ''
  type: FinOps
  url: finops/payfast-finops.yml
- group: auth
  title: ''
  type: Authentication
  url: https://developers.payfast.co.za/documentation
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.payfast.co.za
coverage:
  checked: '2026-12-10'
  detail: Developer docs at https://developers.payfast.co.za/openapi.json return HTML requiring JavaScript, no machine‑readable spec found.
  evidence:
  - status: 200
    url: https://developers.payfast.co.za/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: South African payment gateway providing REST APIs for online payment processing, subscription billing, tokenized recurring card payments, onsite checkout, QR code payments, instant EFT bank transfers, and merchant refunds. Trusted by 80,000+ South African businesses and certified PCI-DSS Level 1.
examples:
- key_count: 4
  name: Adhoc Charge
  slug: adhoc-charge
- key_count: 4
  name: Create Refund
  slug: create-refund
- key_count: 4
  name: Fetch Subscription
  slug: fetch-subscription
- key_count: 4
  name: Initiate Payment
  slug: initiate-payment
- key_count: 3
  name: Subscription Recurring Billing
  slug: subscription-recurring-billing
- key_count: 4
  name: Transaction History Range
  slug: transaction-history-range
finops:
- has_sources: false
  method: generated
  name: PayFast Finops
  primary_unit: ''
  service_category: ''
  slug: payfast-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/payfast.png
json_schemas:
- name: AdhocChargeRequest
  property_count: 4
  slug: payfast-adhoc-charge-request
- name: AdhocChargeResponse
  property_count: 3
  slug: payfast-adhoc-charge-response
- name: CreditCardTransactionResponse
  property_count: 3
  slug: payfast-credit-card-transaction-response
- name: OnsitePaymentRequest
  property_count: 16
  slug: payfast-onsite-payment-request
- name: PaymentFormRequest
  property_count: 36
  slug: payfast-payment-form-request
- name: PayFast Payment Form Request
  property_count: 36
  slug: payfast-payment-form
- name: RefundRequest
  property_count: 4
  slug: payfast-refund-request
- name: PayFast Refund Request
  property_count: 4
  slug: payfast-refund-request
- name: RefundResponse
  property_count: 3
  slug: payfast-refund-response
- name: SubscriptionActionResponse
  property_count: 3
  slug: payfast-subscription-action-response
- name: SubscriptionResponse
  property_count: 3
  slug: payfast-subscription-response
- name: PayFast Subscription Update Request
  property_count: 4
  slug: payfast-subscription-update
- name: TransactionHistoryResponse
  property_count: 3
  slug: payfast-transaction-history-response
jsonld:
- class_count: 12
  name: Payfast Context
  property_count: 52
  slug: payfast-context
- class_count: 0
  name: Payfast Context
  property_count: 0
  slug: payfast
layout: provider
modified: '2026-06-13'
name: PayFast
nav: Providers
network: true
overview: 'PayFast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Credit Card Transactions API, Notifications API, Onsite Checkout API, and 10 more. Tagged areas include Payments, Payment Gateway, South Africa, Subscription, and Recurring Billing.


  The PayFast catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  PayFast''s developer surface includes getting-started guide, authentication, documentation, pricing, engineering blog, support, sandbox, and 26 more developer resources.'
plans:
- name: PayFast Plans Pricing
  plan_count: 2
  slug: payfast-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: PayFast Rate Limits
  slug: payfast-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PayFast — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: payfast-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: PayFast API Rules
  rule_count: 69
  severity_counts:
    error: 63
    hint: 0
    info: 3
    warn: 3
  slug: payfast-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 19.5
      score: 21.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.37
  coverage:
    artifact_dirs: 32
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payfast/payfast-2026-06-20T191452.png
security:
- kind: authentication
  name: PayFast Authentication
  slug: payfast-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PayFast Domain Security
  slug: payfast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: payfast-refund-transaction
  slug: payfast-refund-transaction
  url: https://artifacts.apis.io/payfast/skills/payfast-refund-transaction.md
- name: payfast-subscription-cancel
  slug: payfast-subscription-cancel
  url: https://artifacts.apis.io/payfast/skills/payfast-subscription-cancel.md
slug: payfast
tags:
- Payments
- Payment Gateway
- South Africa
- Subscription
- Recurring Billing
- Tokenization
- Instant EFT
- QR Code Payments
- Refunds
- Fintech
website: https://payfast.io
---
