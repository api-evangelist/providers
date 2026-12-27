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
    agent_skills: partial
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 46.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Paymob Agentic Access
  operation_count: 20
  slug: paymob-agentic-access
  summary_line: 20 operations · 18 acting
api_count: 2
apis:
- baseURL: https://payouts.paymobsolutions.com
  baseurl_source: spec
  description: The Accounts API from Paymob — 1 operation(s) for accounts.
  name: Paymob Accounts API
  phrasing_intents:
  - id: budgetInquiry
    intent: Check my payout budget
    question: How much payout budget do I have left?
  phrasing_ops: 1
  slug: paymob-accounts-api
- baseURL: https://accept.paymob.com
  baseurl_source: spec
  description: The Capture API from Paymob — 3 operation(s) for capture.
  name: Paymob Capture API
  phrasing_intents:
  - id: captureTransaction
    intent: Capture an authorized transaction
    question: How do I capture a payment that was authorized but not yet settled?
  - id: voidTransaction
    intent: Void an authorized transaction
    question: How do I cancel a payment before it is captured?
  - id: refundTransaction
    intent: Refund a captured transaction
    question: How do I refund a customer after capturing their payment?
  phrasing_ops: 3
  slug: paymob-capture-api
- baseURL: https://payouts.paymobsolutions.com
  baseurl_source: spec
  description: The Disbursement API from Paymob — 4 operation(s) for disbursement.
  name: Paymob Disbursement API
  phrasing_intents:
  - id: instantCashin
    intent: Send e-money to an anonymous recipient
    question: How do I send money to a mobile wallet recipient without their bank account?
  - id: bulkDisbursement
    intent: Send many disbursements in one request
    question: Can I send payouts to a list of recipients in a single bulk request?
  - id: bulkTransactionInquiry
    intent: Check status of bulk disbursements
    question: How do I check the status of several disbursements by their IDs?
  - id: bulkTransactionInquiryByReference
    intent: Check bulk disbursements by reference
    question: Can I look up bulk disbursements using a reference I chose?
  phrasing_ops: 4
  slug: paymob-disbursement-api
- baseURL: https://accept.paymob.com
  baseurl_source: spec
  description: The Orders API from Paymob — 1 operation(s) for orders.
  name: Paymob Orders API
  phrasing_intents:
  - id: registerOrder
    intent: Register an order for a payment key
    question: How do I register an order so I can get a payment key?
  phrasing_ops: 1
  slug: paymob-orders-api
- baseURL: https://accept.paymob.com
  baseurl_source: spec
  description: The Payment Keys API from Paymob — 1 operation(s) for payment keys.
  name: Paymob Payment Keys API
  phrasing_intents:
  - id: requestPaymentKey
    intent: Request a payment key for an order
    question: How do I get a payment key to accept a customer's card payment?
  phrasing_ops: 1
  slug: paymob-payment-keys-api
- baseURL: https://accept.paymob.com
  baseurl_source: spec
  description: The Payment Links API from Paymob — 2 operation(s) for payment links.
  name: Paymob Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I create a Quick Link so customers can pay a merchant?
  - id: cancelPaymentLink
    intent: Cancel a payment link
    question: How do I cancel a Quick Link so no more payments go through?
  phrasing_ops: 2
  slug: paymob-payment-links-api
- baseURL: https://accept.paymob.com
  baseurl_source: spec
  description: The Payments API from Paymob — 1 operation(s) for payments.
  name: Paymob Payments API
  phrasing_intents:
  - id: payWithPaymentMethod
    intent: Pay with a saved card or wallet
    question: How do I charge a customer's saved card without the iframe?
  phrasing_ops: 1
  slug: paymob-payments-api
- baseURL: https://accept.paymob.com
  baseurl_source: spec
  description: The Transactions API from Paymob — 2 operation(s) for transactions.
  name: Paymob Transactions API
  phrasing_intents:
  - id: retrieveTransactionById
    intent: Get a transaction by ID
    question: How do I look up a transaction by its transaction ID?
  - id: transactionInquiryByOrderId
    intent: Inquire about a transaction by order ID
    question: Can I check a transaction using the merchant order ID?
  phrasing_ops: 2
  slug: paymob-transactions-api
- baseURL: https://accept.paymob.com
  baseurl_source: declared
  description: The Authentication API from Paymob, for authentication.
  name: Paymob Authentication API
  phrasing_intents:
  - id: createAuthToken
    intent: Get a short-lived auth token for the accept API
    question: How do I get an auth token for the accept API with my API key?
  - id: generatePayoutsToken
    intent: Generate an OAuth2 access token for payouts
    question: How do I generate an OAuth2 access token for the payouts API?
  - id: refreshPayoutsToken
    intent: Refresh an expired payouts access token
    question: How do I refresh an expired payouts access token?
  phrasing_ops: 3
  slug: paymob-authentication-api
