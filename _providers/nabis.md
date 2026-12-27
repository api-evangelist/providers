---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: Information and updating of collections
  name: Nabis Collection API
  phrasing_intents:
  - id: getCollectionById
    intent: Get a collection's details
    question: What does a particular collection contain?
  - id: updateCollection
    intent: Update a collection
    question: How do I rename a collection or change its type?
  - id: addCollection
    intent: Create a collection
    question: How do I create a new collection?
  - id: getCollectionSearch
    intent: Search collections
    question: Which collection matches a given identifier?
  phrasing_ops: 4
  slug: nabis-collection-api
- baseURL: https://api.getnabis.com/platform/v1
  baseurl_source: contract
  description: Inventory CSVs
  name: Nabis Inventory API
  phrasing_intents:
  - id: getInventory
    intent: Download the full inventory as CSV
    question: Can I export the whole inventory as a CSV file?
  - id: InventoryController_getInventories
    intent: List inventory across Canada
    question: How do I page through inventory for Canada?
  - id: InventoryController_getInventory
    intent: Get stock for one SKU in Canada
    question: How many units of a specific SKU are in stock in Canada?
  phrasing_ops: 3
  slug: nabis-inventory-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The Inventory History API from Nabis — 2 operation(s) for inventory history.
  name: Nabis Inventory History API
  phrasing_intents:
  - id: InventoryHistoryController_getInventoryHistoryForSkuBatch
    intent: Get inventory history for a SKU batch
    question: What was the inventory history for a batch of SKUs over time?
  - id: InventoryHistoryController_getInventoryHistoryForSnapshotDate
    intent: Get inventory history for a snapshot date
    question: What inventory history was recorded on a particular snapshot date?
  phrasing_ops: 2
  slug: nabis-inventory-history-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The Invoice API from Nabis — 1 operation(s) for invoice.
  name: Nabis Invoice API
  phrasing_intents:
  - id: InvoiceController_getInvoices
    intent: List invoices
    question: Can I list invoices for one dispensary?
  phrasing_ops: 1
  slug: nabis-invoice-api
- baseURL: https://api.getnabis.com/platform/v1
  baseurl_source: contract
  description: Invoices/Aging Report CSVs
  name: Nabis Invoices API
  phrasing_intents:
  - id: getInvoices
    intent: Download the invoice CSV
    question: Can I download the invoice CSV for my Nabis account?
  phrasing_ops: 1
  slug: nabis-invoices-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The NabisDaysOff API from Nabis — 1 operation(s) for nabisdaysoff.
  name: Nabis Days Off API
  phrasing_intents:
  - id: NabisDaysOffController_getNabisDaysOff
    intent: List Nabis days off
    question: Which days are Nabis days off?
  phrasing_ops: 1
  slug: nabis-nabisdaysoff-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The NY Inventory API from Nabis — 3 operation(s) for ny inventory.
  name: Nabis NY Inventory API
  phrasing_intents:
  - id: NYInventoryController_getNyInventory
    intent: List inventory by page
    question: How many items are in stock across all New York warehouses?
  - id: NYInventoryController_getNyInventoryAggregate
    intent: Get aggregate NY inventory
    question: What are total inventory quantities across all Nabis warehouses in New York?
  - id: NYInventoryController_getNyInventoryByItemCode
    intent: Get NY inventory for one item
    question: How much of a specific item is in stock in New York?
  phrasing_ops: 3
  slug: nabis-ny-inventory-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The NY Invoice API from Nabis — 1 operation(s) for ny invoice.
  name: Nabis NY Invoice API
  phrasing_intents:
  - id: NYInvoiceController_getNyInvoices
    intent: List New York invoices
    question: Can I pull New York invoices from the API yet?
  phrasing_ops: 1
  slug: nabis-ny-invoice-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The NY Order API from Nabis — 2 operation(s) for ny order.
  name: Nabis NY Order API
  phrasing_intents:
  - id: NYOrderController_getNyOrders
    intent: List New York orders
    question: Which orders have been placed in New York?
  - id: NYOrderController_getNyOrder
    intent: Get a New York order
    question: How do I look up one New York order by ID?
  phrasing_ops: 2
  slug: nabis-ny-order-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The NY Retailer API from Nabis — 2 operation(s) for ny retailer.
  name: Nabis NY Retailer API
  phrasing_intents:
  - id: NYRetailerController_getNyRetailers
    intent: List New York retailers
    question: Which retailers are in New York?
  - id: NYRetailerController_getNyRetailer
    intent: Get a New York retailer
    question: How do I look up one New York retailer by ID?
  phrasing_ops: 2
  slug: nabis-ny-retailer-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The NYWarehouse API from Nabis — 1 operation(s) for nywarehouse.
  name: Nabis NY Warehouse API
  phrasing_intents:
  - id: NYWarehouseController_getNyWarehouses
    intent: List New York warehouses
    question: Which New York warehouses are available?
  phrasing_ops: 1
  slug: nabis-nywarehouse-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The Order API from Nabis — 2 operation(s) for order.
  name: Nabis Order API
  phrasing_intents:
  - id: OrderController_getOrders
    intent: List orders
    question: Which orders were created between two dates?
  - id: OrderController_getOrder
    intent: Get an order
    question: Can I look up one order by its Nabis ID?
  phrasing_ops: 2
  slug: nabis-order-api
