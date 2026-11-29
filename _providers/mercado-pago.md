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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 31
  human_in_the_loop: 0
  name: Mercado Pago Agentic Access
  operation_count: 60
  slug: mercado-pago-agentic-access
  summary_line: 60 operations · 31 acting
api_count: 1
apis:
- description: 'Hosted, pre-configured checkout experience. Merchants create a preference via API, then redirect the buyer to a Mercado Pago hosted page that handles UI, payment-method selection, 3DS, and returns to '
  name: Mercado Pago Checkout Pro
  slug: checkout-pro
- description: 'Composable web components ("bricks") merchants embed in their own UI — card form, wallet, payment-method picker, status screen, security code. Lets merchants assemble a branded checkout while Mercado '
  name: Mercado Pago Checkout Bricks
  slug: checkout-bricks
- description: Full server-side checkout control. Tokenise cards client-side, create a payment server-side, manage 3DS challenges, handle capture, refund, and installments — all without redirecting the buyer.
  name: Mercado Pago Checkout API
  slug: checkout-api
- description: Next-generation unified Orders API consolidating payments, captures, refunds, and transactions under a single resource. Supports multi-method orders, partial captures, partial refunds, and async proce
  name: Mercado Pago Orders API
  slug: orders
- description: Recurring payment subscriptions (preapproval) with scheduling, shared plans, free trial, proration, and pause / resume / cancel. Supports both subscription plans (preapproval_plan) and per-customer pr
  name: Mercado Pago Subscriptions API
  slug: subscriptions
- description: No-code / low-code link generation for collecting a one-off or recurring payment via shareable URL or button — SMS, WhatsApp, email, social.
  name: Mercado Pago Payment Links API
  slug: payment-links
- description: Manage stored customers and tokenised cards for one-click and recurring payments. CRUD for customers, addresses, and card tokens.
  name: Mercado Pago Customers & Cards API
  slug: customers-cards
- description: Aggregate a preference + its payments into a single merchant_order resource for reconciliation, multi-payment handling, and order lifecycle.
  name: Mercado Pago Merchant Orders API
  slug: merchant-orders
- description: Integrates merchant systems with Mercado Pago Point card readers for in-person payments. Push an amount to a paired terminal, manage stores, points-of-sale, and terminals, and reconcile via the same p
  name: Mercado Pago Point API (POS)
  slug: point
- description: Static and dynamic QR code APIs for in-person collection, with order-linked status retrieval and webhook callbacks. Underpins the Mercado Pago wallet QR pay flow.
  name: Mercado Pago QR API
  slug: qr
- description: Retrieve and respond to chargebacks, including dispute reason codes and lifecycle states.
  name: Mercado Pago Chargebacks API
  slug: chargebacks
- description: Post-sale claims, mediations, evidence upload, messages, and notification retrieval for resolving buyer disputes.
  name: Mercado Pago Claims & Disputes API
  slug: claims
- description: Generate, configure, and download release / settlement / account-money reports for reconciliation and accounting.
  name: Mercado Pago Reports API
  slug: reports
- description: 'OAuth 2.0 authorisation-code flow for platform integrations: marketplaces and partners obtain delegated access tokens on behalf of merchants.'
  name: Mercado Pago OAuth 2.0 API
  slug: oauth
- description: Event-driven notifications for payments, refunds, chargebacks, subscriptions, merchant orders, and account changes. Webhooks are signed with an x-signature header so receivers can verify authenticity.
  name: Mercado Pago Webhooks / Notifications
  slug: webhooks
- description: Official Node.js / TypeScript SDK wrapping the Mercado Pago REST APIs for payments, preferences, subscriptions, customers, cards, and merchant orders.
  name: Mercado Pago Node.js SDK
  slug: sdk-node
- description: Official Python SDK wrapping the Mercado Pago REST APIs.
  name: Mercado Pago Python SDK
  slug: sdk-python
