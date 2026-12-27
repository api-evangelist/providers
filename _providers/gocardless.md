---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: GoCardless Agentic Access
  operation_count: 48
  slug: gocardless-agentic-access
  summary_line: 48 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The billing_request_flows API from GoCardless — 2 operation(s) for billing_request_flows.
  name: GoCardless Billing Request Flows API
  phrasing_intents:
  - id: createBillingRequestFlow
    intent: Create a billing request flow
    question: How do I send a customer a link to pay by direct debit?
  - id: getBillingRequestFlow
    intent: Get a billing request flow
    question: Has a customer completed the authorization for a billing request flow?
  phrasing_ops: 2
  slug: gocardless-billing-request-flows-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The billing_requests API from GoCardless — 2 operation(s) for billing_requests.
  name: GoCardless Billing Requests API
  phrasing_intents:
  - id: listBillingRequests
    intent: List billing requests
    question: Which billing requests have I sent out?
  - id: createBillingRequest
    intent: Create a billing request
    question: How do I ask a customer to pay me by direct debit?
  - id: getBillingRequest
    intent: Get a billing request
    question: What is the status of a billing request?
  phrasing_ops: 3
  slug: gocardless-billing-requests-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The blocks API from GoCardless — 2 operation(s) for blocks.
  name: GoCardless Blocks API
  phrasing_intents:
  - id: createBlock
    intent: Create a fraud block
    question: How do I block a customer's payments for fraud?
  - id: getBlock
    intent: Get a fraud block
    question: What is a fraud block?
  phrasing_ops: 2
  slug: gocardless-blocks-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The creditor_bank_accounts API from GoCardless — 1 operation(s) for creditor_bank_accounts.
  name: GoCardless Creditor Bank Accounts API
  phrasing_intents:
  - id: listCreditorBankAccounts
    intent: List my creditor bank accounts
    question: Which bank accounts can I collect payments to?
  - id: createCreditorBankAccount
    intent: Add a creditor bank account
    question: How do I add a bank account so I can collect payments?
  phrasing_ops: 2
  slug: gocardless-creditor-bank-accounts-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The creditors API from GoCardless — 2 operation(s) for creditors.
  name: GoCardless Creditors API
  phrasing_intents:
  - id: listCreditors
    intent: List my creditors
    question: Which creditors have I set up in GoCardless?
  - id: getCreditor
    intent: Get a creditor
    question: How do I look up one creditor by ID?
  phrasing_ops: 2
  slug: gocardless-creditors-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The customer_bank_accounts API from GoCardless — 2 operation(s) for customer_bank_accounts.
  name: GoCardless Customer Bank Accounts API
  phrasing_intents:
  - id: listCustomerBankAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts have my customers saved?
  - id: createCustomerBankAccount
    intent: Add a customer bank account
    question: How do I let a customer save their bank account for future payments?
  - id: getCustomerBankAccount
    intent: Get a customer bank account
    question: What account details are stored for a customer?
  - id: updateCustomerBankAccount
    intent: Update a customer bank account
    question: Can I correct the details of a customer's saved bank account?
  phrasing_ops: 4
  slug: gocardless-customer-bank-accounts-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The customers API from GoCardless — 2 operation(s) for customers.
  name: GoCardless Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Which customers have signed up to my GoCardless account?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my account?
  - id: getCustomer
    intent: Get a customer
    question: What details are stored for one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I correct a customer's address or email?
  phrasing_ops: 4
  slug: gocardless-customers-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The events API from GoCardless — 2 operation(s) for events.
  name: GoCardless Events API
  phrasing_intents:
  - id: listEvents
    intent: List payment events
    question: What events have happened on my payments recently?
  - id: getEvent
    intent: Get one event
    question: What happened in a specific event?
  phrasing_ops: 2
  slug: gocardless-events-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The instalment_schedules API from GoCardless — 2 operation(s) for instalment_schedules.
  name: GoCardless Instalment Schedules API
  phrasing_intents:
  - id: listInstalmentSchedules
    intent: List instalment schedules
    question: Which instalment schedules have I set up?
  - id: createInstalmentSchedule
    intent: Create an instalment schedule
    question: How do I set up a recurring instalment schedule?
  - id: getInstalmentSchedule
    intent: Get an instalment schedule
    question: What are the instalments in one schedule?
  phrasing_ops: 3
  slug: gocardless-instalment-schedules-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The institutions API from GoCardless — 1 operation(s) for institutions.
  name: GoCardless Institutions API
  phrasing_intents:
  - id: listInstitutions
    intent: List open-banking institutions
    question: Which banks can I collect payments from with open banking?
  phrasing_ops: 1
  slug: gocardless-institutions-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The mandates API from GoCardless — 3 operation(s) for mandates.
  name: GoCardless Mandates API
  phrasing_intents:
  - id: listMandates
    intent: List mandates
    question: Which mandates have I set up for recurring payments?
  - id: createMandate
    intent: Create a mandate
    question: How do I set up a mandate so I can collect recurring payments?
  - id: getMandate
    intent: Get a mandate
    question: What are the details of a specific mandate?
  - id: updateMandate
    intent: Update a mandate
    question: Can I change the details of an existing mandate?
  - id: cancelMandate
    intent: Cancel a mandate
    question: How do I cancel a mandate so I stop collecting payments?
  phrasing_ops: 5
  slug: gocardless-mandates-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The payer_authorisations API from GoCardless — 2 operation(s) for payer_authorisations.
  name: GoCardless Payer Authorisations API
  phrasing_intents:
  - id: createPayerAuthorisation
    intent: Authorise a payer for direct debit
    question: How do I get a customer to authorise a direct debit?
  - id: getPayerAuthorisation
    intent: Get a payer authorisation
    question: Has a payer authorisation been created yet?
  phrasing_ops: 2
  slug: gocardless-payer-authorisations-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The payments API from GoCardless — 3 operation(s) for payments.
  name: GoCardless Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have been made in my account?
  - id: createPayment
    intent: Create a payment
    question: How do I create a new payment to collect money?
  - id: getPayment
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: updatePayment
    intent: Update a payment
    question: Can I change a payment after it has been created?
  - id: cancelPayment
    intent: Cancel a payment
    question: How do I cancel a payment that hasn't been collected yet?
  phrasing_ops: 5
  slug: gocardless-payments-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The payouts API from GoCardless — 2 operation(s) for payouts.
  name: GoCardless Payouts API
  phrasing_intents:
  - id: listPayouts
    intent: List payouts
    question: Which payouts have I received?
  - id: getPayout
    intent: Get a payout
    question: How do I check the status of one payout?
  phrasing_ops: 2
  slug: gocardless-payouts-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The refunds API from GoCardless — 2 operation(s) for refunds.
  name: GoCardless Refunds API
  phrasing_intents:
  - id: listRefunds
    intent: List refunds
    question: Which refunds have I issued?
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: getRefund
    intent: Get a refund
    question: What is the status of a specific refund?
  - id: updateRefund
    intent: Update a refund
    question: Can I change a refund after creating it?
  phrasing_ops: 4
  slug: gocardless-refunds-api
