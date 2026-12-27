---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: XRPay Agentic Access
  operation_count: 45
  slug: xrpay-agentic-access
  summary_line: 45 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Connected account API from XRPay — 3 operation(s) for connected account.
  name: XRPay Connected account API
  phrasing_intents:
  - id: retrieveConnectedAccount
    intent: Get the connected merchant
    question: Which merchant is my access token connected to?
  - id: retrieveConnectedAccountCapabilities
    intent: List ready payment methods and settlement destinations
    question: Which payment methods and settlement destinations are ready for me to use?
  - id: revokeConnectedAccountConnection
    intent: Revoke the current platform connection
    question: How do I disconnect my platform connection?
  phrasing_ops: 3
  slug: xrpay-connected-account-api
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Payment intents API from XRPay — 5 operation(s) for payment intents.
  name: XRPay Payment intents API
  phrasing_intents:
  - id: retrieveAccountCapabilities
    intent: List ready payment methods and settlement
    question: Which payment methods and settlement options are ready for my merchant account?
  - id: listPaymentIntents
    intent: List payment intents
    question: Which payment intents have I created?
  - id: createPaymentIntent
    intent: Create a payment intent
    question: How do I create a payment intent for a customer?
  - id: retrievePaymentIntent
    intent: Retrieve a payment intent
    question: What is the status of a payment intent?
  - id: cancelPaymentIntent
    intent: Cancel an unpaid payment intent
    question: Can I cancel a payment intent before it is paid?
  - id: confirmPaymentIntent
    intent: Submit a Mobile Money one-time code
    question: How do I confirm a Mobile Money payment with an OTP?
  phrasing_ops: 6
  slug: xrpay-payment-intents-api
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Payouts API from XRPay — 8 operation(s) for payouts.
  name: XRPay Payouts API
  phrasing_intents:
  - id: retrievePayoutBalances
    intent: Check payout balances
    question: How much money can I withdraw from my payout balances?
  - id: listPayoutCapabilities
    intent: List payout corridors and limits
    question: Which payout corridors are available in a given country?
  - id: listPayoutInstitutions
    intent: List banks and Mobile Money operators
    question: Which banks and Mobile Money operators can I payout to?
  - id: listPayoutDestinations
    intent: List payout destinations
    question: Which payout destinations have I saved?
  - id: createPayoutDestination
    intent: Add a payout destination
    question: How do I add a bank account or Mobile Money number as a payout destination?
  - id: retrievePayoutDestination
    intent: Look up a payout destination
    question: What account number and name are on a saved payout destination?
  - id: deletePayoutDestination
    intent: Remove a payout destination
    question: How do I deactivate a payout destination?
  - id: createPayoutQuote
    intent: Quote a payout
    question: How much will a payout cost me before I send it?
  phrasing_ops: 11
  slug: xrpay-payouts-api
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Payroll API from XRPay — 9 operation(s) for payroll.
  name: XRPay Payroll API
  phrasing_intents:
  - id: listPayrollEmployees
    intent: List employees on the payroll
    question: Which employees are set up on the payroll?
  - id: createPayrollEmployee
    intent: Add an employee with a fixed salary
    question: How do I add a new employee to the payroll with a set salary?
  - id: retrievePayrollEmployee
    intent: Get one payroll employee
    question: What salary and status does a particular employee have?
  - id: updatePayrollEmployee
    intent: Change an employee's salary or status
    question: Can I raise an employee's salary or change their payroll status?
  - id: deletePayrollEmployee
    intent: Deactivate a payroll employee
    question: How do I remove an employee from the payroll?
  - id: createPayrollDestinationInvitation
    intent: Invite an employee to set up a payout destination
    question: How do I send an invitation for an employee to set up their payout destination?
  - id: listPayrollRuns
    intent: List payroll runs
    question: What payroll runs have been created?
  - id: createPayrollRun
    intent: Create a provider-balance payroll run
    question: How do I create a payroll run funded from my provider balance?
  phrasing_ops: 14
  slug: xrpay-payroll-api
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Refunds API from XRPay — 2 operation(s) for refunds.
  name: XRPay Refunds API
  phrasing_intents:
  - id: listRefunds
    intent: List refunds
    question: Which refunds have been issued on a payment intent?
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: retrieveRefund
    intent: Get a refund
    question: What is the status of a refund I issued?
  phrasing_ops: 3
  slug: xrpay-refunds-api
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Sandbox API from XRPay — 2 operation(s) for sandbox.
  name: XRPay Sandbox API
  slug: xrpay-sandbox-api
