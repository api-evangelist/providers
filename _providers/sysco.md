---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 21.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Sysco Agentic Access
  operation_count: 11
  slug: sysco-agentic-access
  summary_line: 11 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.sysco.com
  baseurl_source: spec
  description: Manage customer account information.
  name: Sysco Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List customer accounts
    question: Which customer accounts exist in my Sysco account?
  - id: getAccount
    intent: Get a customer account
    question: What details are stored for one customer account?
  phrasing_ops: 2
  slug: sysco-accounts-api
- baseURL: https://api.sysco.com
  baseurl_source: spec
  description: Track delivery status and scheduling.
  name: Sysco Deliveries API
  phrasing_intents:
  - id: listDeliveries
    intent: List deliveries with tracking
    question: Which deliveries are scheduled or completed with tracking?
  - id: getDelivery
    intent: Get a delivery's tracking status
    question: What is the current status of a specific delivery?
  phrasing_ops: 2
  slug: sysco-deliveries-api
- baseURL: https://api.sysco.com
  baseurl_source: spec
  description: Create and manage food distribution orders.
  name: Sysco Orders API
  phrasing_intents:
  - id: listOrders
    intent: List my orders
    question: What orders have I placed with Sysco over the last year?
  - id: createOrder
    intent: Place a food distribution order
    question: How do I order products for my restaurant's next delivery?
  - id: getOrder
    intent: Get an order's details
    question: What items are in one of my orders?
  - id: cancelOrder
    intent: Cancel an order
    question: Can I cancel an order that hasn't shipped yet?
  phrasing_ops: 4
  slug: sysco-orders-api
- baseURL: https://api.sysco.com
  baseurl_source: spec
  description: Retrieve product pricing and contract pricing.
  name: Sysco Pricing API
  phrasing_intents:
  - id: listPricing
    intent: Get contract pricing for products
    question: What is my contract price for a product?
  phrasing_ops: 1
  slug: sysco-pricing-api
- baseURL: https://api.sysco.com
  baseurl_source: spec
  description: Browse and search the Sysco product catalog.
  name: Sysco Products API
  phrasing_intents:
  - id: listProducts
    intent: Search the food distribution catalog
    question: What products are in the Sysco catalog for a given category?
  - id: getProduct
    intent: Get a product's details and allergens
    question: What are the allergens and nutrition facts for a specific product?
  phrasing_ops: 2
  slug: sysco-products-api
artifact_total: 34
collections:
- collection_type: open
  name: Sysco Food Distribution Accounts API
  slug: open-sysco-accounts-api
- collection_type: open
  name: Sysco Food Distribution Accounts Deliveries API
  slug: open-sysco-deliveries-api
- collection_type: open
  name: Sysco Food Distribution API
  slug: open-sysco-food-distribution-api
- collection_type: open
  name: Sysco Food Distribution Accounts Orders API
  slug: open-sysco-orders-api
- collection_type: open
  name: Sysco Food Distribution Accounts Pricing API
  slug: open-sysco-pricing-api
- collection_type: open
  name: Sysco Food Distribution Accounts Products API
  slug: open-sysco-products-api
common:
- group: start
  href: https://artifacts.apis.io/sysco/sandbox/sysco-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/sysco-sandbox.yml
- group: start
  title: ''
  type: SignUp
  url: https://studio.apollographql.com/signup?referrer=docs-content
- group: design
  href: https://artifacts.apis.io/sysco/rules/sysco-rules.yml
  title: ''
  type: Spectral
  url: rules/sysco-rules.yml
- group: design
  href: https://artifacts.apis.io/sysco/rules/sysco-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sysco-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sysco/json-ld/sysco-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sysco-context.jsonld
- group: agent
  href: https://artifacts.apis.io/sysco/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sysco/data-model/sysco-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sysco-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sysco/changelog/sysco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sysco-changelog.yml
- group: auth
  href: https://artifacts.apis.io/sysco/security/sysco-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sysco-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/sysco/errors/sysco-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sysco-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sysco/conformance/sysco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sysco-conformance.yml
- group: other
  href: https://artifacts.apis.io/sysco/overlays/sysco-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sysco-accounts-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/sysco/hosts/sysco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sysco-hosts.yml
- group: build
  href: https://artifacts.apis.io/sysco/integrations/sysco-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sysco-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sysco/vendors/sysco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sysco-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sysco.com/Terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sysco.com/Privacy-Policy.html
- group: company
  title: ''
  type: Newsroom
  url: https://www.sysco.com/about/news/sysco-food
- group: start
  title: ''
  type: GettingStarted
  url: https://www.apollographql.com/docs/graphos/platform/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apollographql.com/
- group: commercial
  href: https://artifacts.apis.io/sysco/plans/sysco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sysco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sysco/rate-limits/sysco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sysco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sysco/finops/sysco-finops.yml
  title: ''
  type: FinOps
  url: finops/sysco-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.sysco.com/blog
- group: other
  href: https://artifacts.apis.io/sysco/capabilities/sysco-capability-edges.yml
  title: Sysco Business Capability Map
  type: CapabilityMap
  url: capabilities/sysco-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sysco/agentic-access/sysco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sysco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sysco/security/sysco-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sysco-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sysco/security/sysco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sysco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sysco/authentication/sysco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sysco-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sysco
