---
access_model:
  confidence: high
  label: Usage-Based
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://www.clerk.io/pricing
  - https://www.clerk.io/free-trial
  - plans/clerk-io-plans-pricing.yml
  trial: true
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Clerk.js is the browser-side JavaScript library for embedding Clerk.io recommendation slots, search, and email opens on a storefront, with Liquid templating support and event tracking.
  name: Clerk.js Client Library
  slug: clerkjs
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Accessories API from Clerk.io — 1 operation(s) for accessories.
  name: Clerk.io Accessories API
  phrasing_intents:
  - id: accessories-get
    intent: Get accessory data for products
    question: How do I fetch accessory details for a list of products?
  - id: accessories-post
    intent: Create accessory data for products
    question: How do I add accessory data to a product?
  - id: accessories-patch
    intent: Update accessory data for products
    question: How do I update accessory details on products?
  - id: accessories-delete
    intent: Delete accessory data for products
    question: How do I remove accessory data from products?
  phrasing_ops: 4
  slug: clerk-io-accessories-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Audiences API from Clerk.io — 3 operation(s) for audiences.
  name: Clerk.io Audiences API
  phrasing_intents:
  - id: audiences-get
    intent: Get audience definitions
    question: What audiences are defined for my store?
  - id: audiences-post
    intent: Create audiences
    question: How do I define new audiences for my store?
  - id: audiences-patch
    intent: Update audiences
    question: Can I edit existing audience definitions?
  - id: audiences-delete
    intent: Delete audiences
    question: How do I remove audiences I no longer need?
  - id: audiencesemails
    intent: List emails in an audience
    question: Which email addresses belong to a given audience?
  - id: audienceslist
    intent: List audience definitions
    question: What audiences have been defined for my store?
  phrasing_ops: 6
  slug: clerk-io-audiences-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Campaigns API from Clerk.io — 2 operation(s) for campaigns.
  name: Clerk.io Campaigns API
  phrasing_intents:
  - id: campaigns-click
    intent: Click a product in a campaign image
    question: How does a customer click through a product from a campaign image?
  - id: campaigns-embed
    intent: Render a campaign image with a product
    question: How do I put a product into a campaign image?
  phrasing_ops: 2
  slug: clerk-io-campaigns-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Merchandising API from Clerk.io — 4 operation(s) for merchandising.
  name: Clerk.io Merchandising API
  phrasing_intents:
  - id: merchandising-get
    intent: Get a store's merchandising campaigns
    question: What merchandising campaigns are set up for my store?
  - id: merchandising-post
    intent: Create merchandising campaigns
    question: How do I add new merchandising campaigns to my store?
  - id: merchandising-patch
    intent: Update merchandising campaigns
    question: How do I change existing merchandising campaigns?
  - id: merchandising-delete
    intent: Delete merchandising campaigns
    question: Can I remove merchandising campaigns by their IDs?
  phrasing_ops: 4
  slug: clerk-io-merchandising-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Privacy API from Clerk.io — 2 operation(s) for privacy.
  name: Clerk.io Privacy API
  phrasing_intents:
  - id: privacy-forget
    intent: Erase a visitor or customer's data
    question: How do I erase all data Clerk has on a visitor?
  - id: privacy-info
    intent: Get a visitor or customer's stored data
    question: What data does Clerk have on a visitor?
  phrasing_ops: 2
  slug: clerk-io-privacy-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Recommendations API from Clerk.io — 25 operation(s) for recommendations.
  name: Clerk.io Recommendations API
  phrasing_intents:
  - id: recommendations-bundle
    intent: Get bundled products for a product (deprecated)
    question: Can I still get bundled products for a product with the older recommendations bundle endpoint?
  - id: recommendationscategorynew
    intent: Get new products in a category
    question: Which products were most recently added to a category?
  - id: recommendations-category-popular
    intent: Get popular products in a category
    question: Which products in a category are most popular right now?
  - id: recommendationscategorypopular_subcategories
    intent: Get popular subcategories of a category
    question: Which subcategories of a category are most popular?
  - id: recommendationscategorytrending
    intent: Get trending products in a category
    question: Which products in a category are growing in popularity fastest?
  - id: recommendations-complementary
    intent: Get products customers buy with a product
    question: What products do customers typically buy with a given product?
  - id: recommendationscurrently_watched
    intent: See what other visitors are currently looking at
    question: Which products are other visitors currently viewing?
  - id: recommendations-customer-complementary
    intent: Get products a customer is likely to buy
    question: What products is a specific customer most likely to buy based on their history?
  phrasing_ops: 25
  slug: clerk-io-recommendations-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Search API from Clerk.io — 6 operation(s) for search.
  name: Clerk.io Search API
  phrasing_intents:
  - id: search-categories
    intent: Search categories by keyword
    question: How do I find the categories that match a keyword?
  - id: search-pages
    intent: Search pages by keyword
    question: How do I search pages by keyword?
  - id: search-popular
    intent: List the most-searched queries
    question: What has been searched most in the last two days?
  - id: search-predictive
    intent: Predict search results as the user types
    question: How do I show product suggestions while the user is typing a search?
  - id: search-search
    intent: Search products with ranking
    question: How do I search products ranked by sales and behaviour?
  - id: search-suggestions
    intent: Suggest search terms as the user types
    question: How do I auto-complete a customer's search query?
  phrasing_ops: 6
  slug: clerk-io-search-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Categories API from Clerk.io — 1 operation(s) for categories.
  name: Clerk.io Categories API
  phrasing_intents:
  - id: categories-get
    intent: Get categories
    question: How do I fetch the details of several categories at once?
  - id: categories-post
    intent: Add or replace categories
    question: How do I add new categories to my store?
  - id: categories-patch
    intent: Patch existing categories
    question: How do I change just some fields of existing categories?
  phrasing_ops: 3
  slug: clerk-io-categories-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Customers API from Clerk.io — 1 operation(s) for customers.
  name: Clerk.io Customers API
  phrasing_intents:
  - id: customers-get
    intent: Look up customers by email
    question: How do I fetch the customer records for a list of email addresses?
  - id: customers-post
    intent: Add or update customers
    question: How do I create new customer profiles or update existing ones in one call?
  - id: customers-patch
    intent: Update existing customers
    question: How do I change attributes on customers that already exist?
  - id: customers-delete
    intent: Delete customers
    question: How do I delete customers by their IDs?
  phrasing_ops: 4
  slug: clerk-io-customers-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Customized Search API from Clerk.io — 1 operation(s) for customized search.
  name: Clerk.io Customized Search API
  phrasing_intents:
  - id: customized-searches-get
    intent: Get customized search rules
    question: How do I fetch the customized search rules for a set of queries?
  - id: customized-searches-post
    intent: Save customized search rules
    question: How do I save a set of customized search rules?
  - id: customized-searches-patch
    intent: Update customized search rules
    question: How do I edit existing customized search rules?
  - id: customized-searches-delete
    intent: Delete customized search rules
    question: How do I remove customized search rules for some queries?
  phrasing_ops: 4
  slug: clerk-io-customized-search-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Log API from Clerk.io — 9 operation(s) for log.
  name: Clerk.io Log API
  phrasing_intents:
  - id: logcartadd
    intent: Add products to a visitor's cart
    question: How do I add products to a visitor's cart through the log API?
  - id: logcartremove
    intent: Remove products from a visitor's cart
    question: How do I remove products from a visitor's cart?
  - id: logcartupdate
    intent: Replace a visitor's cart with new products
    question: How do I set a visitor's cart to a specific list of products?
  - id: logcategory
    intent: Log a category view
    question: How do I record that a visitor viewed a product category?
  - id: log-click
    intent: Log a product click
    question: How do I record that a visitor clicked on a product?
  - id: log-email
    intent: Associate an email with a visitor
    question: How do I link a customer's email to their visitor ID?
  - id: logproduct
    intent: Log a product view by a visitor
    question: Can I track which product a visitor viewed on my site?
  - id: logreturned
    intent: Log a returned product
    question: How do I record that a customer returned an item?
  phrasing_ops: 10
  slug: clerk-io-log-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Orders API from Clerk.io — 2 operation(s) for orders.
  name: Clerk.io Orders API
  phrasing_intents:
  - id: orders-get
    intent: Get order data
    question: How do I fetch the details of several orders by their IDs?
  - id: orders-post
    intent: Add or update orders
    question: How do I push new orders into Clerk.io?
  - id: orders-patch
    intent: Edit existing orders
    question: How do I change attributes of orders that already exist?
  - id: orders-delete
    intent: Delete orders
    question: How do I remove orders from Clerk.io?
  - id: parcels-get
    intent: Get order parcels
    question: How do I get the parcels attached to an order?
  - id: parcels-post
    intent: Create order parcels
    question: How do I create a parcel for an order?
  - id: parcels-patch
    intent: Edit an order parcel
    question: How do I change the tracking status of a parcel?
  - id: parcels-delete
    intent: Delete an order parcel
    question: How do I remove a parcel from an order?
  phrasing_ops: 8
  slug: clerk-io-orders-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Pages API from Clerk.io — 1 operation(s) for pages.
  name: Clerk.io Pages API
  phrasing_intents:
  - id: pages-get
    intent: Get pages
    question: How do I fetch the content of several pages at once?
  - id: pages-post
    intent: Add or update pages
    question: How do I add new pages or update existing ones in one call?
  - id: pages-patch
    intent: Patch existing pages
    question: How do I change attributes of pages that already exist?
  - id: pages-delete
    intent: Delete pages
    question: How do I remove pages from Clerk?
  phrasing_ops: 4
  slug: clerk-io-pages-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Product API from Clerk.io — 4 operation(s) for product.
  name: Clerk.io Product API
  phrasing_intents:
  - id: product-add
    intent: Bulk add or update products
    question: How do I bulk add new products to my store?
  - id: product-attributes
    intent: Get product attributes
    question: What attributes are available for a set of products?
  - id: product-facets
    intent: Get facet groups for products
    question: Which facet groups exist for my products?
  - id: product-remove
    intent: Bulk remove products
    question: How do I remove several products from my store?
  phrasing_ops: 4
  slug: clerk-io-product-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Products API from Clerk.io — 1 operation(s) for products.
  name: Clerk.io Products API
  phrasing_intents:
  - id: products-post
    intent: Add or update products
    question: How do I add new products to Clerk?
  - id: products-patch
    intent: Patch existing products
    question: Can I change just some fields of existing products?
  - id: categories-get-1-1
    intent: Delete products
    question: How do I delete products from a category?
  - id: categories-get-1
    intent: List products in categories
    question: Which products belong to a given category?
  phrasing_ops: 4
  slug: clerk-io-products-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Redirects API from Clerk.io — 1 operation(s) for redirects.
  name: Clerk.io Redirects API
  phrasing_intents:
  - id: redirects-get
    intent: Get URL redirects for a store
    question: What redirects are set up for my store?
  - id: redirects-post
    intent: Set URL redirects for a store
    question: How do I add redirects to my store?
  - id: redirects-patch
    intent: Update URL redirects on a store
    question: How do I change an existing redirect on my store?
  - id: redirects-delete
    intent: Remove URL redirects from a store
    question: Can I delete redirects from my store?
  phrasing_ops: 4
  slug: clerk-io-redirects-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Subscriber API from Clerk.io — 2 operation(s) for subscriber.
  name: Clerk.io Subscriber API
  phrasing_intents:
  - id: subscriberssubscribe
    intent: Subscribe an email to a list
    question: How do I add a new email address to a subscriber list?
  - id: subscribersunsubscribe
    intent: Unsubscribe an email from a list
    question: How do I remove an email address from a subscriber list?
  phrasing_ops: 2
  slug: clerk-io-subscriber-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Synonyms API from Clerk.io — 1 operation(s) for synonyms.
  name: Clerk.io Synonyms API
  phrasing_intents:
  - id: synonyms-get
    intent: Get synonym mappings
    question: What synonyms are configured for my store?
  - id: synonyms-post
    intent: Set synonym mappings
    question: How do I add new synonyms to my store?
  - id: synonyms-patch
    intent: Update synonym mappings
    question: How do I add a single synonym without replacing the rest?
  - id: synonyms-delete
    intent: Delete synonym mappings
    question: Can I remove synonyms from my store?
  phrasing_ops: 4
  slug: clerk-io-synonyms-api