- description: Official PHP SDK wrapping the Mercado Pago REST APIs. Used by the WooCommerce plugin and most LATAM PHP merchant stacks.
  name: Mercado Pago PHP SDK
  slug: sdk-php
- description: Official Ruby SDK wrapping the Mercado Pago REST APIs.
  name: Mercado Pago Ruby SDK
  slug: sdk-ruby
- description: Official Java SDK wrapping the Mercado Pago REST APIs.
  name: Mercado Pago Java SDK
  slug: sdk-java
- description: Official .NET / C# SDK wrapping the Mercado Pago REST APIs.
  name: Mercado Pago .NET SDK
  slug: sdk-dotnet
- description: Official Go SDK for the Mercado Pago REST APIs.
  name: Mercado Pago Go SDK
  slug: sdk-go
- description: Official iOS / Swift mobile SDK providing card tokenisation, hosted payment screens, and Checkout integration for native iOS apps.
  name: Mercado Pago iOS SDK
  slug: sdk-ios
- description: Official Android / Kotlin mobile SDK for tokenisation, payment screens, and Checkout integration in native Android apps.
  name: Mercado Pago Android SDK
  slug: sdk-android
- description: 'Command-line interface for managing Mercado Pago integrations: trigger test events, inspect webhook deliveries, scaffold sample apps, and run local listeners. Distributed via a Homebrew tap.'
  name: Mercado Pago CLI
  slug: cli
- description: Model Context Protocol server exposing Mercado Pago APIs as tools for AI agents and IDE assistants. Enables agent-driven payment, preference, and checkout workflows from Anthropic, OpenAI, and other M
  name: Mercado Pago MCP Server
  slug: mcp
- description: Official WooCommerce gateway plugin enabling Mercado Pago Checkout Pro, Bricks, and Checkout API payment methods in WordPress stores.
  name: Mercado Pago WooCommerce Plugin
  slug: woocommerce