- baseURL: https://api.getnabis.com/platform/v1
  baseurl_source: contract
  description: Order CSVs
  name: Nabis Orders API
  phrasing_intents:
  - id: getOrders
    intent: Download a CSV of all orders
    question: Can I export every order as a CSV file?
  - id: getDetailedOrders
    intent: Download a paginated CSV of all orders
    question: Can I page through every order in a CSV?
  phrasing_ops: 2
  slug: nabis-orders-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The Retailer API from Nabis — 2 operation(s) for retailer.
  name: Nabis Retailer API
  phrasing_intents:
  - id: RetailerController_getRetailers
    intent: List retailers
    question: Which retailers are on the Nabis marketplace?
  - id: RetailerController_getRetailer
    intent: Get a retailer
    question: How do I look up one retailer by ID?
  phrasing_ops: 2
  slug: nabis-retailer-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: Information about sku details
  name: Nabis Sku API
  phrasing_intents:
  - id: getSkuById
    intent: Look up a SKU by id
    question: How do I fetch a single SKU record by its id?
  phrasing_ops: 1
  slug: nabis-sku-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: Information and updating skubatches
  name: Nabis Skubatch API
  phrasing_intents:
  - id: getSkubatchById
    intent: Get a skubatch
    question: How do I look up a single skubatch by its id?
  - id: putSkubatchById
    intent: Replace a skubatch
    question: How do I update a skubatch's THC and CBD percentages?
  phrasing_ops: 2
  slug: nabis-skubatch-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The Universal Cannabis Labeling API from Nabis — 3 operation(s) for universal cannabis labeling.
  name: Nabis Universal Cannabis Labeling API
  phrasing_intents:
  - id: UniversalCannabisApiController_wellKnown
    intent: Get the cannabis API discovery document
    question: Where is the universal cannabis labeling API discovery document?
  - id: UniversalCannabisApiController_getManifest
    intent: Get child package to QR code mappings for an order
    question: How do I get the QR code URLs for the child packages in a cannabis order?
  - id: UniversalCannabisApiController_getOrder
    intent: Get a cannabis order's details
    question: What are the details of a cannabis order?
  phrasing_ops: 3
  slug: nabis-universal-cannabis-labeling-api
- baseURL: https://platform-api.nabis.pro
  baseurl_source: declared
  description: The Warehouses API from Nabis — 1 operation(s) for warehouses.
  name: Nabis Warehouses API
  phrasing_intents:
  - id: WarehouseController_getWarehouses
    intent: List warehouses
    question: Which warehouses are available in the platform?
  phrasing_ops: 1
  slug: nabis-warehouses-api
artifact_total: 28
collections:
- collection_type: postman
  name: NABIS Platform API v2
  slug: postman-nabis-platform-api-v2
common:
- group: other
  href: https://artifacts.apis.io/nabis/capabilities/nabis-capability-edges.yml
  title: Nabis Business Capability Map
  type: CapabilityMap
  url: capabilities/nabis-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nabis/overlays/nabis-platform-api-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nabis-platform-api-v2-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/nabis/security/nabis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nabis-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nabis.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.nabis.com/v2/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.nabis.com/v2/docs/overview/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developers.nabis.com/v2/docs/category/endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.nabis.com/v2/docs/overview/introduction
- group: auth
  href: https://artifacts.apis.io/nabis/authentication/nabis-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nabis-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://www.nabis.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.nabis.com/newsroom/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.nabis.com/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://www.nabis.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.nabis.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nabis.com/legal/license-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nabis.com/legal/privacy-policy
