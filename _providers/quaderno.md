---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 28
  human_in_the_loop: 0
  name: Quaderno Agentic Access
  operation_count: 53
  slug: quaderno-agentic-access
  summary_line: 53 operations · 28 acting
api_count: 1
apis:
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Ping the API and inspect the authenticated account and rate-limit state.
  name: Quaderno Authentication API
  phrasing_intents:
  - id: ping
    intent: Check API availability and rate limit
    question: Is the Quaderno API up and how many requests do I have left?
  - id: getAuthorization
    intent: Get my account and API key details
    question: Which account and identity is my API key authenticated as?
  phrasing_ops: 2
  slug: quaderno-authentication-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Hosted checkout sessions for collecting tax-compliant payments.
  name: Quaderno Checkout API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Create a hosted checkout session
    question: How do I collect a tax-compliant payment through a hosted checkout page?
  - id: getCheckoutSession
    intent: Retrieve a checkout session
    question: What is the status of a checkout session I created?
  phrasing_ops: 2
  slug: quaderno-checkout-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Customers and vendors.
  name: Quaderno Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List customers and vendors
    question: Who are all my customers and vendors?
  - id: createContact
    intent: Create a customer or vendor
    question: How do I add a new customer or vendor?
  - id: getContact
    intent: Retrieve a contact
    question: What details are stored for one customer?
  - id: updateContact
    intent: Update a customer or vendor
    question: How do I change a customer's address or email?
  - id: deleteContact
    intent: Delete a customer or vendor
    question: How do I remove a customer from my contacts?
  phrasing_ops: 5
  slug: quaderno-contacts-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Credit notes issued against invoices.
  name: Quaderno Credits API
  phrasing_intents:
  - id: listCredits
    intent: List credit notes
    question: Which credit notes have I issued?
  - id: createCredit
    intent: Issue a credit note
    question: How do I issue a credit note to a customer?
  - id: getCredit
    intent: Retrieve a credit note
    question: What are the details of a credit note?
  - id: updateCredit
    intent: Update a credit note
    question: Can I change the items on an existing credit note?
  - id: deleteCredit
    intent: Delete a credit note
    question: How do I delete a credit note?
  phrasing_ops: 5
  slug: quaderno-credits-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Quotes and estimates issued to customers.
  name: Quaderno Estimates API
  phrasing_intents:
  - id: listEstimates
    intent: List estimates
    question: What estimates have I sent out?
  - id: createEstimate
    intent: Create an estimate
    question: How do I send a quote to a customer?
  - id: getEstimate
    intent: Retrieve an estimate
    question: How do I view one estimate?
  - id: updateEstimate
    intent: Update an estimate
    question: Can I change the items or notes on an existing estimate?
  - id: deleteEstimate
    intent: Delete an estimate
    question: Can I delete an estimate I sent by mistake?
  phrasing_ops: 5
  slug: quaderno-estimates-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Location evidence records supporting tax determination for a transaction.
  name: Quaderno Evidences API
  phrasing_intents:
  - id: listEvidences
    intent: List location evidence records
    question: Which location evidence records support my tax determination?
  phrasing_ops: 1
  slug: quaderno-evidences-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Purchases and vendor bills recorded against the account.
  name: Quaderno Expenses API
  phrasing_intents:
  - id: listExpenses
    intent: List expenses
    question: Which expenses have I recorded?
  - id: createExpense
    intent: Record an expense
    question: How do I record a business expense?
  - id: getExpense
    intent: Retrieve an expense
    question: What are the details of one expense?
  - id: updateExpense
    intent: Update an expense
    question: Can I change the contact or notes on an expense?
  - id: deleteExpense
    intent: Delete an expense
    question: How do I remove an expense I recorded by mistake?
  phrasing_ops: 5
  slug: quaderno-expenses-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Sales invoices issued to customers.
  name: Quaderno Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I sent to a customer?
  - id: createInvoice
    intent: Create an invoice
    question: How do I create an invoice for a customer?
  - id: getInvoice
    intent: Retrieve an invoice
    question: What are the details of one invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change the items or notes on an existing invoice?
  - id: deleteInvoice
    intent: Delete an invoice
    question: Can I delete an invoice I sent by mistake?
  - id: deliverInvoice
    intent: Email an invoice to the customer
    question: How do I email an invoice to the customer?
  phrasing_ops: 6
  slug: quaderno-invoices-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Reusable products and services used as document line items.
  name: Quaderno Items API
  phrasing_intents:
  - id: listItems
    intent: List catalog items
    question: What products or services are in my catalog?
  - id: createItem
    intent: Add a catalog item
    question: How do I add a product or service to my catalog?
  - id: getItem
    intent: Get a catalog item
    question: What are the details of one item in my catalog?
  - id: updateItem
    intent: Update a catalog item
    question: How do I change the price or name of an existing item?
  - id: deleteItem
    intent: Delete a catalog item
    question: How do I remove an item from my catalog?
  phrasing_ops: 5
  slug: quaderno-items-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Payments recorded against invoices, credits, and expenses.
  name: Quaderno Payments API
  phrasing_intents:
  - id: createInvoicePayment
    intent: Record a payment against an invoice
    question: How do I record a customer's payment against an invoice?
  - id: deleteInvoicePayment
    intent: Remove a payment from an invoice
    question: How do I remove a payment from an invoice?
  phrasing_ops: 2
  slug: quaderno-payments-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Recurring document templates that auto-generate invoices.
  name: Quaderno Recurring API
  phrasing_intents:
  - id: listRecurring
    intent: List recurring documents
    question: Which recurring invoices or credit notes are set up?
  - id: createRecurring
    intent: Create a recurring document
    question: How do I bill a customer on a recurring schedule?
  - id: getRecurring
    intent: Retrieve a recurring document
    question: What are the settings of one recurring document?
  - id: updateRecurring
    intent: Update a recurring document
    question: Can I change the frequency of an existing recurring document?
  - id: deleteRecurring
    intent: Delete a recurring document
    question: How do I stop a recurring schedule permanently?
  phrasing_ops: 5
  slug: quaderno-recurring-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Real-time tax rate calculation, jurisdictions, tax codes, and tax ID validation.
  name: Quaderno Taxes API
  phrasing_intents:
  - id: calculateTaxRate
    intent: Calculate the tax rate for a sale
    question: What VAT rate applies to a sale to a customer in a given country?
  - id: validateTaxId
    intent: Validate a VAT or tax ID
    question: Is a customer's VAT number valid in its country?
  - id: listTaxJurisdictions
    intent: List tax jurisdictions
    question: Which countries and regions is my account registered in for tax purposes?
  - id: listTaxCodes
    intent: List product tax codes
    question: What product tax codes can I use to classify item taxability?
  phrasing_ops: 4
  slug: quaderno-taxes-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Unified sales transactions that both record a sale and calculate tax.
  name: Quaderno Transactions API
  phrasing_intents:
  - id: createTransaction
    intent: Record a sale with tax
    question: How do I record a sale and its tax in one call?
  phrasing_ops: 1
  slug: quaderno-transactions-api
