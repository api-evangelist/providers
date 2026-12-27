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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Razorpay Agentic Access
  operation_count: 15
  slug: razorpay-agentic-access
  summary_line: 15 operations · 6 acting
api_count: 1
apis:
- description: RESTful API covering orders, payments, refunds, customers, tokens, invoices, payment links, virtual accounts, settlements, transfers, subscriptions, and webhooks. Authentication is HTTP Basic using th
  name: Razorpay Core REST API
  slug: core-api
- description: Subset of the core REST API focused on creating orders, capturing authorized payments, fetching payment details, issuing refunds, and retrieving transfers for split settlements between linked accounts
  name: Razorpay Payments API
  slug: payments-api
- description: Event-driven webhook surface that POSTs JSON payloads to a merchant-configured HTTPS endpoint when subscribed events occur across payments, orders, refunds, subscriptions, invoices, settlements, Smart
  name: Razorpay Webhooks
  slug: webhooks
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: The Orders API from Razorpay — 3 operation(s) for orders.
  name: Razorpay Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order
    question: How do I create an order for a customer?
  - id: listOrders
    intent: List orders
    question: Which orders have been created in my account?
  - id: getOrder
    intent: Get an order
    question: What is the status of one order?
  - id: updateOrder
    intent: Update an order
    question: Can I add notes to an existing order?
  - id: getOrderPayments
    intent: List payments for an order
    question: Which payments have been made against an order?
  phrasing_ops: 5
  slug: razorpay-orders-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: The Payments API from Razorpay — 6 operation(s) for payments.
  name: Razorpay Payments API
  phrasing_intents:
  - id: listPayments
    intent: List payments
    question: Which payments have been captured in the last month?
  - id: getPayment
    intent: Get a payment
    question: What is the status of a specific payment?
  - id: updatePayment
    intent: Add notes to a payment
    question: Can I attach notes to a payment?
  - id: capturePayment
    intent: Capture an authorized payment
    question: How do I capture a payment that was authorized but not yet captured?
  - id: getPaymentCard
    intent: Get the card used for a payment
    question: Which card was used to pay for a payment?
  - id: createRefund
    intent: Refund a captured payment
    question: How do I refund a captured payment?
  - id: listPaymentRefunds
    intent: List refunds for a payment
    question: Which refunds have been issued against a payment?
  phrasing_ops: 7
  slug: razorpay-payments-api
- baseURL: https://api.razorpay.com/v1
  baseurl_source: declared
  description: The Refunds API from Razorpay — 2 operation(s) for refunds.
  name: Razorpay Refunds API
  phrasing_intents:
  - id: listRefunds
    intent: List refunds
    question: Which refunds have been processed on my account?
  - id: getRefund
    intent: Get a refund
    question: What is the status of a specific refund?
  - id: updateRefund
    intent: Add notes to a refund
    question: Can I add notes to a refund?
  phrasing_ops: 3
  slug: razorpay-refunds-api
artifact_total: 21
asyncapis:
- description: AsyncAPI description of Razorpay's webhook surface. Razorpay POSTs JSON event payloads to a merchant-configured webhook URL whenever a subscribed event occurs (payments, orders, refunds, subscriptions
  name: Razorpay Webhooks
  slug: razorpay-webhooks-asyncapi
collections:
- collection_type: open
  name: Razorpay Core REST Orders API
  slug: open-razorpay-orders-api
- collection_type: open
  name: Razorpay Core REST Orders Payments API
  slug: open-razorpay-payments-api
- collection_type: open
  name: Razorpay Core REST Orders Refunds API
  slug: open-razorpay-refunds-api
- collection_type: open
  name: Razorpay Core REST API
  slug: open-razorpay
common:
- group: commercial
  href: https://artifacts.apis.io/razorpay/plans/razorpay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/razorpay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/razorpay/capabilities/razorpay-capability-edges.yml
  title: Razorpay Business Capability Map
  type: CapabilityMap
  url: capabilities/razorpay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/razorpay/a2a/razorpay-a2a.yml
  title: A2A Agent Card
  type: AgentCard
  url: a2a/razorpay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/razorpay/agentic-access/razorpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/razorpay-agentic-access.yml
