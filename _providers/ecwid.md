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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Ecwid by Lightspeed Agentic Access
  operation_count: 23
  slug: ecwid-agentic-access
  summary_line: 23 operations · 13 acting
api_count: 1
apis:
- description: JSON REST API for managing Ecwid store data including products, categories, orders, customers, discount coupons, payment and shipping methods, application data, and storefront settings. Requests are m
  name: Ecwid REST API
  slug: rest-api
- baseURL: https://app.ecwid.com/api/v3
  baseurl_source: declared
  description: The Categories API from Ecwid by Lightspeed — 2 operation(s) for categories.
  name: Ecwid by Lightspeed Categories API
  phrasing_intents:
  - id: searchCategories
    intent: Search store categories
    question: Which categories are in my store?
  - id: createCategory
    intent: Create a category
    question: How do I add a new category to my store?
  - id: getCategory
    intent: Get a category
    question: What are the details of one category?
  - id: updateCategory
    intent: Update a category
    question: How do I rename a category?
  - id: deleteCategory
    intent: Delete a category
    question: How do I remove a category from my store?
  phrasing_ops: 5
  slug: ecwid-categories-api
- baseURL: https://app.ecwid.com/api/v3
  baseurl_source: declared
  description: The Customers API from Ecwid by Lightspeed — 2 operation(s) for customers.
  name: Ecwid by Lightspeed Customers API
  phrasing_intents:
  - id: searchCustomers
    intent: Search customers
    question: How do I find a customer by email or name?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up one customer's profile?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change an existing customer's email or addresses?
  phrasing_ops: 4
  slug: ecwid-customers-api
- baseURL: https://app.ecwid.com/api/v3
  baseurl_source: declared
  description: The Discount Coupons API from Ecwid by Lightspeed — 1 operation(s) for discount coupons.
  name: Ecwid by Lightspeed Discount Coupons API
  phrasing_intents:
  - id: searchCoupons
    intent: Search discount coupons
    question: Which discount coupons are set up on my Ecwid store?
  - id: createCoupon
    intent: Create a discount coupon
    question: How do I create a new coupon to give customers a discount?
  phrasing_ops: 2
  slug: ecwid-discount-coupons-api
- baseURL: https://app.ecwid.com/api/v3
  baseurl_source: declared
  description: The Orders API from Ecwid by Lightspeed — 2 operation(s) for orders.
  name: Ecwid by Lightspeed Orders API
  phrasing_intents:
  - id: searchOrders
    intent: Search orders
    question: Which orders match a keyword?
  - id: createOrder
    intent: Create an order
    question: How do I create a new order for a customer?
  - id: getOrder
    intent: Get an order
    question: What are the details of one order?
  - id: updateOrder
    intent: Update an order
    question: How do I change the payment status of an order?
  - id: deleteOrder
    intent: Delete an order
    question: Can I delete an order I created by mistake?
  phrasing_ops: 5
  slug: ecwid-orders-api
- baseURL: https://app.ecwid.com/api/v3
  baseurl_source: declared
  description: The Products API from Ecwid by Lightspeed — 2 operation(s) for products.
  name: Ecwid by Lightspeed Products API
  phrasing_intents:
  - id: searchProducts
    intent: Search products
    question: How do I find products by keyword?
  - id: createProduct
    intent: Add a product
    question: How do I add a new product to my store?
  - id: getProduct
    intent: Get a product
    question: How do I look up one product by ID?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's price or quantity?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my store?
  phrasing_ops: 5
  slug: ecwid-products-api
- baseURL: https://app.ecwid.com/api/v3
  baseurl_source: declared
  description: The Profile API from Ecwid by Lightspeed — 1 operation(s) for profile.
  name: Ecwid by Lightspeed Profile API
  phrasing_intents:
  - id: getStoreProfile
    intent: Get the store profile
    question: What are my store's general settings and currency?
  - id: updateStoreProfile
    intent: Update the store profile
    question: How do I change my store's currency or timezone?
  phrasing_ops: 2
  slug: ecwid-profile-api
artifact_total: 34
collections:
- collection_type: open
  name: Ecwid REST Categories API
  slug: open-ecwid-categories-api
- collection_type: open
  name: Ecwid REST Categories Customers API
  slug: open-ecwid-customers-api
- collection_type: open
  name: Ecwid REST Categories Discount Coupons API
  slug: open-ecwid-discount-coupons-api
- collection_type: open
  name: Ecwid REST Categories Orders API
  slug: open-ecwid-orders-api
- collection_type: open
  name: Ecwid REST Categories Products API
  slug: open-ecwid-products-api
- collection_type: open
  name: Ecwid REST Categories Profile API
  slug: open-ecwid-profile-api
- collection_type: open
  name: Ecwid REST API
  slug: open-ecwid
common:
- group: commercial
  href: https://artifacts.apis.io/ecwid/finops/ecwid-finops.yml
  title: ''
  type: FinOps
  url: finops/ecwid-finops.yml
- group: design
  href: https://artifacts.apis.io/ecwid/rules/ecwid-rules.yml
  title: ''
  type: Spectral
  url: rules/ecwid-rules.yml
- group: design
  href: https://artifacts.apis.io/ecwid/json-ld/ecwid-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ecwid-context.jsonld
- group: design
  href: https://artifacts.apis.io/ecwid/vocabulary/ecwid-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ecwid-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ecwid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ecwid/data-model/ecwid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ecwid-data-model.yml
