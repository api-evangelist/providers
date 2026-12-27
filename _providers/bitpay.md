---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: false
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
    pagination_ratio: false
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
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: BitPay Agentic Access
  operation_count: 24
  slug: bitpay-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- baseURL: https://bitpay.com
  baseurl_source: spec
  description: Manage payment requests sent to specific buyers with fixed-price line items typically denominated in fiat currency. Supports email billing and recurring payment scheduling via subscriptions.
  name: BitPay Bills API
  phrasing_intents:
  - id: createBill
    intent: Send a bill to a customer
    question: How do I send an invoice to a customer?
  - id: listBills
    intent: List bills
    question: Which bills have I sent out?
  - id: getBill
    intent: Retrieve a bill
    question: What are the details of a specific bill?
  - id: updateBill
    intent: Update an unpaid bill
    question: Can I change a bill after it's sent?
  - id: deliverBill
    intent: Email a bill to the recipient
    question: How do I send a bill by email?
  phrasing_ops: 5
  slug: bitpay-bills-api
- baseURL: https://bitpay.com
  baseurl_source: spec
  description: Submit cryptocurrency withdrawal payments to active BitPay recipients for customer payouts, marketplace disbursements, affiliate networks, and payroll processing.
  name: BitPay Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Send a payout to a recipient
    question: How do I pay out funds to a recipient?
  - id: listPayouts
    intent: List payouts
    question: Which payouts have been sent out to my recipients?
  - id: getPayout
    intent: Retrieve a payout
    question: What is the status of a specific payout?
  - id: cancelPayout
    intent: Cancel an unprocessed payout
    question: Can I cancel a payout before it is processed?
  phrasing_ops: 4
  slug: bitpay-payouts-api
- baseURL: https://bitpay.com
  baseurl_source: spec
  description: Process full or partial refunds associated with invoices. Supports automatic handling of underpaid and overpaid amounts with cryptocurrency refund workflows.
  name: BitPay Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund part or all of an invoice
    question: How do I refund a customer who paid with cryptocurrency?
  - id: listRefunds
    intent: List refunds on an invoice
    question: Which refunds have been issued against a paid invoice?
  - id: getRefund
    intent: Get a refund on an invoice
    question: What is the status of a refund I requested?
  - id: cancelRefund
    intent: Cancel an unprocessed refund
    question: Can I cancel a refund request before it is processed?
  phrasing_ops: 4
  slug: bitpay-refunds-api
- baseURL: https://bitpay.com
  baseurl_source: spec
  description: Access transfer reports documenting payment profits settled from BitPay to merchant bank accounts and cryptocurrency wallets. Supports USD, EUR, GBP, CAD, AUD, NZD, MXN, and major cryptocurrencies.
  name: BitPay Settlements API
  phrasing_intents:
  - id: listSettlements
    intent: List bank and wallet settlements
    question: How much has BitPay settled into my bank account this month?
  - id: getSettlement
    intent: Get a settlement report
    question: What are the details of one settlement?
  - id: getSettlementReconciliationReport
    intent: Get a settlement's reconciliation report
    question: Can I reconcile a settlement against my books with a detailed report?
  phrasing_ops: 3
  slug: bitpay-settlements-api
- baseURL: https://bitpay.com
  baseurl_source: spec
  conformant_ops: 1
  description: Retrieve exchange rate data representing fiat currency equivalents per cryptocurrency unit. Supports BTC, ETH, BCH, XRP, DOGE, and stablecoins against major fiat currencies.
  name: BitPay Rates API
  phrasing_intents:
  - id: getRates
    intent: Get all cryptocurrency exchange rates
    question: What is the current exchange rate of Bitcoin and Ethereum against every supported fiat currency?
  - id: getRatesForCurrency
    intent: Get exchange rates for one cryptocurrency
    question: What is the current rate of Bitcoin against all supported fiat currencies?
  - id: getRate
    intent: Get the exchange rate for one crypto/fiat pair
    question: What is the current exchange rate of Bitcoin to US dollars?
  phrasing_ops: 3
  slug: bitpay-rates-api