- baseURL: https://payouts.paymobsolutions.com
  baseurl_source: declared
  description: The Top Up API from Paymob, for top up.
  name: Paymob Top Up API
  phrasing_intents:
  - id: topupRequest
    intent: Top up a recipient by bank transfer
    question: How do I send a top-up to a supplier's bank account?
  - id: topupInquiry
    intent: Check a top-up's status
    question: Has a top-up I sent been credited yet?
  phrasing_ops: 2
  slug: paymob-top-up-api
artifact_total: 114
collections:
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts API
  slug: postman-paymob-accounts-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Authentication API
  slug: postman-paymob-authentication-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Capture API
  slug: postman-paymob-capture-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Card Tokens API
  slug: postman-paymob-card-tokens-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Checkout API
  slug: postman-paymob-checkout-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Disbursement API
  slug: postman-paymob-disbursement-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Intentions API
  slug: postman-paymob-intentions-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Orders API
  slug: postman-paymob-orders-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Payment Keys API
  slug: postman-paymob-payment-keys-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Payment Links API
  slug: postman-paymob-payment-links-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Payments API
  slug: postman-paymob-payments-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Refund API
  slug: postman-paymob-refund-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Saved Card Payments API
  slug: postman-paymob-saved-card-payments-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Subscription Plans API
  slug: postman-paymob-subscription-plans-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Subscriptions API
  slug: postman-paymob-subscriptions-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Topup API
  slug: postman-paymob-topup-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Transactions API
  slug: postman-paymob-transactions-api
- collection_type: postman
  name: Paymob Accept Legacy (v2) Accounts Void API
  slug: postman-paymob-void-api
- collection_type: open
  name: Paymob Accept Legacy (v2) API
  slug: open-paymob-accept-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts API
  slug: open-paymob-accounts-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Authentication API
  slug: open-paymob-authentication-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Capture API
  slug: open-paymob-capture-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Card Tokens API
  slug: open-paymob-card-tokens-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Checkout API
  slug: open-paymob-checkout-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Disbursement API
  slug: open-paymob-disbursement-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Intentions API
  slug: open-paymob-intentions-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Orders API
  slug: open-paymob-orders-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Payment Keys API
  slug: open-paymob-payment-keys-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Payment Links API
  slug: open-paymob-payment-links-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Payments API
  slug: open-paymob-payments-api
- collection_type: open
  name: Paymob Payouts (Send) API
  slug: open-paymob-payouts-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Refund API
  slug: open-paymob-refund-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Saved Card Payments API
  slug: open-paymob-saved-card-payments-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Subscription Plans API
  slug: open-paymob-subscription-plans-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Subscriptions API
  slug: open-paymob-subscriptions-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Topup API
  slug: open-paymob-topup-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Transactions API
  slug: open-paymob-transactions-api
- collection_type: open
  name: Paymob Accept Legacy (v2) Accounts Void API
  slug: open-paymob-void-api
common:
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/paymobaccept/Paymob-AI-Integration-Skill
- group: design
  href: https://artifacts.apis.io/paymob/rules/paymob-rules.yml
  title: ''
  type: Spectral
  url: rules/paymob-rules.yml
- group: design
  href: https://artifacts.apis.io/paymob/rules/paymob-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/paymob-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/paymob/vocabulary/paymob-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paymob-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/paymob/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/paymob/data-model/paymob-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paymob-data-model.yml
- group: design
  href: https://artifacts.apis.io/paymob/conformance/paymob-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymob-conformance.yml
- group: other
  href: https://artifacts.apis.io/paymob/overlays/paymob-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymob-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/paymob/llms/paymob-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymob-llms.txt
- group: agent
  href: https://artifacts.apis.io/paymob/mcp/paymob-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paymob-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paymob/well-known/paymob-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paymob-well-known.yml
- group: other
  href: https://artifacts.apis.io/paymob/hosts/paymob-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paymob-hosts.yml
- group: build
  href: https://artifacts.apis.io/paymob/integrations/paymob-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/paymob-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paymob/vendors/paymob-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paymob-vendors.yml
- group: build
  href: https://artifacts.apis.io/paymob/packages/paymob-packages.yml
  title: ''
  type: Packages
  url: packages/paymob-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.paymob.com/support/faqs
