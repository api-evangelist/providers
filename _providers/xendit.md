---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: verified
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
    idempotency: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Xendit Agentic Access
  operation_count: 20
  slug: xendit-agentic-access
  summary_line: 20 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Retrieve account balances by type and currency.
  name: Xendit Balance API
  phrasing_intents:
  - id: getBalance
    intent: Get my account balance
    question: How much money is in my Xendit account?
  phrasing_ops: 1
  slug: xendit-balance-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Create and manage customer records.
  name: Xendit Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer record
    question: How do I create a customer record for a shopper before taking payments?
  - id: getCustomers
    intent: Find a customer by reference ID
    question: How do I look up a customer using the reference ID I stored?
  - id: getCustomerById
    intent: Get a customer by ID
    question: How do I fetch a customer record when I have its customer ID?
  - id: updateCustomer
    intent: Update a customer record
    question: How do I change a customer's email or mobile number?
  phrasing_ops: 4
  slug: xendit-customers-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Xendit-hosted invoices / payment links.
  name: Xendit Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create a payment link invoice
    question: How do I send a customer a payment link for an amount?
  - id: getInvoices
    intent: List invoices
    question: Which of my invoices are still pending payment?
  - id: getInvoiceById
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: expireInvoice
    intent: Expire an outstanding invoice
    question: How do I stop a customer from paying an overdue invoice?
  phrasing_ops: 4
  slug: xendit-invoices-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Unified Payments API - charge end users across all channels.
  name: Xendit Payment Requests API
  phrasing_intents:
  - id: createPaymentRequest
    intent: Create a payment request
    question: How do I charge a customer through a virtual account or QR code?
  - id: getPaymentRequest
    intent: Check a payment request's status
    question: Has a payment request been paid yet?
  - id: cancelPaymentRequest
    intent: Cancel a payment request
    question: How do I stop a customer from paying a payment request?
  phrasing_ops: 3
  slug: xendit-payment-requests-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Save reusable payment methods for future and recurring charges.
  name: Xendit Payment Tokens API
  phrasing_intents:
  - id: createPaymentToken
    intent: Save a card or e-wallet for later payments
    question: How do I save a customer's card so I can charge it later?
  phrasing_ops: 1
  slug: xendit-payment-tokens-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Disburse funds to bank accounts and e-wallets.
  name: Xendit Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Disburse funds to a bank or e-wallet
    question: How do I pay out money to a vendor's bank account?
  - id: getPayoutById
    intent: Get a payout
    question: Has my payout been disbursed yet?
  - id: cancelPayout
    intent: Cancel a pending payout
    question: Can I cancel a payout before it goes out?
  phrasing_ops: 3
  slug: xendit-payouts-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: Refund successful payment requests.
  name: Xendit Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: getRefundById
    intent: Get a refund
    question: What is the status of a refund?
  phrasing_ops: 2
  slug: xendit-refunds-api
- baseURL: https://api.xendit.co
  baseurl_source: declared
  description: List and retrieve money-movement transactions.
  name: Xendit Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions
    question: Which transactions have failed on my account?
  - id: getTransactionById
    intent: Get a transaction
    question: What are the details of one transaction?
  phrasing_ops: 2
  slug: xendit-transactions-api
artifact_total: 24
collections:
- collection_type: open
  name: Xendit Balance API
  slug: open-xendit-balance-api
- collection_type: open
  name: Xendit Balance Customers API
  slug: open-xendit-customers-api
- collection_type: open
  name: Xendit Balance Invoices API
  slug: open-xendit-invoices-api
- collection_type: open
  name: Xendit Balance Payment Requests API
  slug: open-xendit-payment-requests-api
- collection_type: open
  name: Xendit Balance Payment Tokens API
  slug: open-xendit-payment-tokens-api
- collection_type: open
  name: Xendit Balance Payouts API
  slug: open-xendit-payouts-api
- collection_type: open
  name: Xendit Balance Refunds API
  slug: open-xendit-refunds-api
- collection_type: open
  name: Xendit Balance Transactions API
  slug: open-xendit-transactions-api
- collection_type: open
  name: Xendit API
  slug: open-xendit
common:
- group: other
  href: https://artifacts.apis.io/xendit/capabilities/xendit-capability-edges.yml
  title: Xendit Business Capability Map
  type: CapabilityMap
  url: capabilities/xendit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/xendit/agentic-access/xendit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xendit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/xendit/security/xendit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xendit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/xendit/authentication/xendit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xendit-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/xendit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xendit
- group: company
  title: ''
  type: Website
  url: https://www.xendit.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xendit.co
- group: commercial
  href: https://artifacts.apis.io/xendit/plans/xendit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xendit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/xendit/rate-limits/xendit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xendit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xendit/finops/xendit-finops.yml
  title: ''
  type: FinOps
  url: finops/xendit-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.xendit.co/en/blog/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/xendit/xendit-ai
created: '2026-07-12'
description: Xendit is a payments infrastructure provider for Southeast Asia, giving businesses in Indonesia, the Philippines, and the wider region a single REST API to accept payments, disburse funds, and manage money movement. The unified Payments API accepts virtual accounts, e-wallets (OVO, DANA, GoPay, ShopeePay, GCash, GrabPay, Maya), QR (QRIS / QR Ph), cards, direct debit, and retail outlets through Payment Requests and Payment Tokens; complementary APIs cover hosted Invoices, Payouts / disbursements, Balance, Transactions, Customers, and Refunds. All requests are authenticated with a secret API key over HTTP Basic against the base host https://api.xendit.co.
finops:
- has_sources: true
  method: generated
  name: Xendit Finops
  primary_unit: ''
  service_category: Payments and Financial Infrastructure
  slug: xendit-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/xendit.png
layout: provider
modified: '2026-07-12'
name: Xendit
nav: Providers
network: true
overview: 'Xendit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Balance API, Customers API, Invoices API, and 5 more. Tagged areas include Payments, Fintech, Payment Gateway, Southeast Asia, and Indonesia.


  The Xendit catalog on APIs.io includes 1 Spectral governance ruleset.


  Xendit''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Xendit Plans Pricing
  plan_count: 2
  slug: xendit-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 4
  name: Xendit Rate Limits
  slug: xendit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Xendit API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 4
  slug: xendit-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.06
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 54.7
    developer_ergonomics: 36.5
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/xendit/xendit-2026-09-02T171119.png
security:
- kind: authentication
  name: Xendit Authentication
  slug: xendit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Xendit Domain Security
  slug: xendit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xendit
tags:
- Payments
- Fintech
- Payment Gateway
- Southeast Asia
- Indonesia
- Philippines
- Disbursements
- Digital Wallet
- Virtual Accounts
- Cards
- Financial Infrastructure
website: https://www.xendit.co
---