- baseURL: https://api.xrpay.it
  baseurl_source: declared
  description: The Webhooks API from XRPay — 3 operation(s) for webhooks.
  name: XRPay Webhooks API
  phrasing_intents:
  - id: listWebhookEndpoints
    intent: List my webhook endpoints
    question: Which webhook URLs have I registered for test and live?
  - id: createWebhookEndpoint
    intent: Register a webhook endpoint
    question: How do I get payment events sent to my server by HTTPS?
  - id: deleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook from being sent to a URL?
  - id: listWebhookDeliveries
    intent: List webhook delivery attempts
    question: Which webhook deliveries failed and how many times were they retried?
  - id: replayWebhookDelivery
    intent: Replay a failed webhook delivery
    question: My server missed a webhook delivery; can I send it again?
  - id: rotateWebhookSecret
    intent: Rotate a webhook signing secret
    question: How do I rotate the signing secret on an existing webhook endpoint?
  phrasing_ops: 6
  slug: xrpay-webhooks-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/xrpay/capabilities/xrpay-capability-edges.yml
  title: XRPay Business Capability Map
  type: CapabilityMap
  url: capabilities/xrpay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xrpay/agentic-access/xrpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xrpay-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xrpay/plans/xrpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xrpay-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xrpay/rules/xrpay-rules.yml
  title: ''
  type: Spectral
  url: rules/xrpay-rules.yml
- group: design
  href: https://artifacts.apis.io/xrpay/json-ld/xrpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xrpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/xrpay/vocabulary/xrpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xrpay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xrpay/data-model/xrpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xrpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/xrpay/conventions/xrpay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xrpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/xrpay/conventions/xrpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xrpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/xrpay/errors/xrpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xrpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xrpay/conformance/xrpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xrpay-conformance.yml
- group: other
  href: https://artifacts.apis.io/xrpay/hosts/xrpay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xrpay-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.xrpay.it/trust
- group: operate
  title: ''
  type: StatusPage
  url: https://www.xrpay.it/status
- group: auth
  href: https://artifacts.apis.io/xrpay/authentication/xrpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xrpay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xrpay/security/xrpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xrpay-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.xrpay.it/
- group: docs
  title: ''
  type: APIReference
  url: https://api.xrpay.it/docs/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.xrpay.it/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.xrpay.it/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.xrpay.it/dashboard/developers/connect
- group: company
  title: ''
  type: Blog
  url: https://www.xrpay.it/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.xrpay.it/changelog
- group: start
  title: ''
  type: Login
  url: https://www.xrpay.it/login
- group: start
  title: ''
  type: SignUp
  url: https://www.xrpay.it/signup?plan=starter
- group: commercial
  title: ''
  type: Pricing
  url: https://www.xrpay.it/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xrpay.it/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xrpay.it/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.xrpay.it/support
- group: commercial
  href: https://artifacts.apis.io/xrpay/terms/xrpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xrpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xrpay/privacy/xrpay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xrpay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xrpay/eligibility/xrpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xrpay-eligibility.yml
created: '2026-10-09'
description: XRPay, built by Xbit Innovations, is a merchant payments platform whose Cashier API lets businesses create payment intents, issue refunds, receive webhooks and connect platform apps (XRPay Connect). The REST API at api.xrpay.it is described by a published OpenAPI 3.1 document and secured with bearer secret keys or Connect access tokens.
finops:
- has_sources: true
  method: derived
  name: XRPay Finops
  primary_unit: subscription
  service_category: ''
  slug: xrpay-finops
  template: false
json_schemas:
- name: PaymentIntentCreate
  property_count: 19
  slug: xrpay-payment-intent-create
- name: PaymentIntent
  property_count: 31
  slug: xrpay-payment-intent
- name: PayoutQuote
  property_count: 17
  slug: xrpay-payout-quote
- name: Payout
  property_count: 16
  slug: xrpay-payout
- name: PayrollRun
  property_count: 13
  slug: xrpay-payroll-run
- name: RefundCreate
  property_count: 4
  slug: xrpay-refund-create
- name: RefundList
  property_count: 3
  slug: xrpay-refund-list
- name: Refund
  property_count: 17
  slug: xrpay-refund
- name: WebhookEndpointCreate
  property_count: 3
  slug: xrpay-webhook-endpoint-create
jsonld:
- class_count: 26
  name: Xrpay Context
  property_count: 115
  slug: xrpay-context
layout: provider
modified: '2026-10-09'
name: XRPay
nav: Providers
network: true
overview: 'XRPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Connected account API, Payment intents API, Payouts API, and 4 more. Tagged areas include Company, Payments, Merchant Payments, Refunds, and Webhook.


  The XRPay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XRPay''s developer surface includes authentication, API reference, documentation, getting-started guide, engineering blog, changelog, signup flow, and 25 more developer resources.'
plans:
- name: XRPay Plans Pricing
  plan_count: 3
  slug: xrpay-plans-pricing
- name: XRPay Price Estimates
  plan_count: 0
  slug: xrpay-price-estimates
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: XRPay API Rules
  rule_count: 11
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 0
  slug: xrpay-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.58
      facet: regulatory
      mean: 19.5
      score: 23.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.94
  coverage:
    artifact_dirs: 31
    catalog_earned: 75.0
    catalog_earned_first_party: 12.0
    catalog_gap: 40.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 19.7
    contract_quality: 74.2
    developer_ergonomics: 55.8
    discoverability: 62.5
    operational_transparency: 28.6
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xrpay/xrpay-2026-10-11T194906.png
security:
- kind: authentication
  name: XRPay Authentication
  slug: xrpay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: XRPay Domain Security
  slug: xrpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xrpay
tags:
- Company
- Payments
- Merchant Payments
- Refunds
- Webhook
- Fintech
website: https://www.xrpay.it/
---