- group: build
  title: ''
  type: Postman
  url: https://developers.nabis.com/v2/assets/NABIS-Platform-API-v2.postman_collection.json
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nabis.com
- group: operate
  href: https://artifacts.apis.io/nabis/changelog/nabis-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nabis-changelog.yml
- group: design
  href: https://artifacts.apis.io/nabis/lifecycle/nabis-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nabis-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nabis/rate-limits/nabis-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nabis-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nabis/errors/nabis-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nabis-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nabis/conventions/nabis-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nabis-conventions.yml
- group: design
  href: https://artifacts.apis.io/nabis/data-model/nabis-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nabis-data-model.yml
- group: design
  href: https://artifacts.apis.io/nabis/conformance/nabis-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nabis-conformance.yml
- group: build
  href: https://artifacts.apis.io/nabis/packages/nabis-packages.yml
  title: ''
  type: Packages
  url: packages/nabis-packages.yml
- group: commercial
  href: https://artifacts.apis.io/nabis/plans/nabis-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nabis-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nabis/mcp/nabis-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/nabis-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nabis/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nabis/llms/nabis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nabis-llms.txt
- group: build
  href: https://artifacts.apis.io/nabis/examples/nabis-examples.yml
  title: ''
  type: Examples
  url: examples/nabis-examples.yml
- group: commercial
  href: https://artifacts.apis.io/nabis/terms/nabis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nabis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nabis/privacy/nabis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nabis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nabis/eligibility/nabis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nabis-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/nabis/data-license/nabis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nabis-data-license.yml
created: '2026-08-26'
description: Nabis is a licensed cannabis wholesale distributor and B2B marketplace founded in 2018 by Vince C. Ning and Jun S. Lee, operating in California, New York and Nevada. It runs distribution and fulfillment warehouses, an ordering marketplace connecting 400+ cannabis brands to licensed retailers, an analytics layer, and Nabis Capital, an invoice-based financing product, plus Nabis BillPay and Nabis Tracker for retailers. The company reports that 99% of retailers in the three states it serves receive product through Nabis and that it fulfills 3,500+ wholesale orders a week. For developers it publishes the Nabis Platform API — a read-only, API-key-authenticated JSON REST API for brands and retailers covering inventory, inventory history, orders, invoices, retailers, warehouses and the Nabis delivery calendar, with separate California and New York route trees, and an implementation of the Universal Cannabis API labeling standard for order manifests and QR-code regulator events.
finops:
- has_sources: true
  method: derived
  name: Nabis Finops
  primary_unit: ''
  service_category: ''
  slug: nabis-finops
  template: true
image: https://cdn.prod.website-files.com/5c253860fd28a73e98ee5416/639cbabbb5d9b23d53a27b01_nabis_ogimage.jpg
layout: provider
modified: '2026-09-16'
name: Nabis
nav: Providers
network: true
overview: 'Nabis publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Collection API, Inventory API, Inventory History API, and 15 more. Tagged areas include Cannabis, Distribution, Wholesale, Marketplace, and Logistics.


  The Nabis catalog on APIs.io includes 1 Spectral governance ruleset.


  Nabis'' developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, signup flow, and 28 more developer resources.'
plans:
- name: Nabis Plans Pricing
  plan_count: 0
  slug: nabis-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: Nabis Rate Limits
  slug: nabis-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Nabis API Rules
  rule_count: 55
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 8
  slug: nabis-rules
score:
  band: developing
  composite: 52.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.08
  coverage:
    artifact_dirs: 37
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 62.2
    discoverability: 71.4
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.1
  provenance:
    conformance: first-party
    contracts:
      callable: 83.3
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nabis/nabis-2026-09-02T150717.png
security:
- kind: authentication
  name: Nabis Authentication
  slug: nabis-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Nabis Domain Security
  slug: nabis-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: nabis-reconcile-orders-invoices
  slug: nabis-reconcile-orders-invoices
  url: https://artifacts.apis.io/nabis/skills/nabis-reconcile-orders-invoices.md
- name: nabis-sync-inventory
  slug: nabis-sync-inventory
  url: https://artifacts.apis.io/nabis/skills/nabis-sync-inventory.md
- name: nabis-trace-order-manifest
  slug: nabis-trace-order-manifest
  url: https://artifacts.apis.io/nabis/skills/nabis-trace-order-manifest.md
slug: nabis
tags:
- Cannabis
- Distribution
- Wholesale
- Marketplace
- Logistics
- Supply Chain
- Inventory
- Order
- Invoicing
- Retail
- Compliance
- Track and Trace
- California
- New York
website: https://www.nabis.com/
---
