---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Nuvei Agentic Access
  operation_count: 23
  slug: nuvei-agentic-access
  summary_line: 23 operations · 17 acting · 1 human-in-the-loop
api_count: 3
apis:
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: Server-to-server REST API for processing card and APM transactions through Nuvei. Includes openOrder for session setup, payment for end-to-end transactions, settleTransaction for capturing pre-authori
  name: Nuvei Payments API
  phrasing_intents:
  - id: createPayment
    intent: Pay with a card or APM
    question: How do I charge a card in a browser with the Web SDK?
  phrasing_ops: 1
  slug: nuvei-payments-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: Pushes funds out to consumers and counterparties via card, bank account, and a wide set of local APMs. The payout endpoint supports referenced (relatedTransactionId) and unreferenced (account number /
  name: Nuvei Payouts API
  phrasing_intents:
  - id: payout
    intent: Payout funds to a card or bank account
    question: How do I send money from my account to a card or bank account?
  - id: accountCapture
    intent: Capture a bank account for a payout
    question: How do I get a cardholder to enter their bank account details for a payout?
  phrasing_ops: 2
  slug: nuvei-payouts-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: Manages stored payment instruments (User Payment Options / UPOs) including card and APM tokenization. Supports addUPOCreditCard, addUPOAPM, editUPOCreditCard, editUPOAPM, deleteUPO, getUserUPOs, and e
  name: Nuvei User Payment Options API
  phrasing_intents:
  - id: addUPOCreditCard
    intent: Add a saved credit card payment option
    question: How do I let a shopper save a credit card for 3D Secure 2 payments?
  - id: addUPOAPM
    intent: Add a saved APM payment option
    question: How do I let a shopper save a digital wallet or bank payment for 3D Secure 2?
  - id: editUPOCreditCard
    intent: Update a saved credit card payment option
    question: How do I change the expiry date on a shopper's saved card?
  - id: editUPOAPM
    intent: Update a saved alternative payment option
    question: How do I edit the billing address on a shopper's saved alternative payment method?
  - id: deleteUPO
    intent: Remove a saved payment option
    question: How do I let a shopper remove a card or bank account they saved?
  - id: getUserUPOs
    intent: List a shopper's saved payment options
    question: Which cards and alternative payment methods does a shopper have saved?
  - id: enableUPO
    intent: Enable a payment option
    question: How do I turn a saved payment option back on?
  - id: disableUPO
    intent: Disable a payment option
    question: How do I prevent a shopper from paying with one saved card?
  phrasing_ops: 8
  slug: nuvei-user-payment-options-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: Dynamic Currency Conversion. getDccDetails computes the converted amount and markup rate for a card BIN and currency pair so merchants can present a localized currency offer at checkout.
  name: Nuvei DCC API
  phrasing_intents:
  - id: getDccDetails
    intent: Get dynamic currency conversion details
    question: Can I show the customer the foreign exchange rate before they pay?
  phrasing_ops: 1
  slug: nuvei-dcc-api
- description: 'Asynchronous webhook notifications sent from Nuvei to a merchant endpoint to communicate the final status of payments, payouts, refunds, voids, settles, and Control Panel events. Payment DMNs include '
  name: Nuvei Direct Merchant Notifications (DMN)
  slug: nuvei-webhooks-dmn
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: Settle, void, and refund operations.
  name: Nuvei Financial Operations API
  phrasing_intents:
  - id: settleTransaction
    intent: Capture an authorized transaction
    question: How do I capture a pre-authorized card payment?
  - id: voidTransaction
    intent: Cancel a transaction before it settles
    question: How do I cancel a sale before it goes to the acquirer?
  - id: refundTransaction
    intent: Refund a settled transaction
    question: How do I refund a settled card payment?
  phrasing_ops: 3
  slug: nuvei-financial-operations-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: The Merchant API from Nuvei — 2 operation(s) for merchant.
  name: Nuvei Merchant API
  phrasing_intents:
  - id: getMerchantCountries
    intent: List countries a merchant can sell in
    question: Which countries does my merchant account support?
  - id: getMerchantPaymentMethods
    intent: List payment methods per country
    question: Which payment methods are enabled for a country?
  phrasing_ops: 2
  slug: nuvei-merchant-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: The Orders API from Nuvei — 2 operation(s) for orders.
  name: Nuvei Orders API
  phrasing_intents:
  - id: openOrder
    intent: Open an order for checkout
    question: How do I open a new order for a customer before they pay?
  - id: updateOrder
    intent: Change an order's amount or items
    question: Can I raise the amount of an order a customer is already checking out?
  phrasing_ops: 2
  slug: nuvei-orders-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: The Sessions API from Nuvei — 1 operation(s) for sessions.
  name: Nuvei Sessions API
  phrasing_intents:
  - id: getSessionToken
    intent: Get a session token for REST and Web SDK calls
    question: How do I get a session token to authenticate other API calls?
  phrasing_ops: 1
  slug: nuvei-sessions-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: Read-only transaction state.
  name: Nuvei Status API
  phrasing_intents:
  - id: getPaymentStatus
    intent: Get the final status of a payment
    question: Has the customer's payment been authorized yet?
  phrasing_ops: 1
  slug: nuvei-status-api
- baseURL: https://secure.safecharge.com/ppp/api/v1/
  baseurl_source: declared
  description: The 3 DS API from Nuvei — 2 operation(s) for 3 ds.
  name: Nuvei 3 DS API
  phrasing_intents:
  - id: getCard3DDetails
    intent: Get 3D Secure details for a card
    question: What 3D Secure details does a card have, and which flow should I use?
  - id: authenticate3d
    intent: Authenticate a 3D Secure transaction
    question: How do I authenticate a 3D Secure transaction without authorizing it?
  phrasing_ops: 2
  slug: nuvei-3-ds-api
artifact_total: 41
asyncapis:
- description: Asynchronous webhook notifications delivered from Nuvei to a merchant-configured notificationUrl when payments, payouts, refunds, voids, settles, or Control Panel events reach their final state. Payme
  name: Nuvei Direct Merchant Notifications (DMN)
  slug: nuvei-dmn-asyncapi
collections:
- collection_type: open
  name: Nuvei 3DS API
  slug: open-nuvei-3ds-api
- collection_type: open
  name: Nuvei 3DS DCC API
  slug: open-nuvei-dcc-api
- collection_type: open
  name: Nuvei 3DS Financial Operations API
  slug: open-nuvei-financial-operations-api
- collection_type: open
  name: Nuvei 3DS Merchant API
  slug: open-nuvei-merchant-api
- collection_type: open
  name: Nuvei Merchant Configuration API
  slug: open-nuvei-merchant-config-api
- collection_type: open
  name: Nuvei Order API
  slug: open-nuvei-order-api
- collection_type: open
  name: Nuvei 3DS Orders API
  slug: open-nuvei-orders-api
- collection_type: open
  name: Nuvei 3DS Payments API
  slug: open-nuvei-payments-api
- collection_type: open
  name: Nuvei 3DS Payouts API
  slug: open-nuvei-payouts-api
- collection_type: open
  name: Nuvei Session API
  slug: open-nuvei-session-api
- collection_type: open
  name: Nuvei 3DS Sessions API
  slug: open-nuvei-sessions-api
- collection_type: open
  name: Nuvei 3DS Status API
  slug: open-nuvei-status-api
- collection_type: open
  name: Nuvei 3DS User Payment Options API
  slug: open-nuvei-user-payment-options-api
common:
- group: other
  href: https://artifacts.apis.io/nuvei/capabilities/nuvei-capability-edges.yml
  title: Nuvei Business Capability Map
  type: CapabilityMap
  url: capabilities/nuvei-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/nuvei/plans/nuvei-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nuvei-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nuvei/rate-limits/nuvei-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nuvei-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nuvei/finops/nuvei-finops.yml
  title: ''
  type: FinOps
  url: finops/nuvei-finops.yml
- group: company
  title: ''
  type: Website
  url: https://nuvei.com
- group: agent
  href: https://artifacts.apis.io/nuvei/agentic-access/nuvei-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nuvei-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nuvei/security/nuvei-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nuvei-domain-security.yml
- group: build
  title: Nuvei PHP Server SDK
  type: SDKs
  url: https://github.com/Nuvei/nuvei-server-php
- group: build
  title: Nuvei Java Server SDK
  type: SDKs
  url: https://github.com/Nuvei/nuvei-server-java
- group: build
  title: Nuvei Java Server SDK 2.0
  type: SDKs
  url: https://github.com/Nuvei/nuvei-server-java-2.0
- group: build
  title: Nuvei Node.js Server SDK
  type: SDKs
  url: https://github.com/Nuvei/nuvei-server-nodejs
- group: build
  title: Nuvei Android Mobile SDK
  type: SDKs
  url: https://github.com/Nuvei/nuvei-mobile-sdk-android
- group: build
  title: Nuvei iOS Mobile SDK
  type: SDKs
  url: https://github.com/Nuvei/nuvei-mobile-sdk-ios
- group: build
  title: Nuvei React Native Mobile SDK
  type: SDKs
  url: https://github.com/Nuvei/nuvei-react-native-mobile-sdk
- group: build
  title: Nuvei Android Cashier Helper
  type: SDKs
  url: https://github.com/Nuvei/nuvei-mobile-cashier-helper-android
- group: build
  title: Nuvei iOS Cashier Helper
  type: SDKs
  url: https://github.com/Nuvei/nuvei-mobile-cashier-helper-ios
- group: build
  title: Nuvei Cashier Helper React Wrapper for Android
  type: SDKs
  url: https://github.com/Nuvei/nuvei-cashier-helper-react-for-android
- group: build
  title: Nuvei iOS CocoaPods Distribution
  type: SDKs
  url: https://github.com/Nuvei/nuvei-mobile-pods
- group: build
  title: Nuvei Android Maven Distribution
  type: SDKs
  url: https://github.com/Nuvei/nuvei-maven-android
- group: build
  title: Nuvei Magento 2 Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-magento-2
- group: build
  title: Nuvei WooCommerce Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-woocommerce
- group: build
  title: Nuvei PrestaShop Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-prestashop
- group: build
  title: Nuvei OpenCart 3 Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-opencart-3
- group: build
  title: Nuvei OpenCart 4 Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-opencart-4
- group: build
  title: Nuvei Shopware 5 Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-shopware-5
- group: build
  title: Nuvei Shopware 6 Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-shopware-6
- group: build
  title: Nuvei Salesforce Commerce Cloud Cartridge
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-salesforce-commerce-cloud
- group: build
  title: Nuvei SAP Commerce Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-sap-commerce
- group: build
  title: Nuvei commercetools Backend Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-commerce-tools-backend
- group: build
  title: Nuvei commercetools Frontend Plugin
  type: Plugin
  url: https://github.com/Nuvei/nuvei-plugin-commerce-tools-frontend
created: '2026-05-24'
description: Nuvei is a global payment technology company headquartered in Montreal, Canada, providing a single platform for online card acquiring, alternative payment methods (700+ APMs), payouts, currency management across 150+ currencies, risk and fraud, and payment orchestration. Nuvei serves merchants in 200+ markets with local acquiring in 52 markets across eCommerce, iGaming, sports betting, travel, retail, B2B, and financial services. Originally listed on Nasdaq and TSX as NVEI, Nuvei was taken private by Advent International in 2024.
examples:
- key_count: 2
  name: Nuvei Open Order Example
  slug: nuvei-open-order-example
- key_count: 2
  name: Nuvei Payment Dmn Example
  slug: nuvei-payment-dmn-example
- key_count: 2
  name: Nuvei Payment Example
  slug: nuvei-payment-example
- key_count: 2
  name: Nuvei Refund Example
  slug: nuvei-refund-example
finops:
- has_sources: false
  method: generated
  name: Nuvei Finops
  primary_unit: per_transaction|percent_of_volume|per_month
  service_category: Payments
  slug: nuvei-finops
  template: true
image: https://nuvei.com/wp-content/uploads/2023/01/Nuvei_Logo_2C_RGB.svg
json_schemas:
- name: NuveiPayment
  property_count: 17
  slug: nuvei-payment
- name: NuveiTransaction
  property_count: 19
  slug: nuvei-transaction
json_structures:
- name: Nuvei Payment Structure
  property_count: 9
  slug: nuvei-payment-structure
jsonld:
- class_count: 32
  name: Nuvei Context
  property_count: 2
  slug: nuvei-context
layout: provider
modified: '2026-09-16'
name: Nuvei
nav: Providers
network: true
overview: 'Nuvei publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Payments API, Payouts API, User Payment Options API, and 8 more. Tagged areas include Payments, Payment Processing, Payment Gateway, Acquiring, and Payouts.


  The Nuvei catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.'
plans:
- name: Nuvei Plans Pricing
  plan_count: 1
  slug: nuvei-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Nuvei Rate Limits
  slug: nuvei-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Nuvei — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: nuvei-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Nuvei — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: nuvei-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: Nuvei API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 3
  slug: nuvei-rules
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 19.5
      score: 6.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 60.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nuvei/nuvei-2026-06-20T190542.png
security:
- kind: domain-security
  name: Nuvei Domain Security
  slug: nuvei-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nuvei
tags:
- Payments
- Payment Processing
- Payment Gateway
- Acquiring
- Payouts
- Alternative Payment Methods
- Fraud Prevention
- Risk Management
- Currency Conversion
- iGaming
- E-Commerce
- Fintech
website: https://nuvei.com
---
