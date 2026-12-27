---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
    agentic_access: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://prod-merchant-service.hoolah.co/merchant
  baseurl_source: declared
  description: The Account Linking API from ShopBack — 4 operation(s) for account linking.
  name: ShopBack Account Linking API
  phrasing_intents:
  - id: get-link-session
    intent: Check a payment link session
    question: Has the user finished linking their payment method through the link session?
  - id: initiate-link-session
    intent: Start a payment link session
    question: How do I start a tokenized payment link session for a user?
  - id: swap-payment-token
    intent: Exchange a consent code for a payment token
    question: How do I turn the auth code from the user's consent into a payment token?
  - id: unlink-payment-token
    intent: Revoke a linked payment token
    question: How do I unlink a user's payment token from my channel?
  phrasing_ops: 4
  slug: shopback-account-linking-api
- baseURL: https://prod-merchant-service.hoolah.co/merchant
  baseurl_source: declared
  description: The Authentication API from ShopBack — 1 operation(s) for authentication.
  name: ShopBack Authentication API
  phrasing_intents:
  - id: login
    intent: Log in to the authentication service
    question: How do I authenticate against the ShopBack payment API?
  phrasing_ops: 1
  slug: shopback-authentication-api
- baseURL: https://prod-merchant-service.hoolah.co/merchant
  baseurl_source: declared
  description: The Notification API from ShopBack — 1 operation(s) for notification.
  name: ShopBack Notification API
  phrasing_intents:
  - id: Notification
    intent: Acknowledge an in-store order status update
    question: How does the POS get notified when a ShopBack order is captured or failed?
  phrasing_ops: 1
  slug: shopback-notification-api
- baseURL: https://prod-merchant-service.hoolah.co/merchant
  baseurl_source: declared
  description: The Orders API from ShopBack — 8 operation(s) for orders.
  name: ShopBack Orders API
  phrasing_intents:
  - id: CancelOrder
    intent: Cancel an in-store order before payment
    question: Can I cancel an in-store order after the customer swiped to pay?
  - id: CreateDynamicQROrder
    intent: Create a dynamic QR order for in-store payments
    question: How do I accept in-store payments with a dynamic QR code?
  - id: GetOrderStatus
    intent: Check an in-store order's status
    question: Has the in-store customer paid for their order yet?
  - id: OrderRefund
    intent: Refund an in-store order
    question: How do I refund an in-store order that was captured?
  - id: ScanConsumerQR
    intent: Accept a consumer-presented QR payment
    question: How do I accept a payment when the customer shows their QR code?
  - id: getOrderInfo
    intent: Get an order's status by UUID
    question: Can I look up an order by its UUID?
  - id: initiateOrder
    intent: Create an order with items and addresses
    question: How do I create an order with a list of items and shipping and billing addresses?
  - id: initiateOrderRefund
    intent: Refund an order
    question: How do I refund an order after the customer returns an item?
  phrasing_ops: 8
  slug: shopback-orders-api
- baseURL: https://prod-merchant-service.hoolah.co/merchant
  baseurl_source: declared
  description: The Pre-Auth API from ShopBack — 6 operation(s) for pre-auth.
  name: ShopBack Pre Auth API
  phrasing_intents:
  - id: capture-pre-auth
    intent: Capture a pre-authorized payment
    question: How do I settle a pre-authorization and create an order?
  - id: create-pre-auth
    intent: Pre-authorize a payment
    question: How do I place a hold on a user's funds before capture?
  - id: get-cashback-balance
    intent: Check a user's cashback balance
    question: How much cashback does a user have available?
  - id: get-pre-auth
    intent: Get a pre-authorization
    question: What is the current status of a pre-authorization?
  - id: immediate-charge
    intent: Charge a user's card in one step
    question: How do I charge a user's card without a pre-authorization hold?
  - id: void-pre-auth
    intent: Void a pre-authorization
    question: How do I release held funds from a pre-authorization?
  phrasing_ops: 6
  slug: shopback-pre-auth-api
artifact_total: 20
asyncapis:
- description: ''
  name: Shopback Payment Notification Webhooks
  slug: shopback-payment-notification-webhooks
collections:
- collection_type: open
  name: Online Payments Account Linking API
  slug: open-shopback-account-linking-api
- collection_type: open
  name: Online Payments Authentication API
  slug: open-shopback-authentication-api
- collection_type: open
  name: In-Store Payments Notification API
  slug: open-shopback-notification-api
- collection_type: open
  name: Shopback Orders API
  slug: open-shopback-orders-api
- collection_type: open
  name: Online Payments Pre Auth API
  slug: open-shopback-pre-auth-api
common:
- group: other
  href: https://artifacts.apis.io/shopback/capabilities/shopback-capability-edges.yml
  title: ShopBack Business Capability Map
  type: CapabilityMap
  url: capabilities/shopback-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/shopback/plans/shopback-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shopback-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shopback/mcp/shopback-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shopback-mcp.yml
- group: other
  href: https://artifacts.apis.io/shopback/overlays/shopback-in-store-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shopback-in-store-payments-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.shopback.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.shopback.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shopback.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shopback.com/reference/initiateorder
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shopback.com/docs/quickstart-api
- group: operate
  title: ''
  type: Support
  url: https://shopback.my.site.com/merchanthelpcenter/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.shopback.sg/hc/en-gb