- description: Official n8n workflow automation node for orchestrating Mercado Pago operations alongside other SaaS apps.
  name: Mercado Pago n8n Node
  slug: n8n
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: OAuth 2.0 authorisation flows
  name: Mercado Pago Authentication API
  phrasing_intents:
  - id: createOauthToken
    intent: Create or refresh an OAuth access token
    question: How do I exchange an authorization code for an OAuth access token?
  phrasing_ops: 1
  slug: mercado-pago-authentication-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Tokenised customer cards
  name: Mercado Pago Cards API
  phrasing_intents:
  - id: saveCustomerCard
    intent: Save a card token for a customer
    question: How do I store a card token so a customer can pay again later?
  - id: listCustomerCards
    intent: List a customer's saved cards
    question: Which cards has a customer saved for future payments?
  - id: getCustomerCard
    intent: Get one saved card
    question: What details are stored for a specific card on a customer's account?
  - id: deleteCustomerCard
    intent: Remove a saved card
    question: How do I remove a card from a customer's account?
  phrasing_ops: 4
  slug: mercado-pago-cards-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Read chargebacks and disputes
  name: Mercado Pago Chargebacks API
  phrasing_intents:
  - id: getChargeback
    intent: Get a chargeback
    question: What is the status of a chargeback I filed?
  phrasing_ops: 1
  slug: mercado-pago-chargebacks-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Buyer claims, mediations, and evidence
  name: Mercado Pago Claims API
  phrasing_intents:
  - id: getClaim
    intent: Get a chargeback claim
    question: What is the status of a chargeback claim?
  - id: searchClaims
    intent: Search chargeback claims
    question: Which chargeback claims have I filed?
  phrasing_ops: 2
  slug: mercado-pago-claims-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Stored customers and addresses
  name: Mercado Pago Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to Mercado Pago?
  - id: searchCustomers
    intent: Search customers
    question: Which customers have a phone number on file?
  - id: getCustomer
    intent: Get a customer
    question: What details are stored for one customer?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's phone number?
  phrasing_ops: 4
  slug: mercado-pago-customers-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Aggregated preference + payments order resource
  name: Mercado Pago Merchant Orders API
  phrasing_intents:
  - id: createMerchantOrder
    intent: Create a merchant order
    question: How do I create a merchant order for a customer?
  - id: searchMerchantOrders
    intent: Search merchant orders
    question: Which merchant orders have been created?
  - id: getMerchantOrder
    intent: Get a merchant order
    question: How do I look up one merchant order by ID?
  - id: updateMerchantOrder
    intent: Update a merchant order
    question: Can I update an existing merchant order?
  phrasing_ops: 4
  slug: mercado-pago-merchant-orders-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Unified Orders API (next-generation checkout)
  name: Mercado Pago Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a merchant order
    question: How do I create an order for a customer's purchase?
  - id: getOrder
    intent: Get an order
    question: What is the status of an order I created?
  - id: captureOrder
    intent: Capture an order
    question: How do I capture an order after the customer pays?
  - id: cancelOrder
    intent: Cancel an order
    question: How do I cancel an order before it is captured?
  - id: refundOrder
    intent: Refund an order
    question: How do I refund an order to a customer?
  - id: addOrderTransaction
    intent: Add a transaction to an order
    question: How do I add a new transaction to an existing order?
  phrasing_ops: 6
  slug: mercado-pago-orders-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Discover available payment methods
  name: Mercado Pago Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List payment methods available for checkout
    question: Which payment methods can I offer on my checkout?
  - id: listIdentificationTypes
    intent: List customer ID types
    question: What ID types can I collect from customers?
  phrasing_ops: 2
  slug: mercado-pago-payment-methods-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Create, capture, refund, and search payments
  name: Mercado Pago Payments API
  phrasing_intents:
  - id: createPayment
    intent: Create a payment
    question: How do I charge a customer's card through Mercado Pago?
  - id: searchPayments
    intent: Search payments
    question: Which payments were captured in a date range?
  - id: getPayment
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: updatePayment
    intent: Capture, cancel or update a payment
    question: How do I capture a payment that was authorized but not yet captured?
  - id: cancelPayment
    intent: Cancel a payment
    question: How do I cancel a payment before it is captured?
  phrasing_ops: 5
  slug: mercado-pago-payments-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Subscription plans
  name: Mercado Pago Plans API
  phrasing_intents:
  - id: createPlan
    intent: Create a subscription plan
    question: How do I set up a recurring subscription plan?
  - id: searchPlans
    intent: Search subscription plans
    question: Which subscription plans exist?
  - id: getPlan
    intent: Get a subscription plan
    question: What are the details of a subscription plan?
  - id: updatePlan
    intent: Update a subscription plan
    question: How do I change an existing subscription plan?
  phrasing_ops: 4
  slug: mercado-pago-plans-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: In-person POS (stores, terminals)
  name: Mercado Pago Point API
  phrasing_intents:
  - id: createStore
    intent: Create a Point of Sale store
    question: How do I register a new store for Point of Sale?
  - id: searchStores
    intent: List Point of Sale stores
    question: Which stores are registered for my Point of Sale?
  - id: getStore
    intent: Get a Point of Sale store
    question: What are the details of one of my Point stores?
  - id: updateStore
    intent: Update a Point of Sale store
    question: Can I rename or change a store's details?
  - id: deleteStore
    intent: Delete a Point of Sale store
    question: Can I delete a store I no longer use for Point?
  - id: createPos
    intent: Create a Point of Sale terminal
    question: How do I register a new POS terminal?
  - id: searchPos
    intent: List Point of Sale terminals
    question: Which POS terminals are registered for my account?
  - id: getPos
    intent: Get a Point of Sale terminal
    question: What are the details of one of my POS terminals?
  phrasing_ops: 11
  slug: mercado-pago-point-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  conformant_ops: 0
  description: Checkout Pro preferences
  name: Mercado Pago Preferences API
  phrasing_intents:
  - id: createPreference
    intent: Create a checkout preference
    question: How do I create a checkout preference with items and a payer?
  - id: searchPreferences
    intent: Search saved preferences
    question: Can I find a saved preference by ID or name?
  - id: getPreference
    intent: Get a checkout preference
    question: What items and URLs are on a specific preference?
  - id: updatePreference
    intent: Update a checkout preference
    question: How do I change the items on an existing preference?
  phrasing_ops: 4
  slug: mercado-pago-preferences-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: QR-code in-person collection
  name: Mercado Pago QR API
  phrasing_intents:
  - id: createQrOrder
    intent: Create a QR order for in-person payments
    question: How do I create a QR order for a point-of-sale payment?
  - id: deleteQrOrder
    intent: Delete a QR order
    question: How do I clear the QR order from a point-of-sale terminal?
  phrasing_ops: 2
  slug: mercado-pago-qr-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Refund payments
  name: Mercado Pago Refunds API
  phrasing_intents:
  - id: refundPayment
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: listRefunds
    intent: List refunds on a payment
    question: Which refunds have been issued against a payment?
  - id: getRefund
    intent: Get one refund on a payment
    question: What is the status of a specific refund?
  phrasing_ops: 3
  slug: mercado-pago-refunds-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Settlement and release reports
  name: Mercado Pago Reports API
  phrasing_intents:
  - id: createReleaseReport
    intent: Generate a release report
    question: How do I generate a new release report for my account?
  - id: listReleaseReports
    intent: List release reports
    question: Which release reports have been generated for my account?
  - id: downloadReleaseReport
    intent: Download a release report
    question: How do I download a release report I generated?
  phrasing_ops: 3
  slug: mercado-pago-reports-api
