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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 0
  name: CoinGate Agentic Access
  operation_count: 70
  slug: coingate-agentic-access
  summary_line: 70 operations · 27 acting
api_count: 1
apis:
- baseURL: https://api.coingate.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve supported currencies and platforms
  name: CoinGate Currencies API
  phrasing_intents:
  - id: currencies
    intent: List currencies
    question: Which currencies does CoinGate support?
  phrasing_ops: 1
  slug: coingate-currencies-api
- baseURL: https://api.coingate.com/v2
  baseurl_source: declared
  description: Create and manage payment orders
  name: CoinGate Orders API
  phrasing_intents:
  - id: create-order
    intent: Create a crypto payment order
    question: How do I create a crypto order and send the shopper to the payment page?
  - id: list-orders
    intent: List my crypto payment orders
    question: Which of my crypto orders have been paid?
  - id: checkout
    intent: Pay an existing crypto order
    question: Can I still pay an order by sending the shopper to a checkout URL?
  - id: get-order
    intent: Get a crypto order
    question: What is the status of a specific crypto order?
  - id: get-order-transactions
    intent: List a crypto order's blockchain transactions
    question: Which blockchain transactions have been recorded for an order?
  - id: get-order-transaction
    intent: Get one order's blockchain transaction
    question: How do I see a specific blockchain transaction for an order?
  - id: binance-checkout
    intent: Pay an order with Binance Pay
    question: Can I send a Binance Pay checkout link for an order?
  - id: binance-cancel
    intent: Cancel a Binance Pay order
    question: Can I cancel a Binance Pay order from my side?
  phrasing_ops: 14
  slug: coingate-orders-api
- baseURL: https://api.coingate.com/v2
  baseurl_source: declared
  description: Process order refunds
  name: CoinGate Refunds API
  phrasing_intents:
  - id: get-refunds
    intent: List charge refunds
    question: Which cryptocurrency payments have been refunded?
  - id: refund-supported-currencies
    intent: List currencies refunds can be issued in
    question: Which currencies can I refund to?
  phrasing_ops: 2
  slug: coingate-refunds-api