- baseURL: https://ACCOUNT_NAME.quadernoapp.com/api
  baseurl_source: declared
  description: Subscriptions that deliver real-time event notifications to your app.
  name: Quaderno Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhooks
    question: Which URLs am I receiving webhook notifications on?
  - id: createWebhook
    intent: Subscribe a URL to events
    question: How do I get notified when an invoice is created or paid?
  - id: getWebhook
    intent: Retrieve a webhook
    question: What URL and events does a specific webhook subscribe to?
  - id: updateWebhook
    intent: Change a webhook's URL or events
    question: Can I point an existing webhook at a new URL?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop receiving webhook notifications for a URL?
  phrasing_ops: 5
  slug: quaderno-webhooks-api
artifact_total: 36
collections:
- collection_type: open
  name: Quaderno Authentication API
  slug: open-quaderno-authentication-api
- collection_type: open
  name: Quaderno Authentication Checkout API
  slug: open-quaderno-checkout-api
- collection_type: open
  name: Quaderno Authentication Contacts API
  slug: open-quaderno-contacts-api
- collection_type: open
  name: Quaderno Authentication Credits API
  slug: open-quaderno-credits-api
- collection_type: open
  name: Quaderno Authentication Estimates API
  slug: open-quaderno-estimates-api
- collection_type: open
  name: Quaderno Authentication Evidences API
  slug: open-quaderno-evidences-api