- baseURL: https://api.mercadopago.com
  baseurl_source: declared
  description: Recurring preapproval subscriptions
  name: Mercado Pago Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Create a recurring payment subscription
    question: How do I set up a recurring subscription that charges a card automatically?
  - id: searchSubscriptions
    intent: Search subscriptions
    question: Which recurring subscriptions have I created?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of one subscription?
  - id: updateSubscription
    intent: Update a subscription
    question: Can I change a subscription's status or details?
  phrasing_ops: 4
  slug: mercado-pago-subscriptions-api
artifact_total: 85
asyncapis:
- description: Mercado Pago webhook notifications for payments, refunds, chargebacks, merchant orders, subscriptions, and POS events. Webhook payloads include `x-signature` and `x-request-id` headers — receivers MUS
  name: Mercado Pago Webhooks (IPN / Webhooks v2)
  slug: mercado-pago-asyncapi
collections:
- collection_type: open
  name: Mercado Pago REST Authentication API
  slug: open-mercado-pago-authentication-api
- collection_type: open
  name: Mercado Pago REST Authentication Cards API
  slug: open-mercado-pago-cards-api
- collection_type: open
  name: Mercado Pago REST Authentication Chargebacks API
  slug: open-mercado-pago-chargebacks-api
- collection_type: open
  name: Mercado Pago REST Authentication Claims API
  slug: open-mercado-pago-claims-api
- collection_type: open
  name: Mercado Pago REST Authentication Customers API
  slug: open-mercado-pago-customers-api
- collection_type: open
  name: Mercado Pago REST Authentication Merchant Orders API
  slug: open-mercado-pago-merchant-orders-api
- collection_type: open
  name: Mercado Pago REST Authentication Orders API
  slug: open-mercado-pago-orders-api
- collection_type: open
  name: Mercado Pago REST Authentication Payment Methods API
  slug: open-mercado-pago-payment-methods-api
- collection_type: open
  name: Mercado Pago REST Authentication Payments API
  slug: open-mercado-pago-payments-api
- collection_type: open
  name: Mercado Pago REST Authentication Plans API
  slug: open-mercado-pago-plans-api