- baseURL: https://api.gocardless.com
  baseurl_source: declared
  description: The subscriptions API from GoCardless — 3 operation(s) for subscriptions.
  name: GoCardless Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are set up in my GoCardless account?
  - id: createSubscription
    intent: Create a subscription
    question: How do I set up a recurring subscription for a customer?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: updateSubscription
    intent: Update a subscription
    question: Can I change the amount or frequency of an existing subscription?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 5
  slug: gocardless-subscriptions-api
artifact_total: 46
asyncapis:
- description: AsyncAPI description of the GoCardless webhook surface. GoCardless POSTs a JSON envelope containing one or more events (up to 250 per request) to each subscribed `webhook_endpoint`. Every request incl
  name: GoCardless Webhooks
  slug: gocardless-asyncapi
collections:
- collection_type: open
  name: GoCardless REST billing_request_flows API
  slug: open-gocardless-billing-request-flows-api
- collection_type: open
  name: GoCardless REST billing_request_flows billing_requests API
  slug: open-gocardless-billing-requests-api
- collection_type: open
  name: GoCardless REST billing_request_flows blocks API
  slug: open-gocardless-blocks-api
- collection_type: open
  name: GoCardless REST billing_request_flows creditor_bank_accounts API
  slug: open-gocardless-creditor-bank-accounts-api
- collection_type: open
  name: GoCardless REST billing_request_flows creditors API
  slug: open-gocardless-creditors-api
- collection_type: open
  name: GoCardless REST billing_request_flows customer_bank_accounts API
  slug: open-gocardless-customer-bank-accounts-api
- collection_type: open
  name: GoCardless REST billing_request_flows customers API
  slug: open-gocardless-customers-api
- collection_type: open
  name: GoCardless REST billing_request_flows events API
  slug: open-gocardless-events-api
- collection_type: open
  name: GoCardless REST billing_request_flows instalment_schedules API
  slug: open-gocardless-instalment-schedules-api
- collection_type: open
  name: GoCardless REST billing_request_flows institutions API
  slug: open-gocardless-institutions-api
- collection_type: open
  name: GoCardless REST billing_request_flows mandates API
  slug: open-gocardless-mandates-api
- collection_type: open
  name: GoCardless REST billing_request_flows payer_authorisations API
  slug: open-gocardless-payer-authorisations-api
- collection_type: open
  name: GoCardless REST billing_request_flows payments API
  slug: open-gocardless-payments-api
- collection_type: open
  name: GoCardless REST billing_request_flows payouts API
  slug: open-gocardless-payouts-api
- collection_type: open
  name: GoCardless REST billing_request_flows refunds API
  slug: open-gocardless-refunds-api
