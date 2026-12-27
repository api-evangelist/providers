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
    pagination_ratio: paginated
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
  score: 34.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Toss Payments Agentic Access
  operation_count: 17
  slug: toss-payments-agentic-access
  summary_line: 17 operations · 11 acting
api_count: 1
apis:
- description: 'Brandpay is Toss Payments'' embeddable in-merchant easy-pay wallet, letting customers register payment methods once and reuse them. Method and customer status changes are pushed via the METHOD_UPDATED '
  name: Toss Payments Brandpay API
  slug: toss-payments-brandpay-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Recurring (automatic) payments via billing keys.
  name: Toss Payments Billing API
  phrasing_intents:
  - id: issueBillingKey
    intent: Issue a billing key from an authKey
    question: How do I get a billing key for a customer after they authorize recurring payments?
  - id: issueBillingKeyFromCard
    intent: Issue a billing key from card credentials
    question: Can I issue a billing key directly from a card number without an authorization window?
  - id: payWithBillingKey
    intent: Charge a billing key
    question: How do I charge a customer's billing key for a recurring payment?
  phrasing_ops: 3
  slug: toss-payments-billing-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Korean cash receipt (현금영수증) issuance and cancellation.
  name: Toss Payments Cash Receipts API
  phrasing_intents:
  - id: issueCashReceipt
    intent: Issue a Korean cash receipt
    question: How do I issue a cash receipt for a customer's order?
  - id: listCashReceipts
    intent: List issued cash receipts
    question: Which cash receipts were issued on a given date?
  - id: cancelCashReceipt
    intent: Cancel a cash receipt
    question: How do I cancel a cash receipt I issued?
  phrasing_ops: 3
  slug: toss-payments-cash-receipts-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Confirm, retrieve, and cancel payments.
  name: Toss Payments API
  phrasing_intents:
  - id: confirmPayment
    intent: Confirm a payment from the checkout window
    question: How do I finalize a payment the customer completed in the Toss Payments checkout?
  - id: keyInPayment
    intent: Charge a card manually without the checkout
    question: Can I take a card payment directly from the card number instead of the checkout window?
  - id: getPayment
    intent: Get a payment by its paymentKey
    question: How do I look up a payment when I only have its paymentKey?
  - id: getPaymentByOrderId
    intent: Get a payment by merchant order ID
    question: Can I find a payment using the order ID I assigned?
  - id: cancelPayment
    intent: Cancel a payment
    question: How do I cancel a payment that hasn't been captured yet?
  phrasing_ops: 5
  slug: toss-payments-payments-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Marketplace balance and seller payouts (v2).
  name: Toss Payments Payouts API
  phrasing_intents:
  - id: getPayoutBalance
    intent: Check funds available for payouts
    question: How much money is available to pay out to sellers?
  - id: requestPayouts
    intent: Pay out funds to sellers
    question: How do I pay out money to my sellers in a batch?
  phrasing_ops: 2
  slug: toss-payments-payouts-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Settlement queries and manual settlement requests.
  name: Toss Payments Settlements API
  phrasing_intents:
  - id: listSettlements
    intent: Query settlement records
    question: Which payments were settled between two dates?
  - id: requestSettlement
    intent: Request a manual settlement
    question: How do I force settle a payment early?
  phrasing_ops: 2
  slug: toss-payments-settlements-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Transaction ledger queries.
  name: Toss Payments Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: Query transaction history over a date range
    question: How do I pull all transactions from my store between two dates?
  phrasing_ops: 1
  slug: toss-payments-transactions-api
- baseURL: https://api.tosspayments.com
  baseurl_source: declared
  description: Per-order virtual bank account issuance.
  name: Toss Payments Virtual Accounts API
  phrasing_intents:
  - id: createVirtualAccount
    intent: Issue a per-order virtual bank account
    question: How do I issue a virtual bank account for a customer's order?
  phrasing_ops: 1
  slug: toss-payments-virtual-accounts-api
artifact_total: 23
collections:
- collection_type: open
  name: Toss Payments Core Billing API
  slug: open-toss-payments-billing-api
- collection_type: open
  name: Toss Payments Core Billing Cash Receipts API
  slug: open-toss-payments-cash-receipts-api
- collection_type: open
  name: Toss Core Billing Payments API
  slug: open-toss-payments-payments-api
- collection_type: open
  name: Toss Payments Core Billing Payouts API
  slug: open-toss-payments-payouts-api
- collection_type: open
  name: Toss Payments Core Billing Settlements API
  slug: open-toss-payments-settlements-api
- collection_type: open
  name: Toss Payments Core Billing Transactions API
  slug: open-toss-payments-transactions-api
- collection_type: open
  name: Toss Payments Core Billing Virtual Accounts API
  slug: open-toss-payments-virtual-accounts-api
- collection_type: open
  name: Toss Payments Core API
  slug: open-toss-payments
common:
- group: other
  href: https://artifacts.apis.io/toss-payments/capabilities/toss-payments-capability-edges.yml
  title: Toss Payments Business Capability Map
  type: CapabilityMap
  url: capabilities/toss-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toss-payments/agentic-access/toss-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toss-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/toss-payments/security/toss-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toss-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toss-payments/authentication/toss-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toss-payments-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tosspayments
- group: company
  title: ''
  type: Website
  url: https://www.tosspayments.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tosspayments.com/en
- group: commercial
  href: https://artifacts.apis.io/toss-payments/plans/toss-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toss-payments-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/toss-payments/rate-limits/toss-payments-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/toss-payments-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/toss-payments/finops/toss-payments-finops.yml
  title: ''
  type: FinOps
  url: finops/toss-payments-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.tosspayments.com/blog
created: '2026-07-12'
description: Toss Payments is a South Korean payment gateway (PG) operated by Viva Republica, the company behind the Toss super-app. Its REST API lets merchants accept and manage online payments across cards, Korean easy-pay wallets (Toss Pay, KakaoPay, Naver Pay), virtual accounts, bank transfer, and mobile-phone billing. The Core API (base https://api.tosspayments.com) covers payment confirmation and cancellation, recurring billing keys, virtual account issuance, cash receipts, transaction and settlement queries, and seller payouts, with asynchronous results delivered by webhooks. Authentication is HTTP Basic using a secret API key.
finops:
- has_sources: true
  method: generated
  name: Toss Payments Finops
  primary_unit: ''
  service_category: Payments and Financial Services
  slug: toss-payments-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/toss-payments.png
layout: provider
modified: '2026-09-16'
name: Toss Payments
nav: Providers
network: true
overview: 'Toss Payments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Billing API, Cash Receipts API, and 6 more. Tagged areas include Payments, Payment Gateway, South Korea, Cards, and Easy Pay.


  The Toss Payments catalog on APIs.io includes 1 Spectral governance ruleset.


  Toss Payments'' developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Toss Payments Plans Pricing
  plan_count: 3
  slug: toss-payments-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Toss Payments Rate Limits
  slug: toss-payments-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Toss Payments API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: toss-payments-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 19.5
      score: 6.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.59
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.5
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 28.6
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
    score: 6.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toss-payments/toss-payments-2026-09-02T163941.png
security:
- kind: authentication
  name: Toss Payments Authentication
  slug: toss-payments-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Toss Payments Domain Security
  slug: toss-payments-domain-security
  summary_line: TLSv1.3 · DMARC
slug: toss-payments
tags:
- Payments
- Payment Gateway
- South Korea
- Cards
- Easy Pay
- Virtual Accounts
- Billing
- Checkout
- Fintech
website: https://www.tosspayments.com
---