- group: other
  href: https://artifacts.apis.io/paymob/capabilities/paymob-capability-edges.yml
  title: Paymob Business Capability Map
  type: CapabilityMap
  url: capabilities/paymob-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/paymob/finops/paymob-finops.yml
  title: ''
  type: FinOps
  url: finops/paymob-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.paymob.com/en/blog
- group: company
  title: ''
  type: Website
  url: https://www.paymob.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paymob/overview
- group: agent
  href: https://artifacts.apis.io/paymob/agentic-access/paymob-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paymob-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paymob/security/paymob-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymob-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paymob/authentication/paymob-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymob-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://paymob.com
- group: start
  title: Paymob Developer Portal
  type: DeveloperPortal
  url: https://developers.paymob.com
- group: docs
  title: Paymob Documentation
  type: Documentation
  url: https://developers.paymob.com/paymob-docs
- group: start
  title: Getting Started Overview
  type: GettingStarted
  url: https://developers.paymob.com/paymob-docs/getting-started/overview
- group: other
  title: Paymob Egypt Developer Hub
  type: Hub
  url: https://developers.paymob.com/hub/egypt
- group: other
  title: Paymob Saudi Arabia Developer Hub
  type: Hub
  url: https://developers.paymob.com/hub/sa
- group: other
  title: Paymob UAE
  type: Hub
  url: https://paymob.ae
- group: docs
  title: Paymob API Reference (Theneo)
  type: APIReference
  url: https://docs.paymob.com
- group: start
  title: Paymob Accept Dashboard
  type: Console
  url: https://accept.paymob.com/portal2/en/login
- group: start
  title: ''
  type: Signup
  url: https://accept.paymob.com/portal2/en/register
- group: commercial
  title: Paymob Pricing (Egypt)
  type: Pricing
  url: https://www.paymob.com/en/pricing
- group: commercial
  title: Paymob Pricing (UAE)
  type: Pricing
  url: https://paymob.ae/en/pricing
- group: commercial
  href: https://artifacts.apis.io/paymob/plans/paymob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymob-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paymob/rate-limits/paymob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paymob-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/paymob/finops/paymob-finops.yml
  title: FinOps Definition
  type: Documentation
  url: finops/paymob-finops.yml
- group: docs
  href: https://artifacts.apis.io/paymob/rules/paymob-rules.yml
  title: ''
  type: Documentation
  url: rules/paymob-rules.yml
- group: docs
  href: https://artifacts.apis.io/paymob/vocabulary/paymob-vocabulary.yml
  title: ''
  type: Documentation
  url: vocabulary/paymob-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paymob/json-ld/paymob-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paymob-context.jsonld
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PaymobAccept
- group: build
  title: Node.js SDK
  type: SDKs
  url: https://github.com/PaymobAccept/paymob-node
- group: build
  title: PHP SDK
  type: SDKs
  url: https://github.com/PaymobAccept/paymob-php
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/PaymobAccept/paymob-python
- group: build
  title: Java SDK
  type: SDKs
  url: https://github.com/PaymobAccept/paymob-java
- group: build
  title: Flash Checkout Handbook (JS)
  type: SDKs
  url: https://github.com/PaymobAccept/paymob-js
- group: build
  title: Flutter SDK
  type: SDKs
  url: https://github.com/PaymobAccept/flutter_sdk
- group: build
  title: React Native SDK
  type: SDKs
  url: https://github.com/PaymobAccept/paymob-reactnative-sdk
- group: build
  title: Android SDK
  type: SDKs
  url: https://github.com/PaymobAccept/Android-SDK
- group: build
  title: iOS Swift SDK
  type: SDKs
  url: https://github.com/PaymobAccept/Swift-iOS
- group: build
  title: WooCommerce Plugin
  type: SDKs
  url: https://github.com/PaymobAccept/accept-woocommerce
- group: build
  title: Magento 2 Plugin
  type: SDKs
  url: https://github.com/PaymobAccept/accept-magento2
- group: build
  title: OpenCart Plugin
  type: SDKs
  url: https://github.com/PaymobAccept/accept-opencart
- group: docs
  title: Postman Collections
  type: Documentation
  url: https://github.com/PaymobAccept/API-Postman-Collections
- group: build
  title: Paymob Claude Integration Skill
  type: SDKs
  url: https://github.com/PaymobAccept/Paymob-Claude-Integration-Skill
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paymobcompany
- group: start
  title: About Paymob
  type: Portal
  url: https://paymob.com/en/about-us
