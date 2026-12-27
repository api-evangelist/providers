---
access_model:
  confidence: medium
  label: Freemium · Requires approval
  onboarding: approval
  pricing: freemium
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
    auth_clarity: bound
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Apple Pay Agentic Access
  operation_count: 6
  slug: apple-pay-agentic-access
  summary_line: 6 operations · 4 acting
api_count: 2
apis:
- description: Native iOS, watchOS, and macOS framework for integrating Apple Pay into mobile and desktop applications. Provides PKPaymentRequest and PKPaymentAuthorizationViewController for in-app Apple Pay checkou
  name: PassKit Framework (Apple Pay)
  slug: passkit-framework-apple-pay
- baseURL: https://apple-pay-gateway.apple.com
  baseurl_source: declared
  description: Register and manage merchant domains for Apple Pay on the Web
  name: Apple Pay Merchant Registration API
  phrasing_intents:
  - id: registerMerchant
    intent: Register a merchant domain for Apple Pay on the Web
    question: How do I register my website domain for Apple Pay on the Web?
  - id: listMerchantDomains
    intent: List domains registered for Apple Pay on the Web
    question: Which domains are registered for Apple Pay on the Web?
  - id: removeMerchantDomain
    intent: Remove a domain from Apple Pay on the Web
    question: How do I stop a domain from accepting Apple Pay?
  phrasing_ops: 3
  slug: apple-pay-merchant-registration-api
- baseURL: https://apple-pay-gateway.apple.com
  baseurl_source: declared
  description: Validate merchant identity and obtain payment sessions
  name: Apple Pay Merchant Validation API
  phrasing_intents:
  - id: requestPaymentSession
    intent: Request an Apple Pay payment session
    question: How does a merchant server get a payment session for Apple Pay on the web?
  phrasing_ops: 1
  slug: apple-pay-merchant-validation-api
- baseURL: https://apple-pay-gateway.apple.com
  baseurl_source: declared
  description: Endpoints for receiving and processing Apple Pay payment tokens
  name: Apple Pay Payment Processing API
  phrasing_intents:
  - id: processApplePayPayment
    intent: Process an Apple Pay payment token
    question: How does a merchant server decrypt and submit an Apple Pay payment token?
  phrasing_ops: 1
  slug: apple-pay-payment-processing-api
- baseURL: https://apple-pay-gateway.apple.com
  baseurl_source: declared
  description: Endpoints for checking payment transaction status
  name: Apple Pay Payment Status API
  phrasing_intents:
  - id: getPaymentStatus
    intent: Check an Apple Pay transaction's status
    question: Has the customer's Apple Pay payment gone through?
  phrasing_ops: 1
  slug: apple-pay-payment-status-api
artifact_total: 50
collections:
- collection_type: postman
  name: Apple Pay JS Merchant Registration API
  slug: postman-apple-pay-merchant-registration-api
- collection_type: postman
  name: Apple Pay JS Merchant Registration Merchant Validation API
  slug: postman-apple-pay-merchant-validation-api
- collection_type: postman
  name: Apple Pay JS Merchant Registration Payment Processing API
  slug: postman-apple-pay-payment-processing-api
- collection_type: postman
  name: Apple Pay JS Merchant Registration Payment Status API
  slug: postman-apple-pay-payment-status-api
- collection_type: open
  name: Apple Pay JS API
  slug: open-apple-pay-js
- collection_type: open
  name: Apple Pay JS Merchant Registration API
  slug: open-apple-pay-merchant-registration-api
- collection_type: open
  name: Apple Pay JS Merchant Registration Merchant Validation API
  slug: open-apple-pay-merchant-validation-api
- collection_type: open
  name: Apple Pay JS Merchant Registration Payment Processing API
  slug: open-apple-pay-payment-processing-api
- collection_type: open
  name: Apple Pay JS Merchant Registration Payment Status API
  slug: open-apple-pay-payment-status-api
- collection_type: open
  name: Apple Pay Payment Token API
  slug: open-apple-pay-payment-token
common:
- group: other
  href: https://artifacts.apis.io/apple-pay/capabilities/apple-pay-capability-edges.yml
  title: Apple Pay Business Capability Map
  type: CapabilityMap
  url: capabilities/apple-pay-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/apple-pay/plans/apple-pay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apple-pay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/apple-pay/rate-limits/apple-pay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/apple-pay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/apple-pay/finops/apple-pay-finops.yml
  title: ''
  type: FinOps
  url: finops/apple-pay-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.apple.com/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/apple-pay/overview
- group: agent
  href: https://artifacts.apis.io/apple-pay/agentic-access/apple-pay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apple-pay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/apple-pay/security/apple-pay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apple-pay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apple-pay/security/apple-pay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apple-pay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/apple-pay/authentication/apple-pay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/apple-pay-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.apple.com/account/
- group: operate
  title: ''
  type: Support
  url: https://developer.apple.com/support/apple-pay/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.apple.com/apple-pay/acceptable-use-guidelines/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.apple.com/apple-pay/get-started/
- group: other
  title: ''
  type: Branding
  url: https://developer.apple.com/apple-pay/marketing/
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.apple.com/system-status/
- group: design
  href: https://artifacts.apis.io/apple-pay/json-ld/apple-pay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apple-pay-context.jsonld