- baseURL: https://api.coingate.com/v2
  baseurl_source: declared
  description: Send cryptocurrency payouts to beneficiaries
  name: CoinGate Send Requests API
  phrasing_intents:
  - id: create-send
    intent: Send funds to a beneficiary
    question: How do I pay out funds to a beneficiary?
  - id: list-send
    intent: List payout send requests
    question: Which payout send requests have I created?
  - id: get-send
    intent: Retrieve a single send request
    question: Can I look up the details of one specific send request?
  - id: send-request-exchange-confirm
    intent: Confirm a pending send request
    question: How do I confirm a send request that involves an exchange?
  - id: send-request-exchange-cancel
    intent: Cancel a pending send request
    question: Can I cancel a send request before it is confirmed?
  - id: supported-payout-currencies-and-crypto-platforms
    intent: List payout currencies and platforms
    question: Which currencies and crypto platforms can I payout to?
  phrasing_ops: 6
  slug: coingate-send-requests-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Beneficiaries API from CoinGate — 2 operation(s) for beneficiaries.
  name: CoinGate Beneficiaries API
  phrasing_intents:
  - id: create-beneficiary
    intent: Add a payout beneficiary
    question: How do I add a person or business as a payout beneficiary?
  - id: list-beneficiaries
    intent: List payout beneficiaries
    question: Which payout beneficiaries have I set up?
  - id: get-beneficiary
    intent: Get a payout beneficiary
    question: What details are stored for one payout beneficiary?
  phrasing_ops: 3
  slug: coingate-beneficiaries-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Beneficiary Payout Settings API from CoinGate — 1 operation(s) for beneficiary payout settings.
  name: CoinGate Beneficiary Payout Settings API
  phrasing_intents:
  - id: create-beneficiary-payout-setting
    intent: Add a payout setting for a beneficiary
    question: How do I set up a payout address for a beneficiary?
  phrasing_ops: 1
  slug: coingate-beneficiary-payout-settings-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Billing API from CoinGate — 9 operation(s) for billing.
  name: CoinGate Billing API
  phrasing_intents:
  - id: create-billing-contact
    intent: Add a billing contact
    question: How do I add a customer's email as a billing contact?
  - id: list-billing-contacts
    intent: List billing contacts
    question: Who are the billing contacts on my account?
  - id: get-billing-contact
    intent: Get a billing contact
    question: What details are stored for one billing contact?
  - id: delete-billing-contact
    intent: Delete a billing contact
    question: How do I remove a billing contact?
  - id: create-billing-product
    intent: Create a billing product
    question: How do I create a product for billing requests?
  - id: list-billing-products
    intent: List billing products
    question: Can I list the recurring billing products I offer?
  - id: get-billing-product
    intent: Get a billing product
    question: What price and details does one billing product have?
  - id: delete-billing-product
    intent: Delete a billing product
    question: How do I remove a billing product?
  phrasing_ops: 15
  slug: coingate-billing-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Contacts API from CoinGate — 3 operation(s) for contacts.
  name: CoinGate Contacts API
  phrasing_intents:
  - id: post_contacts
    intent: Create a contact
    question: How do I add a customer to my contacts?
  - id: get_contacts
    intent: List contacts
    question: Who are my contacts?
  - id: get_contacts-id
    intent: Get a contact
    question: What details are stored for one contact?
  - id: post_contacts-id-upload-documents
    intent: Upload documents for a contact
    question: How do I upload proof of identity for a contact?
  phrasing_ops: 4
  slug: coingate-contacts-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Countries API from CoinGate — 2 operation(s) for countries.
  name: CoinGate Countries API
  phrasing_intents:
  - id: get_countries-merchants
    intent: List countries merchants can operate in
    question: Which countries can I accept payments in as a merchant?
  - id: get_countries-shoppers
    intent: List countries shoppers can pay from
    question: In which countries can shoppers pay for orders?
  phrasing_ops: 2
  slug: coingate-countries-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Deposits API from CoinGate — 1 operation(s) for deposits.
  name: CoinGate Deposits API
  phrasing_intents:
  - id: deposit-supported-currencies
    intent: List currencies and platforms for deposits
    question: Which cryptocurrencies and fiat currencies can I accept deposits in?
  phrasing_ops: 1
  slug: coingate-deposits-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  conformant_ops: 0
  description: The Industries API from CoinGate — 1 operation(s) for industries.
  name: CoinGate Industries API
  phrasing_intents:
  - id: list-industries
    intent: List industries for business verification
    question: Which industries can I choose from when verifying a business?
  phrasing_ops: 1
  slug: coingate-industries-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Invoice API from CoinGate — 2 operation(s) for invoice.
  name: CoinGate Invoice API
  phrasing_intents:
  - id: void-request
    intent: Request a void of an invoice
    question: How do I void an order the customer paid for?
  - id: get-void-request
    intent: Check a void request for an invoice
    question: Has the customer asked to void their order yet?
  - id: invoice
    intent: Get an invoice
    question: What is the status of an order?
  phrasing_ops: 3
  slug: coingate-invoice-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: The Ledger API from CoinGate — 7 operation(s) for ledger.
  name: CoinGate Ledger API
  phrasing_intents:
  - id: ledger-accounts
    intent: List my ledger accounts
    question: Which ledger accounts hold my funds, and what are their balances?
  - id: list-transactions
    intent: List ledger transactions
    question: How do I reconcile my CoinGate account by listing all ledger transactions?
  - id: create-conversion
    intent: Convert funds between ledger accounts
    question: How do I convert my balance from one currency to another?
  - id: list-conversions
    intent: List pending conversions
    question: What currency conversions are pending on my account?
  - id: confirm-conversion
    intent: Confirm a pending conversion
    question: How do I confirm a currency conversion I created?
  - id: cancel-conversion
    intent: Cancel a pending conversion
    question: How do I cancel a currency conversion I no longer want?
  - id: get-conversion
    intent: Get a conversion
    question: What is the status of a specific currency conversion?
  - id: conversion-rates
    intent: List supported conversion rates
    question: Which currencies can I convert between, and at what rates?
  phrasing_ops: 8
  slug: coingate-ledger-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Mass Payouts API from CoinGate — 6 operation(s) for mass payouts.
  name: CoinGate Mass Payouts API
  phrasing_intents:
  - id: create-mass-payout
    intent: Create a mass payout
    question: How do I pay out a batch of recipients in one mass payout?
  - id: list-mass-payouts
    intent: List mass payouts
    question: Which mass payouts have I sent out?
  - id: create-mass-payout-exchange
    intent: Create a mass payout in a quote currency
    question: Can I create a mass payout in a currency different from my ledger?
  - id: get-mass-payout
    intent: Get a mass payout
    question: What is the status of one mass payout?
  - id: confirm-mass-payout
    intent: Confirm a mass payout
    question: How do I confirm a mass payout so it goes out?
  - id: get-mass-payout-entries
    intent: List entries of a mass payout
    question: Which recipients were included in a given mass payout?
  - id: show-entry-of-mass-payout
    intent: Get one entry of a mass payout
    question: What are the details of a single recipient in a mass payout?
  phrasing_ops: 7
  slug: coingate-mass-payouts-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The New Endpoint API from CoinGate — 1 operation(s) for new endpoint.
  name: CoinGate New Endpoint API
  phrasing_intents:
  - id: post_new-endpoint
    intent: Create a new endpoint
    question: How do I register a new endpoint for my webhook?
  phrasing_ops: 1
  slug: coingate-new-endpoint-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Payment Channels API from CoinGate — 4 operation(s) for payment channels.
  name: CoinGate Payment Channels API
  phrasing_intents:
  - id: post_payment-channels
    intent: Create a payment channel
    question: How do I create a payment channel for a contact to pay me?
  - id: get_payment-channels
    intent: List payment channels
    question: Which payment channels have I set up for receiving crypto?
  - id: get_payment-channels-supported-currencies
    intent: List currencies supported for payment channels
    question: Which currencies can I use for a payment channel?
  - id: post_payment-channels-id-addresses
    intent: Generate addresses on a payment channel
    question: How do I generate new addresses on an existing payment channel?
  - id: get_payment-channels-id
    intent: Get a payment channel
    question: What are the details of one payment channel?
  phrasing_ops: 5
  slug: coingate-payment-channels-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Payout Links API from CoinGate — 3 operation(s) for payout links.
  name: CoinGate Payout Links API
  phrasing_intents:
  - id: create-payout-link
    intent: Create a payout link
    question: How do I send a payout to someone's email and have them choose the currency and method?
  - id: list-payout-links
    intent: List payout links
    question: Which payout links have I created and which are still waiting to be collected?
  - id: get-payout-link
    intent: Get a payout link
    question: What is the current status of a payout link I sent?
  - id: cancel-payout-link
    intent: Cancel an uncashed payout link
    question: Can I get my reserved funds back by canceling a payout link nobody collected?
  phrasing_ops: 4
  slug: coingate-payout-links-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Ping API from CoinGate — 1 operation(s) for ping.
  name: CoinGate Ping API
  phrasing_intents:
  - id: ping
    intent: Check the CoinGate API health
    question: Is the CoinGate API up and responding?
  phrasing_ops: 1
  slug: coingate-ping-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Platforms API from CoinGate — 2 operation(s) for platforms.
  name: CoinGate Platforms API
  phrasing_intents:
  - id: platforms
    intent: List supported crypto platforms
    question: Which crypto platforms does CoinGate support?
  - id: platform-available
    intent: Check if a crypto platform is up
    question: Is the Bitcoin network currently operational?
  phrasing_ops: 2
  slug: coingate-platforms-api
