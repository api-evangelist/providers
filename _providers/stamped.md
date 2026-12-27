---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: bearer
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Stamped Agentic Access
  operation_count: 26
  slug: stamped-agentic-access
  summary_line: 26 operations · 15 acting
api_count: 2
apis:
- baseURL: https://stamped.io/api/v3/merchant
  baseurl_source: declared
  description: The Customer Actions API from Stamped — 6 operation(s) for customer actions.
  name: Stamped Customer Actions API
  phrasing_intents:
  - id: adjust-points
    intent: Adjust a customer's loyalty points
    question: How do I give a customer extra loyalty points for a review?
  - id: loyalty-adjust-vip-tier
    intent: Change a customer's VIP tier
    question: How do I promote a customer to a higher VIP tier?
  - id: loyalty-custom-activity
    intent: Record a custom loyalty activity
    question: How do I log a custom loyalty activity for a customer?
  - id: loyalty-redeem-reward
    intent: Redeem a loyalty reward for a customer
    question: Can a customer redeem a loyalty reward using points?
  - id: loyalty-trigger-activity
    intent: Trigger a loyalty activity
    question: How do I manually trigger a loyalty activity for a customer?
  - id: loyalty-void-coupon
    intent: Void a customer's coupon
    question: How do I void a customer's coupon?
  phrasing_ops: 6
  slug: stamped-customer-actions-api
- baseURL: https://stamped.io/api/v3/merchant
  baseurl_source: declared
  description: The Customers API from Stamped — 3 operation(s) for customers.
  name: Stamped Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to my shop?
  - id: filterCustomers
    intent: List customers in a shop
    question: Which customers in my shop have a certain number of reviews?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my shop?
  - id: getCustomer
    intent: Get a customer
    question: What are the details of one customer in my shop?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's email or tags?
  - id: lookupCustomer
    intent: Find a customer by email or ID
    question: How do I find a customer by their email address?
  phrasing_ops: 6
  slug: stamped-customers-api
- baseURL: https://stamped.io/api/v3/merchant
  baseurl_source: declared
  description: The Orders API from Stamped — 3 operation(s) for orders.
  name: Stamped Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order for a shop
    question: How do I import an order from my own system into a shop?
  - id: filterOrders
    intent: List a shop's orders
    question: Which orders have been placed in my shop?
  - id: deleteOrder
    intent: Delete an order
    question: Can I delete an order from a shop?
  - id: getOrder
    intent: Get one order
    question: What are the details of a specific order?
  - id: updateOrder
    intent: Update an order's status or totals
    question: Can I change the fulfillment status of an order?
  - id: lookupOrder
    intent: Find an order by custom ID
    question: Can I find an order by my own order ID?
  phrasing_ops: 6
  slug: stamped-orders-api
- baseURL: https://stamped.io/api/v3/merchant
  baseurl_source: declared
  description: The Products API from Stamped — 3 operation(s) for products.
  name: Stamped Products API
  phrasing_intents:
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my shop?
  - id: filterProducts
    intent: List a shop's products
    question: Which products are published in my shop?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my shop?
  - id: getProduct
    intent: Get a product
    question: What are the details of one product in my shop?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's title or vendor?
  - id: lookupProduct
    intent: Look up a product by its platform ID
    question: How do I find a product using its Shopify or BigCommerce ID?
  phrasing_ops: 6
  slug: stamped-products-api
- baseURL: https://stamped.io/api/v3/merchant
  baseurl_source: declared
  description: The Program Reporting API from Stamped — 2 operation(s) for program reporting.
  name: Stamped Program Reporting API
  phrasing_intents:
  - id: loyalty-reports-activities
    intent: List loyalty program activities
    question: What actions have been recorded in my loyalty program?
  - id: loyalty-reports-rewards
    intent: List loyalty program rewards
    question: Which rewards have been issued in my loyalty program?
  phrasing_ops: 2
  slug: stamped-program-reporting-api
