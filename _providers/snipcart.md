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
    agent_skills: false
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
    event_surface_described: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Snipcart Agentic Access
  operation_count: 30
  slug: snipcart-agentic-access
  summary_line: 30 operations · 11 acting
api_count: 1
apis:
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: View and manage customer data
  name: Snipcart Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List store customers
    question: Which customers have I registered in my store?
  - id: getCustomer
    intent: Get a customer's profile
    question: What details are stored for one customer?
  - id: listCustomerOrders
    intent: List a customer's orders
    question: What has a particular customer ordered?
  phrasing_ops: 3
  slug: snipcart-customers-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Manage discount codes and promotions
  name: Snipcart Discounts API
  phrasing_intents:
  - id: listDiscounts
    intent: List all store discounts
    question: What discount codes are set up on my store?
  - id: createDiscount
    intent: Create a discount
    question: How do I add a percentage discount for my customers?
  - id: getDiscount
    intent: Get a discount
    question: What amount or rate does a particular discount apply?
  - id: updateDiscount
    intent: Update a discount
    question: Can I change the amount of an existing discount?
  - id: deleteDiscount
    intent: Delete a discount
    question: Can I remove a discount that was already used in a completed order?
  phrasing_ops: 5
  slug: snipcart-discounts-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Manage allowed domains for your store
  name: Snipcart Domains API
  phrasing_intents:
  - id: getDefaultDomain
    intent: Get the default domain
    question: What is my store's default domain?
  - id: updateDefaultDomain
    intent: Change the default domain
    question: How do I point my store at a new domain?
  - id: listAllowedDomains
    intent: List allowed domains
    question: Which domains are allowed for my store?
  - id: addAllowedDomains
    intent: Allow new domains
    question: How do I add a new domain to the allowed list?
  - id: removeAllowedDomains
    intent: Remove allowed domains
    question: How do I stop a domain from being allowed?
  phrasing_ops: 5
  slug: snipcart-domains-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Manage order notifications and emails
  name: Snipcart Notifications API
  phrasing_intents:
  - id: listOrderNotifications
    intent: List notifications sent on an order
    question: What notifications has Snipcart sent to a customer about their order?
  - id: createOrderNotification
    intent: Send a notification to a customer about an order
    question: How do I send a custom message to a customer about their order?
  phrasing_ops: 2
  slug: snipcart-notifications-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Manage orders and order lifecycle
  name: Snipcart Orders API
  phrasing_intents:
  - id: listOrders
    intent: List completed orders
    question: Which orders have been completed in my store?
  - id: getOrder
    intent: Get an order
    question: What items, taxes and promo codes were on a specific order?
  - id: updateOrder
    intent: Update an order's status or tracking
    question: Can I mark an order as shipped and set its tracking number?
  - id: getOrderDigitalGoods
    intent: List digital goods on an order
    question: Which digital downloads are attached to an order?
  phrasing_ops: 4
  slug: snipcart-orders-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Manage product catalog and inventory
  name: Snipcart Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: Which products have been added to my store recently?
  - id: fetchProduct
    intent: Import products from a web page
    question: How do I import products from a URL into my store?
  - id: getProduct
    intent: Get a product
    question: What are the details of a specific product?
  - id: updateProduct
    intent: Update a product's stock and settings
    question: How do I update a product's stock level?
  - id: archiveProduct
    intent: Archive a product
    question: How do I hide a product from listings?
  phrasing_ops: 5
  slug: snipcart-products-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Manage order refunds
  name: Snipcart Refunds API
  phrasing_intents:
  - id: listOrderRefunds
    intent: List refunds on an order
    question: Which refunds have been issued against a particular order?
  - id: createRefund
    intent: Refund part of an order
    question: How do I issue a partial refund on an order?
  - id: getRefund
    intent: Get one refund on an order
    question: What are the details of a single refund on an order?
  phrasing_ops: 3
  slug: snipcart-refunds-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: View and track abandoned shopping carts
  name: Snipcart Abandoned Carts API
  phrasing_intents:
  - id: listAbandonedCarts
    intent: List abandoned carts
    question: Which shoppers left items in their cart without paying?
  - id: getAbandonedCart
    intent: Get an abandoned cart
    question: Can I retrieve a shopper's abandoned cart by its token?
  phrasing_ops: 2
  slug: snipcart-abandoned-carts-api