- group: design
  href: https://artifacts.apis.io/apple-pay/rules/apple-pay-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/apple-pay-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/apple-pay/vocabulary/apple-pay-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/apple-pay-vocabulary.yaml
created: '2024-01-01'
description: Apple Pay enables secure, frictionless payments in apps and on the web using the payment cards stored in users' Apple Wallet. It supports Touch ID, Face ID, and Apple Watch authentication for both in-person and online payments. Apple Pay is available on iOS, watchOS, macOS, and via Safari on the web through the Apple Pay JS API, with a PassKit native framework for iOS/watchOS app integration.
examples:
- key_count: 6
  name: Apple Pay Payment Request Example
  slug: apple-pay-payment-request-example
- key_count: 4
  name: Apple Pay Payment Token Example
  slug: apple-pay-payment-token-example
features:
- description: Users authorize payments using biometric authentication on Apple devices
  name: Touch ID and Face ID Authentication
- description: Native iOS and watchOS integration via PassKit framework
  name: In-App Payments
- description: Safari-based Apple Pay checkout via the ApplePaySession JavaScript API
  name: Web Payments
- description: Contactless payments from Apple Watch without needing iPhone
  name: Apple Watch Support
- description: Supports Visa, Mastercard, Amex, Discover, JCB, UnionPay, and more
  name: Multiple Card Networks
- description: Domain verification ensures only registered merchants can use Apple Pay
  name: Merchant Domain Verification
- description: Subscription and automatic payment support via automatic payment requests
  name: Recurring Payments
- description: Support for deferred billing like hotel deposits and pre-orders
  name: Deferred Payments
finops:
- has_sources: true
  method: generated
  name: Apple Pay Finops
  primary_unit: ''
  service_category: Payments / Digital Wallet
  slug: apple-pay-finops
  template: false
image: https://developer.apple.com/assets/elements/icons/apple-pay/apple-pay-96x96.png
integrations:
- description: Stripe Elements and Stripe.js support Apple Pay via the Payment Request Button
  name: Stripe
- description: PayPal's Braintree SDK provides Apple Pay integration for iOS and web
  name: Braintree
- description: Square's iOS SDK supports Apple Pay for in-app and contactless payments
  name: Square
- description: Adyen payment platform supports Apple Pay for web and mobile checkout
  name: Adyen
- description: Shopify natively supports Apple Pay for accelerated checkout
  name: Shopify
- description: WooCommerce Stripe plugin enables Apple Pay on WordPress stores
  name: WooCommerce
json_schemas:
- name: Apple Pay Payment Request
  property_count: 16
  slug: apple-pay-payment-request
- name: Apple Pay Payment Token
  property_count: 3
  slug: apple-pay-payment-token
json_structures:
- name: Apple Pay Payment Request Structure
  property_count: 16
  slug: apple-pay-payment-request-structure
- name: Apple Pay Payment Token Structure
  property_count: 3
  slug: apple-pay-payment-token-structure
jsonld:
- class_count: 0
  name: Apple Pay Context
  property_count: 10
  slug: apple-pay-context
layout: provider
modified: '2026-05-19'
name: Apple Pay
nav: Providers
network: true
overview: 'Apple Pay publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Merchant Registration API, Merchant Validation API, Payment Processing API, and 2 more. Tagged areas include Apple, Contactless Payments, Digital Wallet, E-Commerce, and Mobile Payments.


  The Apple Pay catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Apple Pay''s developer surface includes authentication, developer portal, support, getting-started guide, and 15 more developer resources.'
plans:
- name: Apple Pay Plans Pricing
  plan_count: 2
  slug: apple-pay-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 3
  name: Apple Pay Rate Limits
  slug: apple-pay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Apple Pay — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: apple-pay-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Apple Pay API Rules
  rule_count: 29
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 16
  slug: apple-pay-spectral-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 19.5
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.94
  coverage:
    artifact_dirs: 24
    catalog_earned: 68.0
    catalog_earned_first_party: 0.0
    catalog_gap: 47.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 72.4
    developer_ergonomics: 61.6
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 44.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/apple-pay/apple-pay-2026-06-20T172320.png
security:
- kind: authentication
  name: Apple Pay Authentication
  slug: apple-pay-authentication
  summary_line: mutualTLS · 1 scheme
- kind: domain-security
  name: Apple Pay Domain Security
  slug: apple-pay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Apple Pay Vulnerability Disclosure
  slug: apple-pay-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apple-pay
tags:
- Apple
- Contactless Payments
- Digital Wallet
- E-Commerce
- Mobile Payments
- Payments
use_cases:
- description: One-tap checkout on web and mobile using saved payment cards
  name: E-Commerce Checkout
- description: Native iOS app purchases with Face ID or Touch ID authentication
  name: In-App Purchases
- description: Setting up recurring subscription payments authorized by the user
  name: Subscription Billing
- description: Tap-to-pay at point-of-sale terminals using iPhone or Apple Watch
  name: Contactless In-Store Payments
- description: Paying for transit and transportation with Express Mode
  name: Transit Payments
website: https://www.apple.com/
---