- group: build
  href: https://artifacts.apis.io/ecwid/cli/ecwid-cli.yml
  title: ''
  type: CLI
  url: cli/ecwid-cli.yml
- group: operate
  href: https://artifacts.apis.io/ecwid/changelog/ecwid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ecwid-changelog.yml
- group: design
  href: https://artifacts.apis.io/ecwid/conformance/ecwid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ecwid-conformance.yml
- group: other
  href: https://artifacts.apis.io/ecwid/overlays/ecwid-categories-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ecwid-categories-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ecwid/llms/ecwid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ecwid-llms.txt
- group: agent
  href: https://artifacts.apis.io/ecwid/well-known/ecwid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ecwid-well-known.yml
- group: other
  href: https://artifacts.apis.io/ecwid/hosts/ecwid-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ecwid-hosts.yml
- group: build
  href: https://artifacts.apis.io/ecwid/integrations/ecwid-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ecwid-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ecwid/vendors/ecwid-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ecwid-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.ecwid.com
- group: auth
  title: ''
  type: Security
  url: https://www.ecwid.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.ecwid.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ecwid.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ecwid.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ecwid.com/site-themes/develop-site-themes/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.ecwid.com\
- group: commercial
  href: https://artifacts.apis.io/ecwid/plans/ecwid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ecwid-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ecwid/capabilities/ecwid-capability-edges.yml
  title: Ecwid by Lightspeed Business Capability Map
  type: X-CapabilityMap
  url: capabilities/ecwid-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ecwid/agentic-access/ecwid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ecwid-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ecwid/security/ecwid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ecwid-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ecwid/authentication/ecwid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ecwid-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ecwid
- group: company
  title: ''
  type: Website
  url: https://www.ecwid.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ecwid.com
- group: docs
  title: ''
  type: API Documentation
  url: https://api-docs.ecwid.com/reference/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ecwid.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://my.ecwid.com/cp/?source=signup
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ecwid.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ecwid
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.ecwid.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.ecwid.com/blog/feed
created: '2026-05-11'
description: Ecwid by Lightspeed is a multi-channel e-commerce platform that lets merchants launch a storefront and sell across websites, social media (Instagram, TikTok, Facebook, Pinterest, Snapchat), online marketplaces, and in-person via point-of-sale. The platform handles centralized inventory and order management, automated marketing, payments, shipping, tax, and domain management. The Ecwid REST API exposes products, categories, orders, customers, payment and shipping methods, and storefront settings using OAuth 2.0 authentication with public (read-only) or private access tokens.
finops:
- has_sources: true
  method: derived
  name: Ecwid by Lightspeed Finops
  primary_unit: subscription
  service_category: ''
  slug: ecwid-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ecwid.png
json_schemas:
- name: CategoriesPage
  property_count: 3
  slug: ecwid-categories-page
- name: Category
  property_count: 5
  slug: ecwid-category
- name: Customer
  property_count: 4
  slug: ecwid-customer
- name: CustomersPage
  property_count: 3
  slug: ecwid-customers-page
- name: DiscountCoupon
  property_count: 5
  slug: ecwid-discount-coupon
- name: Order
  property_count: 7
  slug: ecwid-order
- name: OrdersPage
  property_count: 3
  slug: ecwid-orders-page
- name: Product
  property_count: 9
  slug: ecwid-product
- name: ProductsPage
  property_count: 5
  slug: ecwid-products-page
- name: StoreProfile
  property_count: 5
  slug: ecwid-store-profile
jsonld:
- class_count: 10
  name: Ecwid Context
  property_count: 32
  slug: ecwid-context
layout: provider
modified: '2026-05-11'
name: Ecwid by Lightspeed
nav: Providers
network: true
overview: 'Ecwid by Lightspeed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Categories API, Customers API, Discount Coupons API, and 4 more. Tagged areas include E-Commerce, Online Store, Storefront, Retail, and Point-of-Sale.


  The Ecwid by Lightspeed catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ecwid by Lightspeed''s developer surface includes CLI, changelog, support, API reference, getting-started guide, authentication, documentation, and 30 more developer resources.'
plans:
- name: Ecwid by Lightspeed Plans Pricing
  plan_count: 4
  slug: ecwid-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ecwid by Lightspeed API Rules
  rule_count: 56
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 2
  slug: ecwid-rules
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.44
      facet: regulatory
      mean: 15.1
      score: 18.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.7
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ecwid/ecwid-2026-06-20T180440.png
security:
- kind: authentication
  name: Ecwid by Lightspeed Authentication
  slug: ecwid-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ecwid by Lightspeed Domain Security
  slug: ecwid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: ecwid-create-and-get-product
  slug: ecwid-create-and-get-product
  url: https://artifacts.apis.io/ecwid/skills/ecwid-create-and-get-product.md
- name: ecwid-create-category
  slug: ecwid-create-category
  url: https://artifacts.apis.io/ecwid/skills/ecwid-create-category.md
- name: ecwid-discount-coupons-search-and-create
  slug: ecwid-discount-coupons-search-and-create
  url: https://artifacts.apis.io/ecwid/skills/ecwid-discount-coupons-search-and-create.md
slug: ecwid
tags:
- E-Commerce
- Online Store
- Storefront
- Retail
- Point-of-Sale
- Multi-Channel Commerce
website: https://www.ecwid.com
---