- baseURL: https://api.clerk.io/v2
  baseurl_source: declared
  description: The Token API from Clerk.io — 1 operation(s) for token.
  name: Clerk.io Token API
  phrasing_intents:
  - id: token-verification
    intent: Verify a session token
    question: Is the session token in my cookie still valid?
  phrasing_ops: 1
  slug: clerk-io-token-api
artifact_total: 36
collections:
- collection_type: open
  name: Clerk.io API
  slug: open-clerk-io
common:
- group: other
  href: https://artifacts.apis.io/clerk-io/capabilities/clerk-io-capability-edges.yml
  title: Clerk.io Business Capability Map
  type: CapabilityMap
  url: capabilities/clerk-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/clerk-io/authentication/clerk-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clerk-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clerk-io/security/clerk-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/clerk-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/clerk-io/security/clerk-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clerk-io-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clerkio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/clerk-io
- group: company
  title: ''
  type: Website
  url: https://www.clerk.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.clerk.io/
- group: other
  title: ''
  type: Knowledgebase
  url: https://help.clerk.io/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.clerk.io/
- group: company
  title: ''
  type: Blog
  url: https://www.clerk.io/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.clerk.io/pricing
- group: company
  title: ''
  type: Partners
  url: https://www.clerk.io/partners
- group: build
  title: ''
  type: Integrations
  url: https://www.clerk.io/integrations
