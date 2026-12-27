---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: Rye Agentic Access
  operation_count: 39
  slug: rye-agentic-access
  summary_line: 39 operations · 19 acting
api_count: 1
apis:
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Betas API from Rye — 1 operation(s) for betas.
  name: Rye Betas API
  phrasing_intents:
  - id: Create
    intent: Start a hosted checkout session
    question: How do I start a hosted checkout form for a product URL?
  phrasing_ops: 1
  slug: rye-betas-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Billing API from Rye — 6 operation(s) for billing.
  name: Rye Billing API
  phrasing_intents:
  - id: GetBalance
    intent: Check the drawdown balance
    question: How much drawdown balance do I have left?
  - id: GetSettings
    intent: Get billing configuration and balance
    question: What is my billing configuration and balance?
  - id: SetupDrawdown
    intent: Set up drawdown billing
    question: How do I set up automatic drawdown billing?
  - id: CreateTopUpInvoice
    intent: Request an on-demand top-up invoice
    question: Can I buy more drawdown credit on demand?
  - id: CancelTopUpInvoice
    intent: Cancel an unpaid top-up invoice
    question: Can I cancel a top-up invoice I requested?
  - id: ListTransactions
    intent: List drawdown balance transactions
    question: What transactions have happened against my drawdown balance?
  phrasing_ops: 6
  slug: rye-billing-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Brands API from Rye — 1 operation(s) for brands.
  name: Rye Brands API
  phrasing_intents:
  - id: GetBrandByDomain
    intent: Look up a brand by domain
    question: How do I find out which marketplace type a website belongs to?
  phrasing_ops: 1
  slug: rye-brands-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Checkout Intents API from Rye — 6 operation(s) for checkout intents.
  name: Rye Checkout Intents API
  phrasing_intents:
  - id: ListCheckoutIntents
    intent: List checkout intents
    question: Which checkout intents have I created?
  - id: CreateCheckoutIntent
    intent: Start a checkout intent for a product
    question: How do I start a checkout for a product URL?
  - id: GetCheckoutIntent
    intent: Get a checkout intent
    question: What is the status of a checkout intent?
  - id: GetCheckoutIntentOrder
    intent: Get the order from a checkout intent
    question: Did my checkout intent produce an order?
  - id: ConfirmCheckoutIntent
    intent: Confirm a checkout intent with payment
    question: How do I confirm a checkout intent with a payment method?
  - id: GetShipments
    intent: List shipments for a checkout intent
    question: Which shipments were made for a checkout intent?
  - id: Purchase
    intent: Buy a product in one step
    question: Can I buy a product by combining create and confirm in one call?
  phrasing_ops: 7
  slug: rye-checkout-intents-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Commissions API from Rye — 2 operation(s) for commissions.
  name: Rye Commissions API
  phrasing_intents:
  - id: GetCommission
    intent: Get a commission
    question: What are the details of one commission?
  - id: ListCommissions
    intent: List commissions
    question: Which commissions have I created?
  phrasing_ops: 2
  slug: rye-commissions-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Events API from Rye — 3 operation(s) for events.
  name: Rye Events API
  phrasing_intents:
  - id: List
    intent: List product events
    question: What events have been fired for my products?
  - id: Get
    intent: Retrieve a product event
    question: How do I look up one product event by ID?
  - id: Trigger
    intent: Trigger a webhook event for testing
    question: How do I test my own webhook handlers without waiting for an upstream update?
  phrasing_ops: 3
  slug: rye-events-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Merchant Connectors API from Rye — 1 operation(s) for merchant connectors.
  name: Rye Merchant Connectors API
  phrasing_intents:
  - id: CreateInstallationLink
    intent: Generate a merchant connector installation link
    question: How do I get a merchant to install a connector like Shopify?
  phrasing_ops: 1
  slug: rye-merchant-connectors-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Orders API from Rye — 3 operation(s) for orders.
  name: Rye Orders API
  phrasing_intents:
  - id: ListOrders
    intent: List my orders
    question: Which orders have I placed?
  - id: GetOrder
    intent: Get an order
    question: What is the status of one order?
  - id: CancelOrder
    intent: Cancel an order
    question: Can I cancel an order I placed?
  phrasing_ops: 3
  slug: rye-orders-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Payment Gateways API from Rye — 1 operation(s) for payment gateways.
  name: Rye Payment Gateways API
  phrasing_intents:
  - id: CreateSession
    intent: Create a payment gateway session for tokenization
    question: How do I get short-lived credentials to tokenize a card with a payment gateway?
  phrasing_ops: 1
  slug: rye-payment-gateways-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Products API from Rye — 4 operation(s) for products.
  name: Rye Products API
  phrasing_intents:
  - id: Lookup
    intent: Look up a product's price and tax
    question: How much will a product cost, including tax, before I send the user to checkout?
  - id: ListSubscriptions
    intent: List product subscription rules
    question: Which product events am I subscribed to?
  - id: Subscribe
    intent: Subscribe to product events
    question: How do I get notified when a product's price or stock changes?
  - id: Unsubscribe
    intent: Unsubscribe from product events
    question: How do I stop getting product event notifications?
  phrasing_ops: 4
  slug: rye-products-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Returns API from Rye — 2 operation(s) for returns.
  name: Rye Returns API
  phrasing_intents:
  - id: RequestReturn
    intent: Request a return on an order
    question: How do I open a return for a customer's completed order?
  - id: GetReturn
    intent: Get a return's status
    question: Has a return I requested been approved yet?
  phrasing_ops: 2
  slug: rye-returns-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Shipments API from Rye — 2 operation(s) for shipments.
  name: Rye Shipments API
  phrasing_intents:
  - id: ListShipments
    intent: List shipments
    question: Which shipments have I created?
  - id: GetShipment
    intent: Get a shipment
    question: What is the tracking and status of one shipment?
  phrasing_ops: 2
  slug: rye-shipments-api