- group: company
  title: ''
  type: Blog
  url: https://www.shopback.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shopback
- group: commercial
  title: ''
  type: Pricing
  url: https://business.shopback.com/sg/payments
- group: start
  title: ''
  type: SignUp
  url: https://business.shopback.sg/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.shopback.com/hc/en-us/articles/33321351340307-Terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.shopback.com/hc/en-us/articles/33321399347475-ShopBack-Privacy-Policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shopback.com/
- group: build
  title: ''
  type: Postman
  url: https://docs.shopback.com/docs/postman-payload-sample
- group: operate
  href: https://artifacts.apis.io/shopback/changelog/shopback-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shopback-changelog.yml
- group: design
  href: https://artifacts.apis.io/shopback/lifecycle/shopback-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shopback-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/shopback/authentication/shopback-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopback-authentication.yml
- group: design
  href: https://artifacts.apis.io/shopback/conventions/shopback-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopback-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopback/conventions/shopback-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/shopback-conventions.yml
- group: design
  href: https://artifacts.apis.io/shopback/errors/shopback-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shopback-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shopback/conformance/shopback-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shopback-conformance.yml
- group: start
  href: https://artifacts.apis.io/shopback/sandbox/shopback-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/shopback-sandbox.yml
- group: design
  href: https://artifacts.apis.io/shopback/data-model/shopback-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shopback-data-model.yml
- group: design
  href: https://artifacts.apis.io/shopback/components/shopback-components.yml
  title: ''
  type: Components
  url: components/shopback-components.yml
- group: build
  href: https://artifacts.apis.io/shopback/packages/shopback-packages.yml
  title: ''
  type: Packages
  url: packages/shopback-packages.yml
- group: design
  href: https://artifacts.apis.io/shopback/asyncapi/shopback-payment-notification-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shopback-payment-notification-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/shopback/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/shopback/llms/shopback-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopback-llms.txt
- group: agent
  href: https://artifacts.apis.io/shopback/well-known/shopback-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopback-well-known.yml
- group: auth
  href: https://artifacts.apis.io/shopback/security/shopback-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopback-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shopback/terms/shopback-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shopback-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shopback/privacy/shopback-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shopback-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shopback/eligibility/shopback-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shopback-eligibility.yml
created: '2026-08-02'
description: ShopBack is a Singapore-headquartered shopping, rewards and payments platform founded in 2014, operating across 13 markets in Asia-Pacific, Europe and the United States with more than 20 million members and 20,000 merchant partners. Alongside its consumer cashback and discovery app, ShopBack runs a merchant-facing payments business — ShopBack Pay and ShopBack PayLater — and publishes a public developer hub at docs.shopback.com covering two REST APIs. The Online Payments API (v2.0, also called the Online Bespoke API) handles merchant login, order initiation, order status, refunds, and a tokenized-payments surface for account linking, pre-authorization hold/capture/void, immediate charge and cashback-balance lookup. The In-Store Payments API (v1.4) covers merchant-presented and customer-presented QR ordering, order status, refunds, cancellations, and a payment-notification webhook for point-of-sale and customer-facing app checkout. Both are HMAC- or JWT-authenticated over HTTPS/TLS
  1.2+, support an X-ShopBack-Idempotent-Id idempotency header, and ship e-commerce plugins for Shopify, WooCommerce, Magento, PrestaShop, EasyStore and Salesforce Commerce Cloud.
finops:
- has_sources: true
  method: derived
  name: ShopBack Finops
  primary_unit: ''
  service_category: ''
  slug: shopback-finops
  template: true
image: https://corporate.shopback.com/opengraph.jpg
layout: provider
modified: '2026-08-02'
name: ShopBack
nav: Providers
network: true
overview: 'ShopBack publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account Linking API, Authentication API, Notification API, and 2 more. Tagged areas include Company, Payments, Cashback, Rewards, and Loyalty.


  The ShopBack catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ShopBack''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: ShopBack Plans Pricing
  plan_count: 0
  slug: shopback-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ShopBack API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 7
  slug: shopback-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 19.5
      score: 26.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.81
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 61.2
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 49.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shopback/shopback-2026-08-17T081837.png
security:
- kind: authentication
  name: ShopBack Authentication
  slug: shopback-authentication
  summary_line: http/hmac/apiKey · 3 schemes
- kind: domain-security
  name: ShopBack Domain Security
  slug: shopback-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: Accept a ShopBack Pay in-store QR payment
  slug: shopback-instore-qr-payment
  url: https://artifacts.apis.io/shopback/skills/shopback-instore-qr-payment.md
- name: Take a ShopBack Pay online payment
  slug: shopback-online-checkout
  url: https://artifacts.apis.io/shopback/skills/shopback-online-checkout.md
- name: Refund a ShopBack Pay online order
  slug: shopback-online-refund
  url: https://artifacts.apis.io/shopback/skills/shopback-online-refund.md
- name: Link a ShopBack account and charge a returning user
  slug: shopback-tokenized-payments
  url: https://artifacts.apis.io/shopback/skills/shopback-tokenized-payments.md
slug: shopback
tags:
- Company
- Payments
- Cashback
- Rewards
- Loyalty
- E-Commerce
- Buy Now Pay Later
- Point-of-Sale
- Checkout
- Singapore
website: https://www.shopback.com/
---