artifact_total: 16
collections:
- collection_type: open
  name: Loyalty Operations Customer Actions API
  slug: open-stamped-customer-actions-api
- collection_type: open
  name: Loyalty Operations Customer Actions Customers API
  slug: open-stamped-customers-api
- collection_type: open
  name: Loyalty Operations Customer Actions Orders API
  slug: open-stamped-orders-api
- collection_type: open
  name: Loyalty Operations Customer Actions Products API
  slug: open-stamped-products-api
- collection_type: open
  name: Loyalty Operations Customer Actions Program Reporting API
  slug: open-stamped-program-reporting-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://website.stamped.io/feed/
- group: other
  href: https://artifacts.apis.io/stamped/capabilities/stamped-capability-edges.yml
  title: Stamped Business Capability Map
  type: CapabilityMap
  url: capabilities/stamped-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/stamped/overlays/stamped-loyalty-operations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/stamped-loyalty-operations-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/stamped/security/stamped-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stamped-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stamped.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.stamped.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.stamped.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.stamped.io/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.stamped.io/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://stampedsupport.zendesk.com/hc/en-us
- group: agent
  href: https://artifacts.apis.io/stamped/llms/stamped-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stamped-llms.txt
- group: auth
  href: https://artifacts.apis.io/stamped/authentication/stamped-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stamped-authentication.yml
- group: agent
  href: https://artifacts.apis.io/stamped/agentic-access/stamped-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stamped-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stamped/conventions/stamped-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stamped-conventions.yml
- group: design
  href: https://artifacts.apis.io/stamped/errors/stamped-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stamped-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stamped/data-model/stamped-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stamped-data-model.yml
- group: agent
  href: https://artifacts.apis.io/stamped/mcp/stamped-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/stamped-mcp.yml
- group: design
  href: https://artifacts.apis.io/stamped/conformance/stamped-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stamped-conformance.yml
- group: design
  href: https://artifacts.apis.io/stamped/lifecycle/stamped-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stamped-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/stamped/lifecycle/stamped-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/stamped-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/stamped/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: 'Stamped is a reviews, ratings, and loyalty platform for e-commerce brands on Shopify, BigCommerce, and custom/headless platforms. Its V3 API is organized into three domains: Merchant Data (customers, products, orders), Loyalty Operations (points adjustments, VIP tiers, reward redemption, activities, and program reporting), and Reviews. Authentication is a shop-scoped Private API Key sent in the stamped-api-key header. Surfaced as a portfolio company of GV and enriched by the API Evangelist pipeline from Stamped''s public developer documentation at developers.stamped.io.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stamped.png
layout: provider
modified: '2026-10-06'
name: Stamped
nav: Providers
network: true
overview: 'Stamped publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Customer Actions API, Customers API, Orders API, and 2 more. Tagged areas include Company, Consumer, Reviews, Ratings, and Loyalty.


  The Stamped catalog on APIs.io includes 1 Spectral governance ruleset.


  Stamped''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 16 more developer resources.'
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Stamped API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: stamped-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.06
  coverage:
    artifact_dirs: 24
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 35.1
  provenance:
    agentic_access: derived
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/stamped/stamped-2026-09-02T160728.png
security:
- kind: authentication
  name: Stamped Authentication
  slug: stamped-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stamped Domain Security
  slug: stamped-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Adjust Stamped loyalty points and redeem rewards
  slug: stamped-loyalty-points-and-rewards
  url: https://artifacts.apis.io/stamped/skills/stamped-loyalty-points-and-rewards.md
- name: Sync Stamped merchant records
  slug: stamped-sync-merchant-records
  url: https://artifacts.apis.io/stamped/skills/stamped-sync-merchant-records.md
slug: stamped
tags:
- Company
- Consumer
- Reviews
- Ratings
- Loyalty
- E-Commerce
- Customer Marketing
- Shopify
- Loyalty & Incentives
website: https://stamped.io
---