- baseURL: https://api.rye.com/api/v1/
  baseurl_source: declared
  description: The Test Helpers API from Rye — 6 operation(s) for test helpers.
  name: Rye Test Helpers API
  slug: rye-test-helpers-api
artifact_total: 53
asyncapis:
- description: ''
  name: Rye Webhooks
  slug: rye-webhooks
collections:
- collection_type: postman
  name: Universal Checkout Betas API
  slug: postman-rye-betas-api
- collection_type: postman
  name: Universal Checkout Betas Billing API
  slug: postman-rye-billing-api
- collection_type: postman
  name: Universal Checkout Betas Brands API
  slug: postman-rye-brands-api
- collection_type: postman
  name: Universal Checkout Betas Checkout Intents API
  slug: postman-rye-checkout-intents-api
- collection_type: postman
  name: Universal Checkout Betas Commissions API
  slug: postman-rye-commissions-api
- collection_type: postman
  name: Universal Checkout Betas Events API
  slug: postman-rye-events-api
- collection_type: postman
  name: Universal Checkout Betas Merchant Connectors API
  slug: postman-rye-merchant-connectors-api
- collection_type: postman
  name: Universal Checkout Betas Orders API
  slug: postman-rye-orders-api
- collection_type: postman
  name: Universal Checkout Betas Payment Gateways API
  slug: postman-rye-payment-gateways-api
- collection_type: postman
  name: Universal Checkout Betas Products API
  slug: postman-rye-products-api
- collection_type: postman
  name: Universal Checkout Betas Returns API
  slug: postman-rye-returns-api
- collection_type: postman
  name: Universal Checkout Betas Shipments API
  slug: postman-rye-shipments-api
- collection_type: postman
  name: Universal Checkout Betas Test Helpers API
  slug: postman-rye-test-helpers-api
- collection_type: open
  name: Universal Checkout Betas API
  slug: open-rye-betas-api
- collection_type: open
  name: Universal Checkout Betas Billing API
  slug: open-rye-billing-api