- group: auth
  title: ''
  type: Trust Center
  url: https://trust.clerk.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clerk.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clerk.io/privacy
- group: design
  href: https://artifacts.apis.io/clerk-io/json-ld/clerk-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clerk-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/clerk-io/rules/clerk-io-rules.yml
  title: ''
  type: Spectral
  url: rules/clerk-io-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.clerk.io/llms.txt
- group: agent
  href: https://artifacts.apis.io/clerk-io/llms/clerk-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clerk-io-llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.clerk.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.clerk.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.clerk.io/docs/how-the-clerkio-platform-works
- group: operate
  title: ''
  type: Support
  url: https://help.clerk.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.clerk.io/free-trial
- group: start
  title: ''
  type: Login
  url: https://my.clerk.io/
- group: build
  href: https://artifacts.apis.io/clerk-io/packages/clerk-io-packages.yml
  title: ''
  type: Packages
  url: packages/clerk-io-packages.yml
- group: build
  href: https://artifacts.apis.io/clerk-io/packages/clerk-io-packages.yml
  title: ''
  type: SDKs
  url: packages/clerk-io-packages.yml
- group: agent
  href: https://artifacts.apis.io/clerk-io/mcp/clerk-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clerk-io-mcp.yml
- group: build
  href: https://artifacts.apis.io/clerk-io/mcp/clerk-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/clerk-io-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/overlays/clerk-io-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/clerk-io-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/clerk-io/conformance/clerk-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clerk-io-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.clerk.io/