- collection_type: open
  name: Quaderno Authentication Expenses API
  slug: open-quaderno-expenses-api
- collection_type: open
  name: Quaderno Authentication Invoices API
  slug: open-quaderno-invoices-api
- collection_type: open
  name: Quaderno Authentication Items API
  slug: open-quaderno-items-api
- collection_type: open
  name: Quaderno Authentication Payments API
  slug: open-quaderno-payments-api
- collection_type: open
  name: Quaderno Authentication Recurring API
  slug: open-quaderno-recurring-api
- collection_type: open
  name: Quaderno Authentication Taxes API
  slug: open-quaderno-taxes-api
- collection_type: open
  name: Quaderno Authentication Transactions API
  slug: open-quaderno-transactions-api
- collection_type: open
  name: Quaderno Authentication Webhooks API
  slug: open-quaderno-webhooks-api
- collection_type: open
  name: Quaderno API
  slug: open-quaderno
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://quaderno.io/rss.xml
- group: other
  href: https://artifacts.apis.io/quaderno/capabilities/quaderno-capability-edges.yml
  title: Quaderno Business Capability Map
  type: CapabilityMap
  url: capabilities/quaderno-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quaderno/agentic-access/quaderno-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quaderno-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quaderno/security/quaderno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quaderno-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quaderno/authentication/quaderno-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quaderno-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/quaderno
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quaderno
- group: company
  title: ''
  type: Website
  url: https://quaderno.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.quaderno.io
- group: commercial
  href: https://artifacts.apis.io/quaderno/plans/quaderno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quaderno-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quaderno/rate-limits/quaderno-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quaderno-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quaderno/finops/quaderno-finops.yml
  title: ''
  type: FinOps
  url: finops/quaderno-finops.yml
created: '2026-07-03'
description: Quaderno is a tax compliance, invoicing, and sales-tax / VAT automation platform. Its REST API calculates the correct sales tax, VAT, and GST in real time for any jurisdiction, then issues tax-compliant invoices, credit notes, estimates, and receipts. The account-scoped API (https://ACCOUNT_NAME.quadernoapp.com/api) covers contacts, items, invoices, credits, estimates, expenses, recurring documents, payments, unified sales transactions, hosted Checkout sessions, and webhooks, plus a tax engine for rate calculation, jurisdictions, tax codes, and tax ID validation. Requests use HTTP Basic Auth with a private API key and return JSON; every endpoint path ends in .json.
finops:
- has_sources: true
  method: generated
  name: Quaderno Finops
  primary_unit: ''
  service_category: Tax Compliance and Billing
  slug: quaderno-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quaderno.png
layout: provider
modified: '2026-10-06'
name: Quaderno
nav: Providers
network: true
overview: 'Quaderno publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Authentication API, Checkout API, Contacts API, and 11 more. Tagged areas include Tax Compliance, Sales Tax, VAT, Invoicing, and Billing.


  The Quaderno catalog on APIs.io includes 1 Spectral governance ruleset.


  Quaderno''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Quaderno Plans Pricing
  plan_count: 5
  slug: quaderno-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: Quaderno Rate Limits
  slug: quaderno-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Quaderno API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 2
  slug: quaderno-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.9
    developer_ergonomics: 29.1
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quaderno/quaderno-2026-09-02T152547.png
security:
- kind: authentication
  name: Quaderno Authentication
  slug: quaderno-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quaderno Domain Security
  slug: quaderno-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quaderno
tags:
- Tax Compliance
- Sales Tax
- VAT
- Invoicing
- Billing
- Fintech
- Tax
website: https://quaderno.io
---