- baseURL: https://bitpay.com
  baseurl_source: spec
  description: Access account balance records by currency and track individual ledger entries. Provides accounting data for merchant financial reconciliation.
  name: BitPay Ledgers API
  phrasing_intents:
  - id: listLedgers
    intent: List account balance records by currency
    question: How do I see my account balance history in each currency?
  - id: getLedgerEntries
    intent: Get ledger entries for a currency
    question: Can I pull individual ledger entries for a currency?
  phrasing_ops: 2
  slug: bitpay-ledgers-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  description: Manage payment requests sent to specific buyers with fixed-price line items.
  name: BitPay Bills API
  phrasing_intents:
  - id: createBill
    intent: Send a bill to a customer
    question: How do I send an invoice to a customer?
  - id: listBills
    intent: List bills
    question: Which bills have I sent out?
  - id: getBill
    intent: Retrieve a bill
    question: What are the details of a specific bill?
  - id: updateBill
    intent: Update an unpaid bill
    question: Can I change a bill after it's sent?
  - id: deliverBill
    intent: Email a bill to the recipient
    question: How do I send a bill by email?
  phrasing_ops: 5
  slug: bitpay-bills-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  description: Create and manage time-sensitive payment requests with fixed prices in fiat or cryptocurrency.
  name: BitPay Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create a time-sensitive cryptocurrency invoice
    question: How do I create a payment request that locks a fiat price in Bitcoin?
  - id: listInvoices
    intent: List invoices
    question: Which invoices have I created in a date range?
  - id: getInvoice
    intent: Retrieve an invoice
    question: What is the status of a specific invoice?
  phrasing_ops: 3
  slug: bitpay-invoices-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  description: Access account balance records by currency and track individual ledger entries.
  name: BitPay Ledgers API
  phrasing_intents:
  - id: listLedgers
    intent: List account balance records by currency
    question: How do I see my account balance history in each currency?
  - id: getLedgerEntries
    intent: Get ledger entries for a currency
    question: Can I pull individual ledger entries for a currency?
  phrasing_ops: 2
  slug: bitpay-ledgers-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  description: Submit cryptocurrency withdrawal payments to active BitPay recipients.
  name: BitPay Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Send a payout to a recipient
    question: How do I pay out funds to a recipient?
  - id: listPayouts
    intent: List payouts
    question: Which payouts have been sent out to my recipients?
  - id: getPayout
    intent: Retrieve a payout
    question: What is the status of a specific payout?
  - id: cancelPayout
    intent: Cancel an unprocessed payout
    question: Can I cancel a payout before it is processed?
  phrasing_ops: 4
  slug: bitpay-payouts-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve exchange rate data representing fiat currency equivalents per cryptocurrency unit.
  name: BitPay Rates API
  phrasing_intents:
  - id: getRates
    intent: Get all cryptocurrency exchange rates
    question: What is the current exchange rate of Bitcoin and Ethereum against every supported fiat currency?
  - id: getRatesForCurrency
    intent: Get exchange rates for one cryptocurrency
    question: What is the current rate of Bitcoin against all supported fiat currencies?
  - id: getRate
    intent: Get the exchange rate for one crypto/fiat pair
    question: What is the current exchange rate of Bitcoin to US dollars?
  phrasing_ops: 3
  slug: bitpay-rates-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  description: Process full or partial refunds associated with invoices.
  name: BitPay Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund part or all of an invoice
    question: How do I refund a customer who paid with cryptocurrency?
  - id: listRefunds
    intent: List refunds on an invoice
    question: Which refunds have been issued against a paid invoice?
  - id: getRefund
    intent: Get a refund on an invoice
    question: What is the status of a refund I requested?
  - id: cancelRefund
    intent: Cancel an unprocessed refund
    question: Can I cancel a refund request before it is processed?
  phrasing_ops: 4
  slug: bitpay-refunds-api
- baseURL: https://test.bitpay.com
  baseurl_source: declared
  description: Access transfer reports documenting payment profits settled from BitPay.
  name: BitPay Settlements API
  phrasing_intents:
  - id: listSettlements
    intent: List bank and wallet settlements
    question: How much has BitPay settled into my bank account this month?
  - id: getSettlement
    intent: Get a settlement report
    question: What are the details of one settlement?
  - id: getSettlementReconciliationReport
    intent: Get a settlement's reconciliation report
    question: Can I reconcile a settlement against my books with a detailed report?
  phrasing_ops: 3
  slug: bitpay-settlements-api