- collection_type: open
  name: Mercado Pago REST Authentication Point API
  slug: open-mercado-pago-point-api
- collection_type: open
  name: Mercado Pago REST Authentication Preferences API
  slug: open-mercado-pago-preferences-api
- collection_type: open
  name: Mercado Pago REST Authentication QR API
  slug: open-mercado-pago-qr-api
- collection_type: open
  name: Mercado Pago REST Authentication Refunds API
  slug: open-mercado-pago-refunds-api
- collection_type: open
  name: Mercado Pago REST Authentication Reports API
  slug: open-mercado-pago-reports-api
- collection_type: open
  name: Mercado Pago REST Authentication Subscriptions API
  slug: open-mercado-pago-subscriptions-api
- collection_type: open
  name: Mercado Pago REST API
  slug: open-mercado-pago
common:
- group: other
  href: https://artifacts.apis.io/mercado-pago/capabilities/mercado-pago-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/mercado-pago-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/mercadopago/sdk-nodejs/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/mercadopago/sdk-nodejs/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/mercadopago/sdk-nodejs/blob/master/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/mercadopago/sdk-nodejs/blob/master/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/mercadopago/sdk-nodejs/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/mercado-pago/agentic-access/mercado-pago-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mercado-pago-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/mercado-pago/security/mercado-pago-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mercado-pago-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/mercado-pago/authentication/mercado-pago-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mercado-pago-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mercado-pago/scopes/mercado-pago-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mercado-pago-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.mercadopago.com/
- group: other
  title: ''
  type: Developers
  url: https://www.mercadopago.com.br/developers/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.mercadopago.com.br/developers/en/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.mercadopago.com.br/developers/en/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.mercadopago.com.br/developers/en/docs/your-integrations/credentials
- group: operate
  title: ''
  type: Status
  url: https://status.mercadopago.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/mercadopago
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mercadopago
- group: other
  title: ''
  type: HomebrewTap
  url: https://github.com/mercadopago/homebrew-tap
- group: operate
  title: ''
  type: Discord
  url: https://discord.com/invite/mercadopagodevelopers
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/mercado-pago/refs/heads/main/plans/mercado-pago-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/mercado-pago/refs/heads/main/rate-limits/mercado-pago-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/mercado-pago/refs/heads/main/finops/mercado-pago-finops.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/mercado-pago/refs/heads/main/vocabulary/mercado-pago-vocabulary.yml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/mercado-pago/refs/heads/main/json-ld/mercado-pago-context.jsonld
- group: design
  title: ''
  type: SpectralRuleset
  url: https://raw.githubusercontent.com/api-evangelist/mercado-pago/refs/heads/main/rules/mercado-pago-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://www.mercadopago.com.ar/developers/en/news
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/mercadopago/openapi/blob/4bf7b8751434d29f5a1d9a2dfe498c69ce50d3cb/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/mercado-pago/data-license/mercado-pago-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mercado-pago-data-license.yml
created: '2026-05-25'
description: Mercado Pago is the payments and financial-services arm of Mercado Libre, Latin America's largest e-commerce and fintech platform. Founded in 2003, it processes a substantial share of LatAm digital payments across Brazil (PIX, Boleto, cards), Argentina, Mexico (SPEI, OXXO), Chile, Colombia, Peru, and Uruguay, with consumer wallet, merchant acquiring, card issuing, lending, and crypto products layered on top. The developer portal at developers.mercadopago.com exposes a deep payments stack — Checkout Pro (hosted), Checkout Bricks (composable web components), Checkout API (full server-side control), Orders API (next-gen checkout), Subscriptions, Payment Links, Point (in-person card readers), and QR payments — backed by REST APIs and official SDKs in Node.js / TypeScript, Python, PHP, Ruby, Java, .NET, Go, iOS, and Android, plus a CLI, an MCP server for AI agents, e-commerce plugins (WooCommerce, VTEX, Tiendanube, Shopify), and an n8n integration. Regional developer portals (.com.ar,
  .com.br, .com.mx, .com.cl, .com.co, .com.pe, .com.uy) localise docs and pricing per LATAM market.
