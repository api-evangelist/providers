---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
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
  score: 35.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: PayMongo Agentic Access
  operation_count: 28
  slug: paymongo-agentic-access
  summary_line: 28 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Checkout Sessions API from PayMongo — 3 operation(s) for checkout sessions.
  name: PayMongo Checkout Sessions API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Host a checkout page for a payment intent
    question: How do I send a customer to a hosted checkout page for a payment intent?
  - id: retrieveCheckoutSession
    intent: Get a hosted checkout session
    question: Has a customer finished the hosted checkout session?
  - id: expireCheckoutSession
    intent: Expire a hosted checkout session
    question: Can I close a hosted checkout session early?
  phrasing_ops: 3
  slug: paymongo-checkout-sessions-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Customers API from PayMongo — 2 operation(s) for customers.
  name: PayMongo Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I create a customer record for a new buyer?
  - id: listCustomers
    intent: List customers
    question: Who are my customers?
  - id: retrieveCustomer
    intent: Retrieve a customer
    question: What details are stored for one customer?
  - id: updateCustomer
    intent: Update a customer
    question: Can I change an existing customer's details?
  - id: deleteCustomer
    intent: Delete a customer
    question: Can I remove a customer record?
  phrasing_ops: 5
  slug: paymongo-customers-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Payment Intents API from PayMongo — 3 operation(s) for payment intents.
  name: PayMongo Payment Intents API
  phrasing_intents:
  - id: createPaymentIntent
    intent: Create a payment intent
    question: How do I start a payment intent for a customer?
  - id: retrievePaymentIntent
    intent: Get a payment intent
    question: What is the status of a payment intent?
  - id: attachPaymentIntent
    intent: Attach a payment method to a payment intent
    question: How do I pay a payment intent with a card?
  phrasing_ops: 3
  slug: paymongo-payment-intents-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Payment Links API from PayMongo — 2 operation(s) for payment links.
  name: PayMongo Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a shareable payment link
    question: How do I generate a link a customer can pay a specific amount through?
  - id: retrievePaymentLink
    intent: Get a payment link
    question: What is the status of a payment link I created?
  phrasing_ops: 2
  slug: paymongo-payment-links-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Payment Methods API from PayMongo — 2 operation(s) for payment methods.
  name: PayMongo Payment Methods API
  phrasing_intents:
  - id: createPaymentMethod
    intent: Create a payment method
    question: How do I save a card or GCash number for a customer?
  - id: retrievePaymentMethod
    intent: Get a payment method
    question: What details are stored on a saved payment method?
  phrasing_ops: 2
  slug: paymongo-payment-methods-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Payments API from PayMongo — 2 operation(s) for payments.
  name: PayMongo Payments API
  phrasing_intents:
  - id: listPayments
    intent: List all payments
    question: Which payments have been processed on my account?
  - id: retrievePayment
    intent: Get a payment
    question: How do I look up one payment by id?
  phrasing_ops: 2
  slug: paymongo-payments-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The QR Ph API from PayMongo — 1 operation(s) for qr ph.
  name: PayMongo QR Ph API
  phrasing_intents:
  - id: createStaticQrPh
    intent: Create a static QR Ph code
    question: How do I generate a reusable QR code for in-store payments in the Philippines?
  phrasing_ops: 1
  slug: paymongo-qr-ph-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Refunds API from PayMongo — 2 operation(s) for refunds.
  name: PayMongo Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a payment
    question: How do I refund a customer's payment?
  - id: listRefunds
    intent: List refunds
    question: Which refunds have I issued?
  - id: retrieveRefund
    intent: Get a refund
    question: What is the status of a specific refund?
  phrasing_ops: 3
  slug: paymongo-refunds-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Sources API from PayMongo — 2 operation(s) for sources.
  name: PayMongo Sources API
  phrasing_intents:
  - id: createSource
    intent: Create a GCash or GrabPay source (legacy)
    question: How do I start a GCash or GrabPay payment with the legacy source workflow?
  - id: retrieveSource
    intent: Get a source
    question: What is the status of a GCash or GrabPay source I created?
  phrasing_ops: 2
  slug: paymongo-sources-api
- baseURL: https://api.paymongo.com/v1
  baseurl_source: declared
  description: The Webhooks API from PayMongo — 4 operation(s) for webhooks.
  name: PayMongo Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I get PayMongo to send payment events to my server?
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: retrieveWebhook
    intent: Get a webhook endpoint
    question: What URL and event types does one webhook use?
  - id: enableWebhook
    intent: Enable a webhook endpoint
    question: How do I turn a disabled webhook back on?
  - id: disableWebhook
    intent: Disable a webhook endpoint
    question: How do I stop a webhook from sending events?
  phrasing_ops: 5
  slug: paymongo-webhooks-api