- baseURL: https://api.coingate.com/api/v2
  baseurl_source: declared
  description: The Rates API from CoinGate — 2 operation(s) for rates.
  name: CoinGate Rates API
  phrasing_intents:
  - id: get-rate
    intent: Get the exchange rate between two currencies
    question: What is the current exchange rate from USD to EUR?
  - id: list-rates
    intent: List current exchange rates
    question: What are the current exchange rates for all supported currencies?
  phrasing_ops: 2
  slug: coingate-rates-api
artifact_total: 34
collections:
- collection_type: open
  name: CoinGate Payment Gateway Conversions API
  slug: open-coingate-conversions-api
- collection_type: open
  name: CoinGate Payment Gateway Conversions Currencies API
  slug: open-coingate-currencies-api
- collection_type: open
  name: CoinGate Payment Gateway Conversions Orders API
  slug: open-coingate-orders-api
- collection_type: open
  name: CoinGate Payment Gateway Conversions Refunds API
  slug: open-coingate-refunds-api
- collection_type: open
  name: CoinGate Payment Gateway Conversions Send Requests API
  slug: open-coingate-send-requests-api
common:
- group: other
  href: https://artifacts.apis.io/coingate/capabilities/coingate-capability-edges.yml
  title: CoinGate Business Capability Map
  type: CapabilityMap
  url: capabilities/coingate-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/coingate/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/coingate/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coingate/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: agent
  href: https://artifacts.apis.io/coingate/agentic-access/coingate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/coingate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/coingate/security/coingate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/coingate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/coingate/security/coingate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coingate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/coingate/authentication/coingate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coingate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://coingate.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.coingate.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.coingate.com/reference/cryptocurrency-payment-api