examples:
- key_count: 2
  name: Mercado Pago Create Payment Example
  slug: mercado-pago-create-payment-example
- key_count: 2
  name: Mercado Pago Create Preference Example
  slug: mercado-pago-create-preference-example
- key_count: 2
  name: Mercado Pago Create Subscription Example
  slug: mercado-pago-create-subscription-example
- key_count: 2
  name: Mercado Pago Refund Payment Example
  slug: mercado-pago-refund-payment-example
- key_count: 2
  name: Mercado Pago Webhook Payment Example
  slug: mercado-pago-webhook-payment-example
finops:
- has_sources: false
  method: generated
  name: Mercado Pago Finops
  primary_unit: ''
  service_category: Payments
  slug: mercado-pago-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/mercado-pago.png
json_schemas:
- name: Mercado Pago Payment
  property_count: 17
  slug: mercado-pago-payment
- name: Mercado Pago Checkout Preference
  property_count: 11
  slug: mercado-pago-preference
- name: Mercado Pago Refund
  property_count: 7
  slug: mercado-pago-refund
- name: Mercado Pago Subscription (Preapproval)
  property_count: 11
  slug: mercado-pago-subscription
json_structures:
- name: Mercado Pago Payment Structure
  property_count: 14
  slug: mercado-pago-payment-structure
- name: Mercado Pago Preference Structure
  property_count: 10
  slug: mercado-pago-preference-structure
jsonld:
- class_count: 33
  name: Mercado Pago Context
  property_count: 0
  slug: mercado-pago-context
layout: provider
modified: '2026-05-25'
name: Mercado Pago
nav: Providers
network: true
overview: 'Mercado Pago publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 44 APIs, including Webhooks / Notifications, Authentication API, Cards API, and 41 more. Tagged areas include Payments, Checkout, Subscription, Point-of-Sale, and QR.


  The Mercado Pago catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  Mercado Pago''s developer surface includes authentication, documentation, API reference, getting-started guide, status page, engineering blog, and 23 more developer resources.'
plans:
- name: Mercado Pago Plans Pricing
  plan_count: 2
  slug: mercado-pago-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 3
  name: Mercado Pago Rate Limits
  slug: mercado-pago-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Mercado Pago — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: mercado-pago-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Mercado Pago — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: mercado-pago-jsonschema-spectral-rules
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: Mercado Pago — openapi rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: mercado-pago-openapi-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Mercado Pago API Rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: mercado-pago-rules
scopes:
- name: Mercado Pago Scopes
  scope_count: 3
  slug: mercado-pago-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 19.5
      score: 18.8
      weight: 0.15
    - against: base
      contribution: 2.52
      facet: open_source
      score: 65.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.51
  coverage:
    artifact_dirs: 28
    catalog_earned: 53.5
    catalog_earned_first_party: 0.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 19.7
    contract_quality: 62.9
    developer_ergonomics: 54.8
    discoverability: 60.7
    operational_transparency: 26.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    - brazil
    - chile
    - colombia
    - mexico
    - peru
    - uruguay
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  open_source:
    applies: true
    score: 65.0
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 16
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/mercado-pago/mercado-pago-2026-06-20T185325.png
security:
- kind: authentication
  name: Mercado Pago Authentication
  slug: mercado-pago-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Mercado Pago Domain Security
  slug: mercado-pago-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: mercado-pago
tags:
- Payments
- Checkout
- Subscription
- Point-of-Sale
- QR
- Pix
- SDK
- Wallets
- Acquiring
- Lending
- Issuing
- Latin America
- Brazil
- Argentina
- Mexico
- Chile
- Colombia
- Peru
- Uruguay
- Fintech
website: https://www.mercadopago.com/
---