- group: design
  href: https://artifacts.apis.io/clerk-io/errors/clerk-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/clerk-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/lifecycle/clerk-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/clerk-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/conventions/clerk-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clerk-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/data-model/clerk-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clerk-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/clerk-io/components/clerk-io-components.yml
  title: ''
  type: Components
  url: components/clerk-io-components.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/plans/clerk-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clerk-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/clerk-io/rate-limits/clerk-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/clerk-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/finops/clerk-io-finops.yml
  title: ''
  type: FinOps
  url: finops/clerk-io-finops.yml
- group: agent
  href: https://artifacts.apis.io/clerk-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/terms/clerk-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/clerk-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/privacy/clerk-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/clerk-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/compliance/clerk-io-compliance.yml
  title: ''
  type: Attestations
  url: compliance/clerk-io-compliance.yml
- group: other
  href: https://artifacts.apis.io/clerk-io/eligibility/clerk-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/clerk-io-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/clerk-io/data-license/clerk-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/clerk-io-data-license.yml
created: '2025-02-08'
description: Clerk.io is an e-commerce personalization platform that uses artificial intelligence and machine learning to deliver tailored product recommendations, on-site search results, audience-segmented email campaigns, and merchandising controls for online retailers. The platform exposes a REST API for product, category, order, and customer data ingestion, plus client-side JavaScript and Liquid templating for recommendation slots and search experiences.
finops:
- has_sources: true
  method: derived
  name: Clerk.io Finops
  primary_unit: hour
  service_category: ''
  slug: clerk-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/clerk-io.png
