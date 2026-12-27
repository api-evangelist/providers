---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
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
    dry_run_mode: true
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
    openapi_examples: partial
    operation_distinctiveness: mostly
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 29
  human_in_the_loop: 0
  name: Byrd Agentic Access
  operation_count: 69
  slug: byrd-agentic-access
  summary_line: 69 operations · 29 acting
api_count: 2
apis:
- baseURL: https://api.getbyrd.com
  baseurl_source: declared
  description: The warehouses and B2B templates available to your account, and CSV exports of your shipments, returns and inventory.
  name: Byrd Account API
  phrasing_intents:
  - id: b2bconfigapi_get
    intent: Get a B2B configuration
    question: What does a B2B configuration contain for one of my shipments?
  - id: b2bconfigtemplateapi_get
    intent: List B2B templates
    question: Which B2B templates are enabled for my account?
  - id: returnsexportapi_get
    intent: Export returns as CSV
    question: How do I get a CSV of returned items shipped in a date range?
  - id: shipmentexportapi_get
    intent: Export shipments as CSV
    question: Can I download my shipments as a CSV file?
  - id: inventoryexportapi_get
    intent: Download inventory as CSV
    question: How do I get a CSV of my stock by lot or by warehouse?
  - id: userwarehouselinksapi_get
    intent: List my warehouse links
    question: Which warehouses is my account linked to?
  - id: warehousesapi_get
    intent: List the warehouses I can ship from
    question: Which warehouses can my stock be stored in and shipped from?
  - id: warehouseapi_get
    intent: Get a warehouse
    question: What details are returned for one of my linked warehouses?
  phrasing_ops: 8
  slug: byrd-account-api
- baseURL: https://api.getbyrd.com
  baseurl_source: declared
  description: Log in with your API key to get an access token, refresh it, and read or update your account.
  name: Byrd Authentication API
  phrasing_intents:
  - id: authapiv2_get
    intent: Get my own account details
    question: Which account details does my access token belong to?
  - id: loginapiv2_post
    intent: Log in and get an access token
    question: How do I exchange my API key and secret for a JWT access token?
  - id: refreshtokenapi_post
    intent: Refresh an access token
    question: How do I get a new access token for a user whose token is still valid?
  - id: userapiv2_patch
    intent: Update my byrd account details
    question: Can I change my company name or VAT number on my byrd account?
  phrasing_ops: 4
  slug: byrd-authentication-api
- baseURL: https://api.getbyrd.com
  baseurl_source: declared
  description: Products and bundles, their lots, serial numbers and stock, and the dangerous goods limits that apply to them.
  name: Byrd Catalog API
  phrasing_intents:
  - id: dangerousgoodsunitlimitsapi_get
    intent: List dangerous goods limits for products
    question: What is the maximum quantity of dangerous goods a single product can contain?
  - id: lotlistapi_get
    intent: List lots of products
    question: Which lots do I have for a product, and how much stock is in each?
  - id: lotlistapi_post
    intent: Create a lot for a product
    question: How do I create a batch lot for a product?
  - id: lotdetailapi_get
    intent: Get a lot
    question: What are the expiry date and stock levels of a lot?
  - id: lotdetailapi_patch
    intent: Update a lot
    question: How do I deactivate a lot so it can't be shipped?
  - id: productsapi_get
    intent: List products
    question: Which products are in stock and which are low on stock?
  - id: productsapi_post
    intent: Create a product
    question: How do I create a product that is tracked by lot?
  - id: bundlelistapi_get
    intent: List a bundle's ingredients
    question: What ingredients make up a bundle and how many of each?
  phrasing_ops: 19
  slug: byrd-catalog-api
