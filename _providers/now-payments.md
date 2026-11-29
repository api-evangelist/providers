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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: NOWPayments Agentic Access
  operation_count: 12
  slug: now-payments-agentic-access
  summary_line: 12 operations · 4 acting
api_count: 1
apis:
- description: 'Bulk cryptocurrency payout API enabling merchants to initiate thousands of transactions to different addresses in a single API call. Designed for payroll, affiliate rewards, and mass distribution. No '
  name: NOWPayments Mass Payouts API
  slug: nowpayments-mass-payouts-api
- description: Subscription-based recurring crypto billing API that automates payment flows for SaaS and membership platforms, allowing merchants to charge customers on scheduled intervals in cryptocurrency.
  name: NOWPayments Recurring Payments API
  slug: nowpayments-recurring-payments-api
- description: Fund custody management API enabling limitless off-chain operations, sub-account creation, and controlled fund management for B2B flows and platform operators managing multiple merchant wallets.
  name: NOWPayments Custody API
  slug: nowpayments-custody-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: JWT authentication for mass payouts
  name: NOWPayments Authentication API
  slug: now-payments-authentication-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Supported cryptocurrency listings
  name: NOWPayments Currencies API
  slug: now-payments-currencies-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Price estimation and minimum amounts
  name: NOWPayments Estimates API
  slug: now-payments-estimates-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Invoice creation for crypto payments
  name: NOWPayments Invoices API
  slug: now-payments-invoices-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Payment creation and management
  name: NOWPayments Payments API
  slug: now-payments-payments-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  description: Mass payouts and balance management
  name: NOWPayments Payouts API
  slug: now-payments-payouts-api
- baseURL: https://api.nowpayments.io/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API health and availability
  name: NOWPayments Status API
  slug: now-payments-status-api
artifact_total: 30
collections:
- collection_type: open
  name: NOWPayments Authentication API
  slug: open-now-payments-authentication-api
- collection_type: open
  name: NOWPayments Authentication Currencies API
  slug: open-now-payments-currencies-api
- collection_type: open
  name: NOWPayments Authentication Estimates API
  slug: open-now-payments-estimates-api
- collection_type: open
  name: NOWPayments Authentication Invoices API
  slug: open-now-payments-invoices-api
- collection_type: open
  name: NOWPayments Authentication Payments API
  slug: open-now-payments-payments-api
- collection_type: open
  name: NOWPayments Authentication Payouts API
  slug: open-now-payments-payouts-api
- collection_type: open
  name: NOWPayments Authentication Status API
  slug: open-now-payments-status-api
common:
- group: other
  href: https://artifacts.apis.io/now-payments/capabilities/now-payments-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/now-payments-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/now-payments/agentic-access/now-payments-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/now-payments-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/now-payments/security/now-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/now-payments-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/now-payments/authentication/now-payments-authentication.yml
  title: ''
  type: Authentication
  url: authentication/now-payments-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://nowpayments.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://nowpayments.io/help/api
- group: company
  title: ''
  type: Blog
  url: https://nowpayments.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://nowpayments.io/pricing
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox.nowpayments.io
- group: build
  title: ''
  type: PostmanCollection
  url: https://documenter.getpostman.com/view/7907941/S1a32n38
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/now-payments/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/now-payments/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/now-payments/refs/heads/main/finops/finops.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nowpayments.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowpayments.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://nowpayments.io/contacts
- group: other
  title: ''
  type: Email
  url: mailto:support@nowpayments.io
created: '2026-06-13'
description: NOWPayments is a crypto payment gateway that enables businesses to accept 300+ cryptocurrencies, create payment invoices, process recurring subscriptions, and manage merchant mass payouts. Founded in 2019, the platform processes over 30 million transactions monthly with 99.99% uptime and supports automatic coin conversion and fiat settlements.
examples:
- key_count: 4
  name: Create Invoice
  slug: create-invoice
- key_count: 4
  name: Create Payment
  slug: create-payment
- key_count: 4
  name: Mass Payout
  slug: mass-payout
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/now-payments.png
json_schemas:
- name: Invoice
  property_count: 12
  slug: invoice
- name: Payment
  property_count: 16
  slug: payment
- name: Payout
  property_count: 4
  slug: payout
layout: provider
modified: '2026-06-13'
name: NOWPayments
nav: Providers
network: true
overview: 'NOWPayments publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Mass Payouts API, Authentication API, Currencies API, and 7 more. Tagged areas include Crypto Payments, Cryptocurrency, Payment Gateway, Invoicing, and Subscription.


  The NOWPayments catalog on APIs.io includes 1 Spectral governance ruleset.


  NOWPayments'' developer surface includes authentication, engineering blog, pricing, sandbox, and 13 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 18
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NOWPayments — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: now-payments-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 19.5
      score: 5.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.9
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.3
    catalog_earned_first_party: 0.0
    catalog_gap: 72.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 9.8
    contract_quality: 57.3
    developer_ergonomics: 41.7
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 30.9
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
    score: 5.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/now-payments/now-payments-2026-06-20T190442.png
security:
- kind: authentication
  name: NOWPayments Authentication
  slug: now-payments-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: NOWPayments Domain Security
  slug: now-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: now-payments
tags:
- Crypto Payments
- Cryptocurrency
- Payment Gateway
- Invoicing
- Subscription
- Mass Payouts
- Bitcoin
- Ethereum
website: https://nowpayments.io
---