- baseURL: https://app.snipcart.com/api
  baseurl_source: declared
  description: Retrieve user session information
  name: Snipcart User Sessions API
  phrasing_intents:
  - id: getUserSession
    intent: Get a user session and its user
    question: How do I look up a user session and see which user it belongs to?
  phrasing_ops: 1
  slug: snipcart-user-sessions-api
artifact_total: 26
collections:
- collection_type: open
  name: Snipcart REST AbandonedCarts API
  slug: open-snipcart-abandonedcarts-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Customers API
  slug: open-snipcart-customers-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Discounts API
  slug: open-snipcart-discounts-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Domains API
  slug: open-snipcart-domains-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Notifications API
  slug: open-snipcart-notifications-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Orders API
  slug: open-snipcart-orders-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Products API
  slug: open-snipcart-products-api
- collection_type: open
  name: Snipcart REST AbandonedCarts Refunds API
  slug: open-snipcart-refunds-api
- collection_type: open
  name: Snipcart REST AbandonedCarts UserSessions API
  slug: open-snipcart-usersessions-api
common:
- group: other
  href: https://artifacts.apis.io/snipcart/capabilities/snipcart-capability-edges.yml
  title: Snipcart Business Capability Map
  type: CapabilityMap
  url: capabilities/snipcart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/snipcart/agentic-access/snipcart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snipcart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/snipcart/security/snipcart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snipcart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/snipcart/authentication/snipcart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/snipcart-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://snipcart.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.snipcart.com/v3/api-reference/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/snipcart
- group: company
  title: ''
  type: LinkedIn
  url: https://ca.linkedin.com/company/snipcart
- group: company
  title: ''
  type: Blog
  url: https://snipcart.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://snipcart.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.snipcart.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/snipcart
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.snipcart.com/v3/release-notes
- group: design
  title: ''
  type: Webhooks
  url: https://docs.snipcart.com/v3/webhooks/introduction
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/snipcart/refs/heads/main/plans/snipcart-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/snipcart/refs/heads/main/rate-limits/snipcart-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/snipcart/refs/heads/main/finops/snipcart-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://snipcart.com/blog/rss
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/snipcart/refs/heads/main/vocabulary/snipcart-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/snipcart/refs/heads/main/json-ld/snipcart-context.jsonld
created: '2026-06-12'
description: Snipcart is a developer-first shopping cart platform that enables merchants to add fully functional e-commerce to any website by embedding a JavaScript snippet. It provides a REST API accessible at https://app.snipcart.com/api for managing orders, customers, products, discounts, notifications, abandoned carts, and custom shipping methods. Authentication uses HTTP Basic Auth with a secret API key generated from the merchant dashboard, and the platform supports webhooks for real-time event notifications on orders, subscriptions, shipping, and taxes. Snipcart is stack-agnostic and integrates with static site generators, headless CMSs, and modern JavaScript frameworks.
finops:
- has_sources: false
  method: generated
  name: Snipcart Finops
  primary_unit: ''
  service_category: ''
  slug: snipcart-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/snipcart.png
jsonld:
- class_count: 47
  name: Snipcart Context
  property_count: 6
  slug: snipcart-context
layout: provider
modified: '2026-06-12'
name: Snipcart
nav: Providers
network: true
overview: 'Snipcart publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Customers API, Discounts API, Domains API, and 6 more. Tagged areas include E-Commerce, Shopping Cart, Order, Product, and Payments.


  The Snipcart catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Snipcart''s developer surface includes authentication, documentation, engineering blog, pricing, release notes, and 15 more developer resources.'
plans:
- name: Snipcart Plans Pricing
  plan_count: 3
  slug: snipcart-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 2
  name: Snipcart Rate Limits
  slug: snipcart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Snipcart API Rules
  rule_count: 63
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 3
  slug: snipcart-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.81
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.5
    catalog_earned_first_party: 0.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 56.8
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 50.0
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/snipcart/snipcart-2026-06-20T194105.png
security:
- kind: authentication
  name: Snipcart Authentication
  slug: snipcart-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Snipcart Domain Security
  slug: snipcart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: snipcart
tags:
- E-Commerce
- Shopping Cart
- Order
- Product
- Payments
- Webhook
- Headless Commerce
- JAMstack
website: https://snipcart.com
---