- group: docs
  title: ''
  type: Documentation
  url: https://developer.coingate.com/docs/api-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://coingate.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://coingate.com/blog
- group: build
  title: ''
  type: GitHub
  url: https://github.com/coingate
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/coingate/coingate-python
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/coingate/coingate-php
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/coingate/coingate-node
- group: build
  title: Ruby SDK
  type: SDKs
  url: https://github.com/coingate/coingate-ruby
- group: start
  title: ''
  type: Signup
  url: https://coingate.com/register
- group: start
  title: ''
  type: Login
  url: https://coingate.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coingate.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coingate.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.coingate.com
- group: operate
  title: ''
  type: Support
  url: https://coingate.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.coingate.com
created: '2026-06-13'
description: CoinGate is a cryptocurrency payment gateway providing REST APIs for creating and managing payment orders, processing crypto-to-fiat conversions, automating payouts, managing merchant ledger accounts, and accessing billing and reporting data. Merchants can accept 70+ cryptocurrencies and settle in fiat or crypto, with integrations available via hosted checkout, plugins, and direct API.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: transaction
  service_category: ''
  slug: finops
  template: false
image: https://coingate.com/images/coingate-logo.png
layout: provider
modified: '2026-06-13'
name: CoinGate
nav: Providers
network: true
overview: 'CoinGate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Currencies API, Orders API, Refunds API, and 17 more. Tagged areas include Cryptocurrency, Payments, Payment Gateway, Fintech, and Bitcoin.


  The CoinGate catalog on APIs.io includes 1 Spectral governance ruleset.


  CoinGate''s developer surface includes authentication, API reference, documentation, pricing, engineering blog, GitHub presence, signup flow, and 19 more developer resources.'
plans:
- name: CoinGate Price Estimates
  plan_count: 0
  slug: coingate-price-estimates
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 2
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: CoinGate API Rules
  rule_count: 55
  severity_counts:
    error: 41
    hint: 0
    info: 4
    warn: 10
  slug: coingate-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 19.5
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 51.7
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 49.4
    contract_governance: 13.6
    contract_quality: 57.4
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coingate/coingate-2026-06-20T174732.png
security:
- kind: authentication
  name: CoinGate Authentication
  slug: coingate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CoinGate Domain Security
  slug: coingate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CoinGate Vulnerability Disclosure
  slug: coingate-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: coingate
tags:
- Cryptocurrency
- Payments
- Payment Gateway
- Fintech
- Bitcoin
- Ethereum
- Merchant Services
website: https://coingate.com
---