jsonld:
- class_count: 0
  name: Clerk Io Context
  property_count: 5
  slug: clerk-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.clerk.io over HTTP.
  name: Clerk.io MCP Server
  slug: clerk-io-docs
modified: '2026-08-13'
name: Clerk.io
nav: Providers
network: true
overview: 'Clerk.io publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Accessories API, Audiences API, Campaigns API, and 17 more. Tagged areas include Artificial Intelligence, Commerce, E-Commerce, Email Marketing, and Personalization.


  The Clerk.io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clerk.io''s developer surface includes authentication, documentation, engineering blog, pricing, API reference, getting-started guide, support, and 41 more developer resources.'
plans:
- name: Clerk.io Plans Pricing
  plan_count: 6
  slug: clerk-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Clerk.io Rate Limits
  slug: clerk-io-rate-limits
rules:
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Clerk.io API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: clerk-io-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.05
  coverage:
    artifact_dirs: 38
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 15.9
    contract_quality: 61.0
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 16.7
  previous_composite: 54.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/clerk-io/clerk-io-2026-06-20T174507.png
security:
- kind: authentication
  name: Clerk.io Authentication
  slug: clerk-io-authentication
  summary_line: apiKey · 3 schemes
- kind: domain-security
  name: Clerk.io Domain Security
  slug: clerk-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Clerk.io Trust Center
  slug: clerk-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
skill_count: 6
skills:
- name: clerk-io-catalog-sync
  slug: clerk-io-catalog-sync
  url: https://artifacts.apis.io/clerk-io/skills/clerk-io-catalog-sync.md
- name: clerk-io-merchandising
  slug: clerk-io-merchandising
  url: https://artifacts.apis.io/clerk-io/skills/clerk-io-merchandising.md
- name: clerk-io-order-and-behaviour-ingest
  slug: clerk-io-order-and-behaviour-ingest
  url: https://artifacts.apis.io/clerk-io/skills/clerk-io-order-and-behaviour-ingest.md
- name: clerk-io-privacy-requests
  slug: clerk-io-privacy-requests
  url: https://artifacts.apis.io/clerk-io/skills/clerk-io-privacy-requests.md
- name: clerk-io-recommendations
  slug: clerk-io-recommendations
  url: https://artifacts.apis.io/clerk-io/skills/clerk-io-recommendations.md
- name: clerk-io-search
  slug: clerk-io-search
  url: https://artifacts.apis.io/clerk-io/skills/clerk-io-search.md
slug: clerk-io
tags:
- Artificial Intelligence
- Commerce
- E-Commerce
- Email Marketing
- Personalization
- Recommendations
- Search
website: https://www.clerk.io/
---