- collection_type: open
  name: GoCardless REST billing_request_flows subscriptions API
  slug: open-gocardless-subscriptions-api
- collection_type: open
  name: GoCardless REST API
  slug: open-gocardless
common:
- group: operate
  href: https://artifacts.apis.io/gocardless/rate-limits/gocardless-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gocardless-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gocardless/plans/gocardless-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gocardless-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/gocardless/capabilities/gocardless-capability-edges.yml
  title: GoCardless Business Capability Map
  type: CapabilityMap
  url: capabilities/gocardless-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gocardless/agentic-access/gocardless-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gocardless-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gocardless/security/gocardless-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gocardless-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gocardless/security/gocardless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gocardless-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/gocardless/authentication/gocardless-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gocardless-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gocardless/security/gocardless-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gocardless-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/gocardless/scopes/gocardless-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gocardless-scopes.yml
- group: start
  href: https://artifacts.apis.io/gocardless/sandbox/gocardless-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/gocardless-sandbox.yml
- group: design
  href: https://artifacts.apis.io/gocardless/conventions/gocardless-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gocardless-conventions.yml
- group: operate
  href: https://artifacts.apis.io/gocardless/changelog/gocardless-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gocardless-changelog.yml
- group: design
  href: https://artifacts.apis.io/gocardless/components/gocardless-components.yml
  title: ''
  type: Components
  url: components/gocardless-components.yml
- group: design
  href: https://artifacts.apis.io/gocardless/data-model/gocardless-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gocardless-data-model.yml
- group: build
  href: https://artifacts.apis.io/gocardless/errors/gocardless-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/gocardless-decline-codes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gocardless
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gocardless
- group: company
  title: ''
  type: Website
  url: https://gocardless.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.gocardless.com
- group: commercial
  title: ''
  type: Pricing
  url: https://gocardless.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://manage.gocardless.com/signup
- group: operate
  title: ''
  type: Support
  url: https://hub.gocardless.com
- group: operate
  title: ''
  type: StatusPage
  url: https://www.gocardless-status.com
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.gocardless.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://gocardless.com/blog/
- group: other
  href: https://artifacts.apis.io/gocardless/compliance/gocardless-compliance.yml
  title: ''
  type: Attestations
  url: compliance/gocardless-compliance.yml
created: '2026-05-11'
description: GoCardless is a global account-to-account payments platform specializing in pull-based bank debit (UK Bacs, SEPA Direct Debit, ACH, BECS, PAD, Autogiro) and open-banking instant bank payments, used by businesses to collect recurring subscriptions, invoices, and one-off payments directly from customer bank accounts. The GoCardless REST API exposes customers, bank accounts, mandates, payments, payouts, subscriptions, refunds, events, webhooks, and verification flows. Authentication uses Bearer access tokens issued from the dashboard, with separate sandbox and live environments; every request must include a GoCardless-Version header.
finops:
- has_sources: true
  method: derived
  name: GoCardless Finops
  primary_unit: transaction
  service_category: ''
  slug: gocardless-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gocardless.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.gocardless.com over HTTP.
  name: GoCardless MCP Server
  slug: gocardless
modified: '2026-05-30'
name: GoCardless
nav: Providers
network: true
overview: 'GoCardless publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Billing Request Flows API, Billing Requests API, Blocks API, and 13 more. Tagged areas include Payments, Direct Debit, Bank Debit, Recurring Payments, and Subscription.


  The GoCardless catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  GoCardless'' developer surface includes authentication, sandbox, changelog, documentation, pricing, signup flow, support, and 19 more developer resources.'
plans:
- name: GoCardless Plans Pricing
  plan_count: 6
  slug: gocardless-plans-pricing
- name: GoCardless Price Estimates
  plan_count: 0
  slug: gocardless-price-estimates
random_paper: 23
rate_limits:
- limit_count: 0
  name: GoCardless Rate Limits
  slug: gocardless-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: GoCardless — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: gocardless-asyncapi-spectral-rules
scopes:
- name: GoCardless Scopes
  scope_count: 1
  slug: gocardless-scopes
  summary_line: 1 scope
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.63
  coverage:
    artifact_dirs: 34
    catalog_earned: 55.8
    catalog_earned_first_party: 12.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 11.4
    contract_quality: 54.6
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gocardless/gocardless-2026-06-20T181944.png
security:
- kind: authentication
  name: GoCardless Authentication
  slug: gocardless-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GoCardless Domain Security
  slug: gocardless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GoCardless Vulnerability Disclosure
  slug: gocardless-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: GoCardless Trust Center
  slug: gocardless-trust-center
  summary_line: ISO/IEC 27001, FCA authorisation, PCI DSS
slug: gocardless
tags:
- Payments
- Direct Debit
- Bank Debit
- Recurring Payments
- Subscription
- SEPA
- Bacs
- ACH
- Open Banking
- Fintech
website: https://gocardless.com
---