- baseURL: https://api.getbyrd.com
  baseurl_source: declared
  description: 'Deliveries of your stock to a warehouse: announce them, follow them in, and manage their documents.'
  name: Byrd Inbound API
  phrasing_intents:
  - id: deliveriesapi_get
    intent: List inbound deliveries to a warehouse
    question: Which inbound deliveries have arrived at my warehouse?
  - id: deliveriesapi_post
    intent: Announce an inbound delivery
    question: How do I tell the warehouse what stock to expect before a shipment arrives?
  - id: deliveryapi_get
    intent: Get an inbound delivery
    question: What items and containers are in one inbound delivery?
  - id: deliveryapi_put
    intent: Replace an inbound delivery
    question: Can I replace every item and container on an inbound delivery at once?
  - id: deliveryapi_patch
    intent: Update an inbound delivery
    question: Can I change the expected arrival window of an inbound delivery?
  - id: deliveryapi_delete
    intent: Cancel an inbound delivery
    question: Can I cancel an inbound delivery before the warehouse accepts it?
  - id: deliverylotsapi_get
    intent: List lots received in a delivery
    question: Which lots were received with a particular inbound delivery?
  - id: deliverydocumentsapi_get
    intent: List documents attached to deliveries
    question: What documents are attached to my inbound deliveries?
  phrasing_ops: 13
  slug: byrd-inbound-api
- baseURL: https://api.getbyrd.com
  baseurl_source: declared
  description: 'Orders shipped to your customers: create and release them, follow their units and picks, and handle their returns.'
  name: Byrd Shipments API
  phrasing_intents:
  - id: returnshipmentlistapi_get
    intent: List customer and courier returns
    question: Which customer returns have I received in the last month?
  - id: returnshipmentdetailapi_get
    intent: Get a return and its items
    question: What items did a customer return in a specific return?
  - id: picklistapiv3_get
    intent: List picks for shipment picks
    question: What does each of my shipment picks contain?
  - id: returnshipmentannouncedapiv3_post
    intent: Announce a customer return
    question: How do I start a customer return for items of a shipment?
  - id: returnshipmentdocumentsapiv3_post
    intent: Regenerate a return label
    question: The QR code on my customer return label stopped working, can I get a new one?
  - id: shipmentlistapiv3_get
    intent: List shipments
    question: Which shipments were sent to a particular postal code?
  - id: shipmentlistapiv3_post
    intent: Create a B2C shipment
    question: How do I create a new B2C shipment with its items and destination?
  - id: shipmentlistcountapiv3_get
    intent: Count shipments matching filters
    question: How many shipments match a given set of filters?
  phrasing_ops: 25
  slug: byrd-shipments-api
artifact_total: 34
common:
- group: commercial
  href: https://artifacts.apis.io/byrd/plans/byrd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/byrd-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/byrd/capabilities/byrd-capability-edges.yml
  title: Byrd Business Capability Map
  type: CapabilityMap
  url: capabilities/byrd-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/byrd/agentic-access/byrd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/byrd-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/byrd/rules/byrd-rules.yml
  title: ''
  type: Spectral
  url: rules/byrd-rules.yml
- group: design
  href: https://artifacts.apis.io/byrd/json-ld/byrd-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/byrd-context.jsonld
- group: design
  href: https://artifacts.apis.io/byrd/vocabulary/byrd-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/byrd-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/byrd/data-model/byrd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/byrd-data-model.yml
- group: auth
  href: https://artifacts.apis.io/byrd/security/byrd-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/byrd-trust-center.yml
- group: design
  href: https://artifacts.apis.io/byrd/errors/byrd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/byrd-problem-types.yml
- group: other
  href: https://artifacts.apis.io/byrd/hosts/byrd-hosts.yml
  title: ''
  type: Hosts
  url: hosts/byrd-hosts.yml
- group: other
  href: https://artifacts.apis.io/byrd/vendors/byrd-vendors.yml
  title: ''
  type: Vendors
  url: vendors/byrd-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.getbyrd.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.getbyrd.com/team
- group: operate
  href: https://artifacts.apis.io/byrd/rate-limits/byrd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/byrd-rate-limits.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.getbyrd.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/byrd/security/byrd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byrd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/byrd/security/byrd-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/byrd-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getbyrd.com/en/vulnerability-disclosure-program
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.getbyrd.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.getbyrd.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.getbyrd.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.getbyrd.com/docs/integration-overview
- group: auth
  href: https://artifacts.apis.io/byrd/authentication/byrd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/byrd-authentication.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.getbyrd.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://support.getbyrd.com/knowledge-base
- group: company
  title: ''
  type: Blog
  url: https://blog.getbyrd.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getbyrd.com/preise
- group: start
  title: ''
  type: SignUp
  url: https://www.getbyrd.com/kontakt
- group: start
  title: ''
  type: Login
  url: https://developers.getbyrd.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbyrd.com/agbs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbyrd.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.getbyrd.com/en/security-startpage
