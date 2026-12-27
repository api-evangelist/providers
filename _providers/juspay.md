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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Juspay Agentic Access
  operation_count: 8
  slug: juspay-agentic-access
  summary_line: 8 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.juspay.in
  baseurl_source: declared
  description: Create and retrieve customers.
  name: Juspay Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I create a customer record for a returning shopper?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up a customer by id?
  phrasing_ops: 2
  slug: juspay-customers-api
- baseURL: https://api.juspay.in
  baseurl_source: declared
  description: Create orders and read order status.
  name: Juspay Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order for a payment
    question: How do I create an order for a customer's payment?
  - id: getOrderStatus
    intent: Get an order's status
    question: Has a customer's order been charged yet?
  - id: getOrderStatusV4
    intent: Get an encrypted order status
    question: Can I check an order's status with an encrypted payload?
  phrasing_ops: 3
  slug: juspay-orders-api
- baseURL: https://api.juspay.in
  baseurl_source: declared
  description: Refund a charged order.
  name: Juspay Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund a charged order
    question: How do I refund a customer's order that was already charged?
  phrasing_ops: 1
  slug: juspay-refunds-api
- baseURL: https://api.juspay.in
  baseurl_source: declared
  description: Create a payment session for the Hyper Checkout / HyperSDK.
  name: Juspay Session API
  phrasing_intents:
  - id: createSession
    intent: Create a payment session for checkout
    question: How do I start a payment session for a customer's order?
  phrasing_ops: 1
  slug: juspay-session-api
- baseURL: https://api.juspay.in
  baseurl_source: declared
  description: Server-to-server transaction processing against an order.
  name: Juspay Transactions API
  phrasing_intents:
  - id: createTransaction
    intent: Pay an order with a payment method
    question: How do I charge a customer's card or UPI for an order?
  phrasing_ops: 1
  slug: juspay-transactions-api
artifact_total: 18
collections:
- collection_type: open
  name: Juspay Express Checkout Customers API
  slug: open-juspay-customers-api
- collection_type: open
  name: Juspay Express Checkout Customers Orders API
  slug: open-juspay-orders-api
- collection_type: open
  name: Juspay Express Checkout Customers Refunds API
  slug: open-juspay-refunds-api
- collection_type: open
  name: Juspay Express Checkout Customers Session API
  slug: open-juspay-session-api
- collection_type: open
  name: Juspay Express Checkout Customers Transactions API
  slug: open-juspay-transactions-api
- collection_type: open
  name: Juspay Express Checkout API
  slug: open-juspay
common:
- group: other
  href: https://artifacts.apis.io/juspay/capabilities/juspay-capability-edges.yml
  title: Juspay Business Capability Map
  type: CapabilityMap
  url: capabilities/juspay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/juspay/agentic-access/juspay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/juspay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/juspay/security/juspay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juspay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/juspay/authentication/juspay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juspay-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/juspay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/juspay-technologies
- group: company
  title: ''
  type: Website
  url: https://juspay.io/in
- group: docs
  title: ''
  type: Documentation
  url: https://juspay.io/in/docs/api-reference/docs/express-checkout/introduction
- group: commercial
  href: https://artifacts.apis.io/juspay/plans/juspay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juspay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/juspay/rate-limits/juspay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/juspay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/juspay/finops/juspay-finops.yml
  title: ''
  type: FinOps
  url: finops/juspay-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://juspay.io/in/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/agent-distro
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/xyne-spaces
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/neurolink
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/podium-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/kolu
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/olai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/nix-chrome-devtools-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/juspay/dopamine
created: '2026-07-12'
description: Juspay is an Indian payments orchestration and checkout platform that routes transactions across payment gateways, aggregators, UPI, cards, wallets, and netbanking for merchants, banks, and card networks. Its server-to-server Express Checkout / PG REST APIs create and track orders, process transactions, issue refunds, and manage customers, and pair with the HyperSDK / Hyper Checkout drop-in checkout. APIs authenticate with an API key over HTTP Basic plus a merchant ID header, against a sandbox and a production host.
finops:
- has_sources: true
  method: generated
  name: Juspay Finops
  primary_unit: ''
  service_category: Payments and Financial Infrastructure
  slug: juspay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/juspay.png
layout: provider
modified: '2026-07-12'
name: Juspay
nav: Providers
network: true
overview: 'Juspay publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Customers API, Orders API, Refunds API, and 2 more. Tagged areas include Payments, Payment Orchestration, Checkout, India, and UPI.


  The Juspay catalog on APIs.io includes 1 Spectral governance ruleset.


  Juspay''s developer surface includes authentication, documentation, engineering blog, and 18 more developer resources.'
plans:
- name: Juspay Plans Pricing
  plan_count: 3
  slug: juspay-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Juspay Rate Limits
  slug: juspay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Juspay API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: juspay-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.59
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 43.7
    developer_ergonomics: 36.5
    discoverability: 73.2
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 27.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/juspay/juspay-2026-07-25T223337.png
security:
- kind: authentication
  name: Juspay Authentication
  slug: juspay-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Juspay Domain Security
  slug: juspay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juspay
tags:
- Payments
- Payment Orchestration
- Checkout
- India
- UPI
- Cards
- Payment Gateway
- Fintech
- HyperSDK
- Financial Infrastructure
website: https://juspay.io/in
---
