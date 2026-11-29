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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-11-28'
api_count: 9
apis:
- description: Server-side API for generating signed payment requests that redirect customers to the LiqPay hosted checkout page. Supports one-time payments, donations, split payments, two-stage holds, and QR-code p
  name: LiqPay Checkout API
  slug: liqpay-checkout-api
- description: Server-to-server API for retrieving the current status and details of a payment by order ID. Returns action, amount, currency, payment status (success, failure, reversed, error), payment method, 3DS f
  name: LiqPay Payment Status API
  slug: liqpay-payment-status-api
- description: API for creating and managing recurring payment subscriptions. Supports daily, weekly, monthly, and yearly billing cycles. Merchants can create subscriptions using a card token, update subscription am
  name: LiqPay Subscriptions API
  slug: liqpay-subscriptions-api
- description: Server-to-server API for initiating full or partial refunds on previously completed payments. Refunds are returned to the original payment method (card or Privat24). Requires the original order ID and
  name: LiqPay Refunds API
  slug: liqpay-refunds-api
- description: API for generating and sending payment invoices to customers by email or phone number. Invoices include itemized goods lists, expiration dates, and selectable payment actions (pay, hold, subscribe, do
  name: LiqPay Invoice API
  slug: liqpay-invoice-api
- description: API for card-to-card (P2P) money transfers between individuals. Supports transfers by card number, card token, Privat24 account, mobile phone number, or recipient email. Settlement is near-instant for
  name: LiqPay P2P Transfers API
  slug: liqpay-p2p-transfers-api
- description: API for merchant-initiated payouts (credit transfers) to customer cards or accounts. Used for marketplace disbursements, cashback, and refund-style credit operations. Supports UAH, USD, and EUR.
  name: LiqPay Payouts API
  slug: liqpay-payouts-api
- description: Server-to-server callback notifications sent by LiqPay to the merchant server_url on payment events including successful payment, failure, chargeback, and reversal. Callback payloads are base64-encode
  name: LiqPay Webhooks (Callbacks)
  slug: liqpay-webhooks-callbacks
- description: Informational API for retrieving a full archive of accepted payments for the merchant account within a specified date range. Used for reconciliation, reporting, and accounting.
  name: LiqPay Payment Archive API
  slug: liqpay-payment-archive-api
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://liqpay.ua
- group: auth
  href: https://artifacts.apis.io/liqpay/security/liqpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liqpay-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://www.liqpay.ua/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.liqpay.ua/documentation/en
- group: start
  title: ''
  type: Sandbox
  url: https://www.liqpay.ua/documentation/en
- group: auth
  title: ''
  type: Authentication
  url: https://www.liqpay.ua/documentation/en
- group: build
  title: ''
  type: SDKs
  url: https://github.com/liqpay
- group: build
  title: ''
  type: SDKs
  url: https://github.com/liqpay/sdk-php
- group: build
  title: ''
  type: SDKs
  url: https://github.com/liqpay/sdk-python
- group: operate
  title: ''
  type: Status
  url: https://www.liqpay.ua/en/support
- group: operate
  title: ''
  type: Support
  url: https://www.liqpay.ua/en/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.liqpay.ua/en/doc/informations
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/liqpay/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/liqpay/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/liqpay/refs/heads/main/finops/finops.yml
created: '2026-06-13'
description: LiqPay is a Ukrainian payment platform operated by PrivatBank that provides REST APIs for accepting card payments, creating hosted payment pages, processing subscriptions, managing refunds, sending invoices, and conducting card-to-card transfers. It supports Mastercard, Visa, Apple Pay, Google Pay, and Privat24 wallets across 120+ countries, with full fiscalization (RRO) support for Ukrainian merchants.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/liqpay.png
layout: provider
modified: '2026-09-16'
name: LiqPay
nav: Providers
network: true
overview: 'LiqPay is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Fintech, Ukraine, Cards, and Subscription.


  LiqPay''s developer surface includes developer portal, documentation, sandbox, authentication, status page, support, and 9 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 6
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    base: 14.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 35.7
    discoverability: 69.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ukraine
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 5.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/liqpay/liqpay-2026-10-11T191539.png
security:
- kind: domain-security
  name: LiqPay Domain Security
  slug: liqpay-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: liqpay
tags:
- Payments
- Fintech
- Ukraine
- Cards
- Subscription
- Invoicing
- P2P Transfers
- Privat Bank
website: https://liqpay.ua
---