artifact_total: 45
asyncapis:
- description: ''
  name: Paymongo Webhooks
  slug: paymongo-webhooks
collections:
- collection_type: postman
  name: PayMongo Checkout Sessions API
  slug: postman-paymongo-checkout-sessions-api
- collection_type: postman
  name: PayMongo Checkout Sessions Customers API
  slug: postman-paymongo-customers-api
- collection_type: postman
  name: PayMongo Checkout Sessions Payment Intents API
  slug: postman-paymongo-payment-intents-api
- collection_type: postman
  name: PayMongo Checkout Sessions Payment Links API
  slug: postman-paymongo-payment-links-api
- collection_type: postman
  name: PayMongo Checkout Sessions Payment Methods API
  slug: postman-paymongo-payment-methods-api
- collection_type: postman
  name: PayMongo Checkout Sessions Payments API
  slug: postman-paymongo-payments-api
- collection_type: postman
  name: PayMongo Checkout Sessions QR Ph API
  slug: postman-paymongo-qr-ph-api
- collection_type: postman
  name: PayMongo Checkout Sessions Refunds API
  slug: postman-paymongo-refunds-api
- collection_type: postman
  name: PayMongo Checkout Sessions Sources API
  slug: postman-paymongo-sources-api
- collection_type: postman
  name: PayMongo Checkout Sessions Webhooks API
  slug: postman-paymongo-webhooks-api
- collection_type: open
  name: PayMongo Checkout Sessions API
  slug: open-paymongo-checkout-sessions-api
- collection_type: open
  name: PayMongo Checkout Sessions Customers API
  slug: open-paymongo-customers-api
- collection_type: open
  name: PayMongo Checkout Sessions Payment Intents API
  slug: open-paymongo-payment-intents-api
- collection_type: open
  name: PayMongo Checkout Sessions Payment Links API
  slug: open-paymongo-payment-links-api
- collection_type: open
  name: PayMongo Checkout Sessions Payment Methods API
  slug: open-paymongo-payment-methods-api
- collection_type: open
  name: PayMongo Checkout Sessions Payments API
  slug: open-paymongo-payments-api
- collection_type: open
  name: PayMongo Checkout Sessions QR Ph API
  slug: open-paymongo-qr-ph-api
- collection_type: open
  name: PayMongo Checkout Sessions Refunds API
  slug: open-paymongo-refunds-api
- collection_type: open
  name: PayMongo Checkout Sessions Sources API
  slug: open-paymongo-sources-api
- collection_type: open
  name: PayMongo Checkout Sessions Webhooks API
  slug: open-paymongo-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/paymongo/capabilities/paymongo-capability-edges.yml
  title: PayMongo Business Capability Map
  type: CapabilityMap
  url: capabilities/paymongo-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/paymongo/overview
- group: agent
  href: https://artifacts.apis.io/paymongo/agentic-access/paymongo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/paymongo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/paymongo/security/paymongo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/paymongo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/paymongo/security/paymongo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/paymongo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/paymongo/security/paymongo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymongo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/paymongo/authentication/paymongo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paymongo-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paymongo
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/paymongo
- group: company
  title: ''
  type: Website
  url: https://www.paymongo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.paymongo.com/
- group: commercial
  href: https://artifacts.apis.io/paymongo/plans/paymongo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymongo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/paymongo/rate-limits/paymongo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paymongo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paymongo/finops/paymongo-finops.yml
  title: ''
  type: FinOps
  url: finops/paymongo-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.paymongo.com/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.paymongo.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.paymongo.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.paymongo.com/docs/payment-acceptance-quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paymongo.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.paymongo.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.paymongo.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paymongo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paymongo.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paymongo.com
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.paymongo.com/docs/older-workflows
- group: auth
  title: ''
  type: Security
  url: https://docs.paymongo.com/docs/keeping-payments-secure
- group: auth
  title: ''
  type: Compliance
  url: https://www.paymongo.com/secure
- group: agent
  href: https://artifacts.apis.io/paymongo/llms/paymongo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymongo-llms.txt
- group: build
  href: https://artifacts.apis.io/paymongo/packages/paymongo-packages.yml
  title: ''
  type: Packages
  url: packages/paymongo-packages.yml
- group: build
  href: https://artifacts.apis.io/paymongo/packages/paymongo-packages.yml
  title: ''
  type: SDKs
  url: packages/paymongo-packages.yml