- group: operate
  title: ''
  type: Contact
  url: https://paymob.com/en/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paymob.com/en/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paymob.com/en/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/paymob/plans/paymob-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymob-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paymob/rate-limits/paymob-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paymob-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/paymob/finops/paymob-finops.yml
  title: FinOps
  type: Documentation
  url: finops/paymob-finops.yml
- group: commercial
  href: https://artifacts.apis.io/paymob/terms/paymob-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paymob-terms-of-service.yml
created: '2026-05-24'
description: Paymob is a Cairo-headquartered, licensed payment infrastructure provider for the MENAP region. Serving roughly 390,000 merchants across Egypt, Saudi Arabia, the United Arab Emirates, Oman, and Pakistan (with Qatar announced), Paymob unifies card acquiring, regional mobile wallets (Vodafone Cash, Etisalat Cash, Orange Money, STC Pay, Oman Net, EasyPaisa, JazzCash), BNPL rails (Tabby, Tamara, valU, Souhoola, Forsa, Aman), Apple Pay, Google Pay, POS terminals, subscriptions, installments, marketplace payouts, mass disbursement (Paymob Send), and an end-to-end cashless commerce platform (Paymob Sync) behind a single Accept / Intentions API surface.
examples:
- key_count: 2
  name: Paymob Create Intention Example
  slug: paymob-create-intention-example
- key_count: 2
  name: Paymob Instant Cashin Example
  slug: paymob-instant-cashin-example
- key_count: 2
  name: Paymob Refund Transaction Example
  slug: paymob-refund-transaction-example
features:
- description: Hosted, fully-branded checkout supporting all regional payment methods from a single integration.
  name: Unified Checkout
- description: Embeddable checkout component for headless / custom-UI merchants.
  name: Pixel
- description: Modern backend-first intention creation with client_secret hand-off and multiple payment methods per intention.
  name: Intentions API (v1)
- description: V2 sharable payment links for social, email, SMS, and WhatsApp collection flows.
  name: Quick Link
- description: Plan and subscription management with suspend/resume/cancel and secondary card support.
  name: Subscriptions Module
- description: Tokenised card storage and one-click / merchant-initiated transactions.
  name: Saved Cards (CIT / MIT)
- description: Native routing to Tabby, Tamara, valU, Souhoola, Forsa, Aman across regional markets.
  name: Installments / BNPL routing
- description: Split-payment and downstream payout automation for marketplaces and platforms.
  name: Marketplace Payouts
- description: Mass disbursement to wallets, bank wallets, and bank cards with bulk and instant rails.
  name: Paymob Send (Payouts)
- description: End-to-end cashless commerce platform combining acceptance, payouts, and reconciliation.
  name: Paymob Sync
- description: Card data tokenised and stored in PCI-certified vaults; 3DS2 across regions.
  name: PCI-DSS certified infrastructure
- description: Integrated risk engine scoring transactions in real time.
  name: Machine-learning fraud detection
- description: Per-region Accept dashboards for transactions, settlements, refunds, payouts.
  name: Real-time merchant dashboards
- description: Local entities in Egypt, KSA, UAE, Oman, Pakistan (Qatar announced) for in-country settlement.
  name: Regional acquiring
- description: HMAC-signed callbacks for transaction lifecycle, disbursement status, and subscription events.
  name: Webhooks
- description: Native wallet integrations across MENAP markets.
  name: Apple Pay, Google Pay, STC Pay, Oman Net, EasyPaisa, JazzCash
finops:
- has_sources: true
  method: derived
  name: Paymob Finops
  primary_unit: transaction
  service_category: ''
  slug: paymob-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paymob.png
integrations:
- description: Official Accept Payments WooCommerce plugin.
  name: WooCommerce
- description: Official Magento 2 plugin for Accept Payments.
  name: Magento 2
- description: Official OpenCart plugin.
  name: OpenCart
- description: Paymob payment gateway available on Shopify.
  name: Shopify
- description: Paymob payment provider for Odoo 19.
  name: Odoo
- description: School fee payment integration.
  name: OpenEduCat
- description: Xero backend integration repository.
  name: Xero
- description: BNPL routing in KSA and UAE checkout.
  name: Tabby
- description: BNPL routing in KSA and UAE checkout.
  name: Tamara
- description: Installment and cash-collection partners across Egypt.
  name: valU / Souhoola / Forsa / Aman
- description: Native digital wallet acceptance across all live regions.
  name: Apple Pay / Google Pay
- description: National wallet acceptance in Saudi Arabia.
  name: STC Pay
- description: Domestic acquiring in Oman.
  name: Oman Net
- description: Pakistani mobile wallet acceptance.
  name: EasyPaisa / JazzCash