- collection_type: open
  name: Universal Checkout Betas Brands API
  slug: open-rye-brands-api
- collection_type: open
  name: Universal Checkout Betas Checkout Intents API
  slug: open-rye-checkout-intents-api
- collection_type: open
  name: Universal Checkout Betas Commissions API
  slug: open-rye-commissions-api
- collection_type: open
  name: Universal Checkout Betas Events API
  slug: open-rye-events-api
- collection_type: open
  name: Universal Checkout Betas Merchant Connectors API
  slug: open-rye-merchant-connectors-api
- collection_type: open
  name: Universal Checkout Betas Orders API
  slug: open-rye-orders-api
- collection_type: open
  name: Universal Checkout Betas Payment Gateways API
  slug: open-rye-payment-gateways-api
- collection_type: open
  name: Universal Checkout Betas Products API
  slug: open-rye-products-api
- collection_type: open
  name: Universal Checkout Betas Returns API
  slug: open-rye-returns-api
- collection_type: open
  name: Universal Checkout Betas Shipments API
  slug: open-rye-shipments-api
- collection_type: open
  name: Universal Checkout Betas Test Helpers API
  slug: open-rye-test-helpers-api
common:
- group: other
  href: https://artifacts.apis.io/rye/capabilities/rye-capability-edges.yml
  title: Rye Business Capability Map
  type: CapabilityMap
  url: capabilities/rye-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/rye/plans/rye-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rye-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.rye.com/
- group: other
  href: https://artifacts.apis.io/rye/overlays/rye-checkout-intents-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/rye-checkout-intents-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/rye/overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rye.com/docs
- group: docs
  title: ''
  type: Documentation
  url: https://rye.com/docs/api-v2/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://rye.com/docs/api-v2-experimental/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://rye.com/docs/api-v2/example-flows/simple-checkout
- group: operate
  title: ''
  type: Support
  url: https://rye.com/docs/api-v2/support
- group: company
  title: ''
  type: Blog
  url: https://rye.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rye-com
- group: commercial
  title: ''
  type: Pricing
  url: https://rye.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://console.rye.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rye.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rye.com/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://app.getpostman.com/run-collection/41015610-24cc0f8a-4b7f-4aa2-9f52-8d7ba30a67b7
- group: operate
  title: ''
  type: StatusPage
  url: https://ryestatus.com
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.rye.com/
- group: auth
  href: https://artifacts.apis.io/rye/authentication/rye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rye-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rye/agentic-access/rye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rye-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/rye/packages/rye-packages.yml
  title: ''
  type: Packages
  url: packages/rye-packages.yml
- group: build
  href: https://artifacts.apis.io/rye/packages/rye-packages.yml
  title: ''
  type: SDKs
  url: packages/rye-packages.yml
- group: agent
  href: https://artifacts.apis.io/rye/mcp/rye-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/rye-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rye/llms/rye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rye-llms.txt
- group: agent
  href: https://artifacts.apis.io/rye/well-known/rye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rye-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rye/well-known/rye-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rye-security.txt
- group: design
  href: https://artifacts.apis.io/rye/conformance/rye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rye-conformance.yml
- group: auth
  href: https://artifacts.apis.io/rye/security/rye-trust-center.yml
  title: ''
  type: Compliance
  url: security/rye-trust-center.yml
- group: design
  href: https://artifacts.apis.io/rye/errors/rye-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rye-problem-types.yml
- group: build
  href: https://artifacts.apis.io/rye/errors/rye-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/rye-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/rye/lifecycle/rye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rye-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://rye.com/docs/api-v2/migrate-from-v1
- group: auth
  href: https://artifacts.apis.io/rye/security/rye-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rye-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://rye.com/docs/api-v2/security
- group: auth
  href: https://artifacts.apis.io/rye/security/rye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rye-domain-security.yml
- group: design
  href: https://artifacts.apis.io/rye/conventions/rye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rye-conventions.yml