- group: agent
  href: https://artifacts.apis.io/paymongo/well-known/paymongo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paymongo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/paymongo/mcp/paymongo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/paymongo-mcp.yml
- group: other
  href: https://artifacts.apis.io/paymongo/overlays/paymongo-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/paymongo-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/paymongo/conformance/paymongo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paymongo-conformance.yml
- group: design
  href: https://artifacts.apis.io/paymongo/errors/paymongo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paymongo-problem-types.yml
- group: build
  href: https://artifacts.apis.io/paymongo/errors/paymongo-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/paymongo-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/paymongo/lifecycle/paymongo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paymongo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/paymongo/conventions/paymongo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paymongo-conventions.yml
- group: start
  href: https://artifacts.apis.io/paymongo/sandbox/paymongo-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/paymongo-sandbox.yml
- group: design
  href: https://artifacts.apis.io/paymongo/data-model/paymongo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paymongo-data-model.yml
- group: design
  href: https://artifacts.apis.io/paymongo/asyncapi/paymongo-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/paymongo-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/paymongo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/paymongo/changelog/paymongo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/paymongo-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/paymongo/terms/paymongo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paymongo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paymongo/privacy/paymongo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paymongo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paymongo/compliance/paymongo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/paymongo-compliance.yml
created: '2026-07-17'
description: PayMongo is a Philippine payments platform that lets businesses accept online payments via cards, GCash, Maya (PayMaya), GrabPay, ShopeePay, QR Ph, BillEase buy-now-pay-later, and direct online banking. Its REST API is built around the Payment Intent / Payment Method workflow with hosted Checkout Sessions, Payment Links, Customers, Refunds, Subscriptions, and signed Webhooks. Amounts are integers in centavos and PHP is the settlement currency; PayMongo is a PCI DSS Level 1 Service Provider.
finops:
- has_sources: true
  method: derived
  name: PayMongo Finops
  primary_unit: transaction
  service_category: ''
  slug: paymongo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/paymongo.png
layout: provider
modified: '2026-07-17'
name: PayMongo
nav: Providers
network: true
overview: 'PayMongo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Checkout Sessions API, Customers API, Payment Intents API, and 7 more. Tagged areas include Payments, Fintech, Philippines, Southeast Asia, and GCash.


  The PayMongo catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  PayMongo''s developer surface includes authentication, documentation, engineering blog, API reference, getting-started guide, pricing, signup flow, and 39 more developer resources.'
plans:
- name: PayMongo Plans Pricing
  plan_count: 31
  slug: paymongo-plans-pricing
- name: PayMongo Price Estimates
  plan_count: 0
  slug: paymongo-price-estimates
random_paper: 34
rate_limits:
- limit_count: 2
  name: PayMongo Rate Limits
  slug: paymongo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: PayMongo API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: paymongo-rules
score:
  band: strong
  composite: 64.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.89
      facet: regulatory
      mean: 19.5
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.55
  coverage:
    artifact_dirs: 41
    catalog_earned: 58.5
    catalog_earned_first_party: 12.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 88.3
    contract_governance: 31.8
    contract_quality: 56.1
    developer_ergonomics: 68.0
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - philippines
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 64.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/paymongo/paymongo-2026-08-07T191645.png
security:
- kind: authentication
  name: PayMongo Authentication
  slug: paymongo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PayMongo Domain Security
  slug: paymongo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PayMongo Vulnerability Disclosure
  slug: paymongo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PayMongo Trust Center
  slug: paymongo-trust-center
  summary_line: PCI DSS Level 1 Service Provider
skill_count: 4
skills:
- name: Accept a card payment with a Payment Intent
  slug: paymongo-accept-card-payment
  url: https://artifacts.apis.io/paymongo/skills/paymongo-accept-card-payment.md
- name: Register and verify webhooks
  slug: paymongo-handle-webhooks
  url: https://artifacts.apis.io/paymongo/skills/paymongo-handle-webhooks.md
- name: Collect payment with a hosted Checkout Session
  slug: paymongo-hosted-checkout
  url: https://artifacts.apis.io/paymongo/skills/paymongo-hosted-checkout.md
- name: Refund a payment
  slug: paymongo-refund-a-payment
  url: https://artifacts.apis.io/paymongo/skills/paymongo-refund-a-payment.md
slug: paymongo
tags:
- Payments
- Fintech
- Philippines
- Southeast Asia
- GCash
- Digital Wallet
- Card Payments
website: https://www.paymongo.com/
---