- group: company
  title: ''
  type: Website
  url: https://www.getbyrd.com
- group: agent
  href: https://artifacts.apis.io/byrd/llms/byrd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/byrd-llms.txt
- group: agent
  href: https://artifacts.apis.io/byrd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/byrd/privacy/byrd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/byrd-privacy-policy.yml
created: '2026-07-17'
description: byrd is a European e-commerce fulfillment and third-party logistics (3PL) provider operating a network of 25+ fulfillment warehouses across Europe and the UK. It offers multichannel order fulfillment with integrations to the major shop and marketplace platforms (Shopify, Amazon, eBay, WooCommerce, Shopware, PlentyONE, Mirakl and more), inventory and warehouse management, carrier shipping, returns handling, and analytics. byrd exposes a developer REST API (developers.getbyrd.com) for programmatically managing products, deliveries, shipments, and returns, secured with JWT bearer authentication. byrd is a Speedinvest portfolio company.
finops:
- has_sources: true
  method: derived
  name: Byrd Finops
  primary_unit: ''
  service_category: ''
  slug: byrd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/byrd.png
json_schemas:
- name: B2B config detail
  property_count: 2
  slug: byrd-b2-bconfig-detail
- name: B2B config template
  property_count: 9
  slug: byrd-b2-bconfig-template
- name: Delivery create request
  property_count: 57
  slug: byrd-delivery-create-request
- name: Delivery create
  property_count: 57
  slug: byrd-delivery-create
- name: Delivery
  property_count: 56
  slug: byrd-delivery
- name: Delivery with metrics
  property_count: 63
  slug: byrd-delivery-with-metrics
- name: Login response
  property_count: 2
  slug: byrd-login-response
- name: Pagination fields
  property_count: 4
  slug: byrd-pagination-fields
- name: Post login
  property_count: 3
  slug: byrd-post-login
- name: Post refresh token
  property_count: 1
  slug: byrd-post-refresh-token
- name: Product
  property_count: 55
  slug: byrd-product
- name: Shipment
  property_count: 35
  slug: byrd-shipment
- name: User
  property_count: 50
  slug: byrd-user
- name: User update
  property_count: 50
  slug: byrd-user-update
- name: User warehouse link
  property_count: 7
  slug: byrd-user-warehouse-link
- name: Warehouse
  property_count: 11
  slug: byrd-warehouse
jsonld:
- class_count: 120
  name: Byrd Context
  property_count: 450
  slug: byrd-context
layout: provider
modified: '2026-10-06'
name: Byrd
nav: Providers
network: true
overview: 'Byrd publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Authentication API, Catalog API, and 2 more. Tagged areas include Company, E-Commerce, Fulfillment, Logistics, and 3PL.


  The Byrd catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Byrd''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, engineering blog, and 29 more developer resources.'
plans:
- name: Byrd Plans Pricing
  plan_count: 1
  slug: byrd-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Byrd Rate Limits
  slug: byrd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Byrd API Rules
  rule_count: 17
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 3
  slug: byrd-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.4
      facet: regulatory
      mean: 15.1
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.98
  coverage:
    artifact_dirs: 36
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 80.4
    developer_ergonomics: 57.6
    discoverability: 76.8
    operational_transparency: 42.9
  previous_composite: 63.0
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
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/byrd/byrd-2026-07-25T204138.png
security:
- kind: authentication
  name: Byrd Authentication
  slug: byrd-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Byrd Domain Security
  slug: byrd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Byrd Vulnerability Disclosure
  slug: byrd-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Byrd Trust Center
  slug: byrd-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: Create and fulfill an outbound shipment
  slug: byrd-create-and-fulfill-shipment
  url: https://artifacts.apis.io/byrd/skills/byrd-create-and-fulfill-shipment.md
- name: Announce and track a customer return
  slug: byrd-handle-return
  url: https://artifacts.apis.io/byrd/skills/byrd-handle-return.md
- name: Announce an inbound delivery to restock inventory
  slug: byrd-restock-inbound-delivery
  url: https://artifacts.apis.io/byrd/skills/byrd-restock-inbound-delivery.md
slug: byrd
tags:
- Company
- E-Commerce
- Fulfillment
- Logistics
- 3PL
- Shipping
- Warehousing
- Order Management
- Inventory
- Returns
- Supply Chain
website: https://www.getbyrd.com
---