- group: company
  title: ''
  type: Website
  url: https://www.sysco.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apic-devportal.sysco.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/SyscoCorporation
- group: docs
  title: ''
  type: GraphQL
  url: https://www.apollographql.com/customers/sysco
- group: design
  href: https://artifacts.apis.io/sysco/json-ld/sysco-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/sysco-context.jsonld
- group: design
  href: https://artifacts.apis.io/sysco/vocabulary/sysco-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sysco-vocabulary.yml
coverage:
  checked: '2026-12-11'
  detail: Provider's documentation is gated behind a login‑only developer portal with no public OpenAPI spec.
  evidence:
  - status: 200
    url: https://apic-devportal.sysco.com/
  reason: partner-login
  state: gated
created: '2026-05-03'
description: Sysco is the global leader in selling, marketing, and distributing food products to restaurants, healthcare and educational facilities, lodging establishments, and other foodservice customers. Sysco operates the Sysco Shop ecommerce platform (US, Canada, Bahamas) backed by an Apollo GraphQL supergraph composed of domain subgraphs for ordering, product, pricing, delivery, and accounts. Programmatic access is partner/customer-gated through the login-only APIC Developer Portal and through traditional EDI (X12) trading-partner integration; Sysco does not publish a self-serve public developer API, OpenAPI specification, or open GitHub presence.
examples:
- key_count: 2
  name: Sysco Food Distribution Api Createorder Example
  slug: sysco-food-distribution-api-createOrder-example
- key_count: 2
  name: Sysco Food Distribution Api Listproducts Example
  slug: sysco-food-distribution-api-listProducts-example
finops:
- has_sources: true
  method: generated
  name: Sysco Finops
  primary_unit: ''
  service_category: Foodservice Distribution
  slug: sysco-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sysco.png
json_schemas:
- name: Account
  property_count: 5
  slug: sysco-account
- name: DeliveryList
  property_count: 1
  slug: sysco-delivery-list
- name: Delivery
  property_count: 7
  slug: sysco-delivery
- name: OrderList
  property_count: 2
  slug: sysco-order-list
- name: OrderRequest
  property_count: 3
  slug: sysco-order-request
- name: Order
  property_count: 6
  slug: sysco-order
- name: PricingList
  property_count: 1
  slug: sysco-pricing-list
- name: ProductList
  property_count: 3
  slug: sysco-product-list
- name: Product
  property_count: 12
  slug: sysco-product
json_structures:
- name: Sysco Product Structure
  property_count: 0
  slug: sysco-product-structure
jsonld:
- class_count: 24
  name: Sysco Context
  property_count: 4
  slug: sysco-context
layout: provider
modified: '2026-10-06'
name: Sysco
nav: Providers
network: true
overview: 'Sysco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Accounts API, Deliveries API, Orders API, and 2 more. Tagged areas include Fortune 100, Food Distribution, Food Service, Supply Chain, and Wholesale.


  The Sysco catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sysco''s developer surface includes sandbox, signup flow, changelog, getting-started guide, documentation, engineering blog, authentication, and 29 more developer resources.'
plans:
- name: Sysco Plans Pricing
  plan_count: 1
  slug: sysco-plans-pricing
press:
- date: ''
  title: Incorporating generative AI into your company's technology ...
  url: https://mitsloan.mit.edu/ideas-made-to-matter/incorporating-generative-ai-your-companys-technology-strategy
- date: ''
  title: Sysco LABS' Nexus series spotlights AI-powered ...
  url: https://www.facebook.com/Dailymirroronline/posts/sysco-labs-nexus-series-spotlights-ai-powered-engineering/1090381859785819/
- date: ''
  title: Sysco puts AI at the center of its sales rebound in Q1
  url: https://www.digitalcommerce360.com/2025/10/31/sysco-puts-ai-at-the-center-of-its-sales-rebound-in-q1/
- date: ''
  title: 'The Restaurant Revolution: AI and Robotics'
  url: https://foodie.sysco.com/tips-and-trends/how-artificial-intelligence-and-robotics-are-revolutionizing-the-restaurant-industry/
- date: ''
  title: 2023 ANNUAL REPORT
  url: https://investors.sysco.com/~/media/Files/S/Sysco-IR/documents/annual-reports/Sysco_2023-Annual-Report_Web.pdf
random_paper: 1
rate_limits:
- limit_count: 1
  name: Sysco Rate Limits
  slug: sysco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sysco — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sysco-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Sysco API Rules
  rule_count: 13
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 6
  slug: sysco-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.41
  coverage:
    artifact_dirs: 36
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 31.8
    contract_quality: 65.7
    developer_ergonomics: 62.2
    discoverability: 53.6
    operational_transparency: 33.3
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sysco/sysco-2026-09-02T161646.png
security:
- kind: authentication
  name: Sysco Authentication
  slug: sysco-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sysco Domain Security
  slug: sysco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sysco Vulnerability Disclosure
  slug: sysco-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 1
skills:
- name: sysco-create-order
  slug: sysco-create-order
  url: https://artifacts.apis.io/sysco/skills/sysco-create-order.md
slug: sysco
tags:
- Fortune 100
- Food Distribution
- Food Service
- Supply Chain
- Wholesale
- Food and Beverage
website: https://www.sysco.com
---