artifact_total: 31
collections:
- collection_type: open
  name: BitPay Bills API
  slug: open-bitpay-bills-api
- collection_type: open
  name: BitPay Bills Invoices API
  slug: open-bitpay-invoices-api
- collection_type: open
  name: BitPay Bills Ledgers API
  slug: open-bitpay-ledgers-api
- collection_type: open
  name: BitPay Bills Payouts API
  slug: open-bitpay-payouts-api
- collection_type: open
  name: BitPay Bills Rates API
  slug: open-bitpay-rates-api
- collection_type: open
  name: BitPay Bills Refunds API
  slug: open-bitpay-refunds-api
- collection_type: open
  name: BitPay Bills Settlements API
  slug: open-bitpay-settlements-api
common:
- group: other
  href: https://artifacts.apis.io/bitpay/capabilities/bitpay-capability-edges.yml
  title: BitPay Business Capability Map
  type: CapabilityMap
  url: capabilities/bitpay-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.bitpay.com/
- group: agent
  href: https://artifacts.apis.io/bitpay/agentic-access/bitpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bitpay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bitpay/security/bitpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bitpay-domain-security.yml
- group: auth
  title: ''
  type: Authentication
  url: https://developer.bitpay.com/docs/api-integrations-additional-information
- group: build
  title: ''
  type: SDKs
  url: https://developer.bitpay.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://developer.bitpay.com/docs
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/bitpay/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/bitpay/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/bitpay/refs/heads/main/finops/finops.yml
- group: operate
  title: ''
  type: Status
  url: https://status.bitpay.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bitpay.com/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.bitpay.com/hc/en-us
- group: design
  title: ''
  type: Webhooks
  url: https://developer.bitpay.com/docs/api-integrations-additional-information
- group: build
  title: ''
  type: GitHub
  url: https://github.com/bitpay
- group: start
  title: ''
  type: Signup
  url: https://bitpay.com/dashboard/signup
- group: company
  title: ''
  type: Blog
  url: https://bitpay.com/blog
- group: commercial
  href: https://artifacts.apis.io/bitpay/terms/bitpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bitpay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bitpay/eligibility/bitpay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bitpay-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bitpay/ai-preferences/bitpay-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bitpay-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bitpay/data-license/bitpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bitpay-data-license.yml
description: BitPay is a cryptocurrency payment processing platform offering REST APIs for accepting Bitcoin and altcoin payments, creating invoices, managing refunds, processing payouts, and accessing settlement and ledger data. BitPay handles cryptocurrency conversion and fiat settlement to bank accounts and crypto wallets.
examples:
- key_count: 4
  name: Create Invoice
  slug: create-invoice
- key_count: 4
  name: Create Payout
  slug: create-payout
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bitpay.png
json_schemas:
- name: BitPay Invoice
  property_count: 20
  slug: invoice
- name: BitPay Payout
  property_count: 15
  slug: payout
jsonld:
- class_count: 24
  name: Bitpay Context
  property_count: 0
  slug: bitpay
layout: provider
modified: '2026-06-13'
name: BitPay
nav: Providers
network: true
overview: 'BitPay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Bills API, Payouts API, Refunds API, and 10 more. Tagged areas include Cryptocurrency, Payments, Bitcoin, Blockchain, and Invoices.


  The BitPay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BitPay''s developer surface includes authentication, documentation, status page, support, GitHub presence, signup flow, engineering blog, and 14 more developer resources.'
plans:
- name: Plans
  plan_count: 3
  slug: plans
random_paper: 9
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BitPay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bitpay-jsonschema-spectral-rules
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 19.5
      score: 16.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.87
  coverage:
    artifact_dirs: 23
    catalog_earned: 46.3
    catalog_earned_first_party: 0.0
    catalog_gap: 68.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 9.8
    contract_quality: 53.3
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 11.9
  previous_composite: 34.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bitpay/bitpay-2026-06-20T173317.png
security:
- kind: domain-security
  name: BitPay Domain Security
  slug: bitpay-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bitpay
tags:
- Cryptocurrency
- Payments
- Bitcoin
- Blockchain
- Invoices
- Payouts
- Settlement
website: https://www.bitpay.com/
---