- group: operate
  href: https://artifacts.apis.io/rye/rate-limits/rye-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rye-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/rye/changelog/rye-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rye-changelog.yml
- group: design
  href: https://artifacts.apis.io/rye/components/rye-components.yml
  title: ''
  type: Components
  url: components/rye-components.yml
- group: design
  href: https://artifacts.apis.io/rye/data-model/rye-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rye-data-model.yml
- group: start
  href: https://artifacts.apis.io/rye/sandbox/rye-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/rye-sandbox.yml
- group: design
  href: https://artifacts.apis.io/rye/asyncapi/rye-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/rye-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/rye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/rye/terms/rye-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rye-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rye/privacy/rye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rye-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rye/eligibility/rye-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rye-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rye/ai-preferences/rye-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rye-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rye/data-license/rye-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rye-data-license.yml
created: '2026-07-17'
description: Rye is agentic commerce infrastructure - a Universal Checkout API that turns any product URL into a completed order without redirecting the shopper. Developers pass a product URL and buyer details and receive price, tax, shipping and delivery estimates, then confirm with a tokenized payment method (Stripe, Basis Theory, pre-funded drawdown balance, or x402/USDC) to place the order across thousands of merchants including Shopify stores and Amazon. Rye combines AI browser automation with fraud-mitigation and caches successful flows as deterministic workflows, advertising 90%+ order reliability, sub-35s offer resolution, and 99.9% uptime. The platform ships official TypeScript, Python, and Java SDKs, HMAC-signed webhooks, a staging sandbox with test products and simulated shipment/return helpers, Rewards UI React components, and a returns/refunds lifecycle. Rye is an a16z portfolio company.
finops:
- has_sources: true
  method: derived
  name: Rye Finops
  primary_unit: subscription
  service_category: ''
  slug: rye-finops
  template: false
image: https://rye.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Rye
nav: Providers
network: true
overview: 'Rye publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Betas API, Billing API, Brands API, and 10 more. Tagged areas include Company, Commerce, E-Commerce, Checkout, and Payments.


  The Rye catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Rye''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 42 more developer resources.'
plans:
- name: Rye Plans Pricing
  plan_count: 2
  slug: rye-plans-pricing
- name: Rye Price Estimates
  plan_count: 0
  slug: rye-price-estimates
random_paper: 16
rate_limits:
- limit_count: 5
  name: Rye Rate Limits
  slug: rye-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Rye API Rules
  rule_count: 69
  severity_counts:
    error: 62
    hint: 0
    info: 3
    warn: 4
  slug: rye-rules
score:
  band: exemplar
  composite: 66.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.49
      facet: regulatory
      mean: 19.5
      score: 36.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.93
  coverage:
    artifact_dirs: 43
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 18.2
    contract_quality: 60.9
    developer_ergonomics: 76.2
    discoverability: 73.2
    operational_transparency: 85.7
  previous_composite: 66.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rye/rye-2026-08-17T081702.png
security:
- kind: authentication
  name: Rye Authentication
  slug: rye-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Rye Domain Security
  slug: rye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Rye Vulnerability Disclosure
  slug: rye-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Rye Trust Center
  slug: rye-trust-center
  summary_line: PCI DSS Level 1
skill_count: 3
skills:
- name: Buy any product with Rye
  slug: rye-buy-a-product
  url: https://artifacts.apis.io/rye/skills/rye-buy-a-product.md
- name: Return an order and follow it to refund
  slug: rye-return-and-refund
  url: https://artifacts.apis.io/rye/skills/rye-return-and-refund.md
- name: One-shot purchase with Rye
  slug: rye-single-step-purchase
  url: https://artifacts.apis.io/rye/skills/rye-single-step-purchase.md
slug: rye
tags:
- Company
- Commerce
- E-Commerce
- Checkout
- Payments
- Agentic Commerce
- AI Agents
- Universal Checkout
- Shopping
website: https://www.rye.com/
---