json_schemas:
- name: Paymob Disbursement
  property_count: 13
  slug: paymob-disbursement
- name: Paymob Intention
  property_count: 15
  slug: paymob-intention
- name: Token
  property_count: 5
  slug: paymob-token
- name: TopupResponse
  property_count: 5
  slug: paymob-topup-response
- name: Paymob Transaction
  property_count: 16
  slug: paymob-transaction
jsonld:
- class_count: 0
  name: Paymob Context
  property_count: 7
  slug: paymob-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.paymob.com over HTTP.
  name: Paymob MCP Server
  slug: paymob
modified: '2026-10-06'
name: Paymob
nav: Providers
network: true
overview: 'Paymob publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Capture API, Disbursement API, and 7 more. Tagged areas include Payments, Payment Gateway, Fintech, MENA, and MENAP.


  The Paymob catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Paymob''s developer surface includes support, engineering blog, authentication, developer portal, documentation, getting-started guide, API reference, and 59 more developer resources.'
plans:
- name: Paymob Plans Pricing
  plan_count: 2
  slug: paymob-plans-pricing
- name: Paymob Price Estimates
  plan_count: 0
  slug: paymob-price-estimates
random_paper: 8
rate_limits:
- limit_count: 4
  name: Paymob Rate Limits
  slug: paymob-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Paymob — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: paymob-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Paymob API Rules
  rule_count: 8
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 3
  slug: paymob-rules
score:
  band: strong
  composite: 56.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.25
  coverage:
    artifact_dirs: 40
    catalog_earned: 69.0
    catalog_earned_first_party: 8.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 63.6
    developer_ergonomics: 82.0
    discoverability: 66.7
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    - oman
    - pakistan
    - saudi-arabia
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - india-south-asia
    - mena
    - middle-east
    - north-africa
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paymob/paymob-2026-06-20T191508.png
security:
- kind: authentication
  name: Paymob Authentication
  slug: paymob-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Paymob Domain Security
  slug: paymob-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: paymob-bulk-disbursement-status
  slug: paymob-bulk-disbursement-status
  url: https://artifacts.apis.io/paymob/skills/paymob-bulk-disbursement-status.md
- name: paymob-capture-transaction
  slug: paymob-capture-transaction
  url: https://artifacts.apis.io/paymob/skills/paymob-capture-transaction.md
- name: paymob-create-and-cancel-payment-link
  slug: paymob-create-and-cancel-payment-link
  url: https://artifacts.apis.io/paymob/skills/paymob-create-and-cancel-payment-link.md
- name: paymob-top-up
  slug: paymob-top-up
  url: https://artifacts.apis.io/paymob/skills/paymob-top-up.md
slug: paymob
solutions:
- description: Self-serve onboarding with per-transaction pricing for startups, SMBs, and SMEs.
  name: SMB Standard
- description: Custom MDR, dedicated account team, multi-region settlement, advanced fraud tooling.
  name: Enterprise
- description: Split payments, multi-merchant onboarding, and automated downstream payouts.
  name: Marketplace
- description: Sub-merchant onboarding and Paymob Sync for embedded payments.
  name: Platform / PSP
- description: Standalone Send deployment for businesses that need mass disbursement without acceptance.
  name: Payouts-only
tags:
- Payments
- Payment Gateway
- Fintech
- MENA
- MENAP
- Egypt
- Saudi Arabia
- United Arab Emirates
- Pakistan
- Oman
- Card Payments
- Mobile Wallets
- Buy Now Pay Later
- Payouts
- Subscription
use_cases:
- description: Online stores accepting cards, wallets, and BNPL across MENAP through a single integration.
  name: E-commerce checkout
- description: Recurring billing for software and digital subscriptions with retry, suspend, and resume controls.
  name: SaaS subscription billing
- description: Mass payouts to drivers and couriers via instant cashin (Vodafone Cash, Etisalat Cash, bank wallets).
  name: Ride-hailing and delivery payouts
- description: Bulk transfers to employees and suppliers across wallets and bank cards.
  name: Payroll and supplier disbursements
- description: Automated split between platform and sellers with downstream payout.
  name: Marketplace split payments
- description: Subscription, utility, and installment collection across cards, wallets, and cash networks.
  name: Bill payments and recurring collections
- description: POS terminals plus online acceptance unified through Paymob Sync for end-to-end commerce.
  name: Omnichannel retail
- description: Single contractual surface with regional acquiring across Egypt, KSA, UAE, Oman, Pakistan.
  name: Cross-border MENAP expansion
website: https://www.paymob.com/
---