- group: start
  href: https://artifacts.apis.io/razorpay/sandbox/razorpay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/razorpay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/razorpay/conventions/razorpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/razorpay-conventions.yml
- group: operate
  href: https://artifacts.apis.io/razorpay/changelog/razorpay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/razorpay-changelog.yml
- group: design
  href: https://artifacts.apis.io/razorpay/components/razorpay-components.yml
  title: ''
  type: Components
  url: components/razorpay-components.yml
- group: design
  href: https://artifacts.apis.io/razorpay/data-model/razorpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/razorpay-data-model.yml
- group: build
  href: https://artifacts.apis.io/razorpay/errors/razorpay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/razorpay-decline-codes.yml
- group: auth
  href: https://artifacts.apis.io/razorpay/security/razorpay-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/razorpay-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/razorpay/scopes/razorpay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/razorpay-scopes.yml
- group: auth
  href: https://artifacts.apis.io/razorpay/security/razorpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/razorpay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/razorpay/security/razorpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/razorpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/razorpay/authentication/razorpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/razorpay-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/razorpay
- group: company
  title: ''
  type: Website
  url: https://razorpay.com
- group: docs
  title: ''
  type: Documentation
  url: https://razorpay.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://razorpay.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://razorpay.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://dashboard.razorpay.com/signup
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.razorpay.com
- group: operate
  title: ''
  type: Support
  url: https://razorpay.com/support/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.razorpay.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/razorpay
- group: company
  title: ''
  type: Blog
  url: https://razorpay.com/blog/
- group: other
  href: https://artifacts.apis.io/razorpay/compliance/razorpay-compliance.yml
  title: ''
  type: Attestations
  url: compliance/razorpay-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/razorpay/slashdocs
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/razorpay/razorpay-mcp-server
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/razorpay/ai-playbook
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://razorpay.com/.well-known/agent-skills/index.json
created: '2026-05-11'
description: Razorpay is India's leading full-stack payments and business banking platform, enabling merchants to accept, process, and disburse payments across cards, UPI, netbanking, wallets, EMI, and BNPL through a single integration. Its developer platform exposes a fully RESTful API at https://api.razorpay.com/v1 (with select v2 resources) returning JSON, secured by HTTP Basic authentication using a key_id and key_secret pair. Beyond core payment processing, Razorpay offers payment links, hosted pages, subscriptions, smart routing, refunds, settlements, payouts via RazorpayX, and KYC-driven onboarding.
finops:
- has_sources: true
  method: derived
  name: Razorpay Finops
  primary_unit: transaction
  service_category: ''
  slug: razorpay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-05-30'
name: Razorpay
nav: Providers
network: true
overview: 'Razorpay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Core REST API, Webhooks, Orders API, and 3 more. Tagged areas include Payments, Payment Gateway, Fintech, India, and UPI.


  The Razorpay catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Razorpay''s developer surface includes sandbox, changelog, authentication, documentation, API reference, pricing, signup flow, and 24 more developer resources.'
plans:
- name: Razorpay Plans Pricing
  plan_count: 9
  slug: razorpay-plans-pricing
- name: Razorpay Price Estimates
  plan_count: 0
  slug: razorpay-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Razorpay — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: razorpay-asyncapi-spectral-rules
scopes:
- name: Razorpay Scopes
  scope_count: 5
  slug: razorpay-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 19.5
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.09
  coverage:
    artifact_dirs: 31
    catalog_earned: 50.8
    catalog_earned_first_party: 12.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 11.4
    contract_quality: 56.1
    developer_ergonomics: 52.8
    discoverability: 64.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 52.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/razorpay/razorpay-2026-06-20T192629.png
security:
- kind: authentication
  name: Razorpay Authentication
  slug: razorpay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Razorpay Domain Security
  slug: razorpay-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Razorpay Vulnerability Disclosure
  slug: razorpay-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Razorpay Trust Center
  slug: razorpay-trust-center
  summary_line: PCI DSS, ISO 27001, SOC 2
slug: razorpay
tags:
- Payments
- Payment Gateway
- Fintech
- India
- UPI
- Subscription
- Payouts
- Checkout
- A2A
- Payment Processing
website: https://razorpay.com
---
