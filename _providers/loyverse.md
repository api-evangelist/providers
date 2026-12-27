---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Loyverse Agentic Access
  operation_count: 32
  slug: loyverse-agentic-access
  summary_line: 32 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Merchandising categories for items.
  name: Loyverse Categories API
  phrasing_intents:
  - id: listCategories
    intent: List product categories
    question: What product categories are set up in my store?
  - id: createOrUpdateCategory
    intent: Create or update a product category
    question: How do I add a new product category?
  - id: getCategory
    intent: Get a product category
    question: What are the details of one product category?
  - id: deleteCategory
    intent: Delete a product category
    question: How do I remove a product category?
  phrasing_ops: 4
  slug: loyverse-categories-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Customer directory and loyalty program.
  name: Loyverse Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: How do I get the loyalty members in my store?
  - id: createOrUpdateCustomer
    intent: Create or update a customer
    question: How do I add a new customer to the loyalty program?
  - id: getCustomer
    intent: Get a customer
    question: What details are stored for one loyalty member?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from the loyalty program?
  phrasing_ops: 4
  slug: loyverse-customers-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Discount definitions applied at the POS.
  name: Loyverse Discounts API
  phrasing_intents:
  - id: listDiscounts
    intent: List discounts
    question: What discounts are set up in my Loyverse account?
  phrasing_ops: 1
  slug: loyverse-discounts-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Employees who operate the POS.
  name: Loyverse Employees API
  phrasing_intents:
  - id: listEmployees
    intent: List employees
    question: Which employees are set up in my Loyverse account?
  - id: createOrUpdateEmployee
    intent: Create or update an employee
    question: How do I add a new employee to a store?
  - id: getEmployee
    intent: Get an employee
    question: What are the details of one employee?
  - id: deleteEmployee
    intent: Delete an employee
    question: How do I remove an employee from my account?
  phrasing_ops: 4
  slug: loyverse-employees-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Stock levels per variant and store.
  name: Loyverse Inventory API
  phrasing_intents:
  - id: getInventoryLevels
    intent: Get stock on hand per variant and store
    question: How many units of each variant do I have in stock across stores?
  - id: updateInventoryLevels
    intent: Set stock counts for variants at stores
    question: How do I adjust the stock count for a variant at a store?
  phrasing_ops: 2
  slug: loyverse-inventory-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Product catalog items, variants, SKUs, and pricing.
  name: Loyverse Items API
  phrasing_intents:
  - id: listItems
    intent: List catalog items
    question: What items are in my store's catalog?
  - id: createOrUpdateItem
    intent: Create or update an item
    question: How do I add a new item to the catalog?
  - id: getItem
    intent: Get an item
    question: What are the details of a specific item?
  - id: deleteItem
    intent: Delete an item
    question: How do I remove an item from the catalog?
  phrasing_ops: 4
  slug: loyverse-items-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Merchant account information.
  name: Loyverse Merchants API
  phrasing_intents:
  - id: listMerchants
    intent: Get my merchant account details
    question: What are the details of my merchant account?
  phrasing_ops: 1
  slug: loyverse-merchants-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Item modifiers and options.
  name: Loyverse Modifiers API
  phrasing_intents:
  - id: listModifiers
    intent: List modifiers
    question: What modifiers are set up in my Loyverse store?
  phrasing_ops: 1
  slug: loyverse-modifiers-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Configured payment types.
  name: Loyverse Payment Types API
  phrasing_intents:
  - id: listPaymentTypes
    intent: List payment types
    question: What payment types are available for my store?
  - id: getPaymentType
    intent: Get a payment type
    question: How do I look up one payment type by its ID?
  phrasing_ops: 2
  slug: loyverse-payment-types-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Registered POS devices per store.
  name: Loyverse POS Devices API
  phrasing_intents:
  - id: listPosDevices
    intent: List point-of-sale devices
    question: Which POS devices are connected to my account?
  phrasing_ops: 1
  slug: loyverse-pos-devices-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Sales receipts with line items, payments, taxes, and refunds.
  name: Loyverse Receipts API
  phrasing_intents:
  - id: listReceipts
    intent: List sales receipts
    question: Which receipts were sold in a store last month?
  - id: createReceipt
    intent: Create a sales receipt
    question: How do I push an external order into Loyverse as a sale?
  - id: getReceipt
    intent: Get a sales receipt
    question: What line items and payments are on a receipt?
  phrasing_ops: 3
  slug: loyverse-receipts-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Cash register shifts.
  name: Loyverse Shifts API
  phrasing_intents:
  - id: listShifts
    intent: List cash drawer shifts
    question: What shifts have been opened on my till?
  phrasing_ops: 1
  slug: loyverse-shifts-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Merchant stores (locations).
  name: Loyverse Stores API
  phrasing_intents:
  - id: listStores
    intent: List stores
    question: Which stores do I have access to?
  - id: getStore
    intent: Get a store
    question: What are the details of one store?
  phrasing_ops: 2
  slug: loyverse-stores-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Suppliers for inventory and purchasing.
  name: Loyverse Suppliers API
  phrasing_intents:
  - id: listSuppliers
    intent: List suppliers
    question: Who are my suppliers?
  phrasing_ops: 1
  slug: loyverse-suppliers-api
- baseURL: https://api.loyverse.com/v1.0
  baseurl_source: declared
  description: Tax definitions applied to items.
  name: Loyverse Taxes API
  phrasing_intents:
  - id: listTaxes
    intent: List taxes
    question: What tax rates are set up in my Loyverse account?
  phrasing_ops: 1
  slug: loyverse-taxes-api
artifact_total: 56
collections:
- collection_type: open
  name: Loyverse Categories API
  slug: open-loyverse-categories-api
- collection_type: open
  name: Loyverse Categories Customers API
  slug: open-loyverse-customers-api
- collection_type: open
  name: Loyverse Categories Discounts API
  slug: open-loyverse-discounts-api
- collection_type: open
  name: Loyverse Categories Employees API
  slug: open-loyverse-employees-api
- collection_type: open
  name: Loyverse Categories Inventory API
  slug: open-loyverse-inventory-api
- collection_type: open
  name: Loyverse Categories Items API
  slug: open-loyverse-items-api
- collection_type: open
  name: Loyverse Categories Merchants API
  slug: open-loyverse-merchants-api
- collection_type: open
  name: Loyverse Categories Modifiers API
  slug: open-loyverse-modifiers-api
- collection_type: open
  name: Loyverse Categories Payment Types API
  slug: open-loyverse-payment-types-api
- collection_type: open
  name: Loyverse Categories POS Devices API
  slug: open-loyverse-pos-devices-api
- collection_type: open
  name: Loyverse Categories Receipts API
  slug: open-loyverse-receipts-api
- collection_type: open
  name: Loyverse Categories Shifts API
  slug: open-loyverse-shifts-api
- collection_type: open
  name: Loyverse Categories Stores API
  slug: open-loyverse-stores-api
- collection_type: open
  name: Loyverse Categories Suppliers API
  slug: open-loyverse-suppliers-api
- collection_type: open
  name: Loyverse Categories Taxes API
  slug: open-loyverse-taxes-api
- collection_type: open
  name: Loyverse API
  slug: open-loyverse
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.loyverse.com/
- group: design
  href: https://artifacts.apis.io/loyverse/rules/loyverse-rules.yml
  title: ''
  type: Spectral
  url: rules/loyverse-rules.yml
- group: design
  href: https://artifacts.apis.io/loyverse/json-ld/loyverse-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/loyverse-context.jsonld
- group: design
  href: https://artifacts.apis.io/loyverse/vocabulary/loyverse-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/loyverse-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/loyverse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loyverse/data-model/loyverse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/loyverse-data-model.yml
- group: design
  href: https://artifacts.apis.io/loyverse/errors/loyverse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loyverse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loyverse/conformance/loyverse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loyverse-conformance.yml
- group: other
  href: https://artifacts.apis.io/loyverse/overlays/loyverse-categories-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/loyverse-categories-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/loyverse/llms/loyverse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loyverse-llms.txt
- group: auth
  href: https://artifacts.apis.io/loyverse/well-known/loyverse-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loyverse-help-security.txt
- group: agent
  href: https://artifacts.apis.io/loyverse/well-known/loyverse-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loyverse-well-known.yml
- group: other
  href: https://artifacts.apis.io/loyverse/hosts/loyverse-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loyverse-hosts.yml
- group: build
  href: https://artifacts.apis.io/loyverse/integrations/loyverse-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/loyverse-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/loyverse/vendors/loyverse-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loyverse-vendors.yml
- group: build
  href: https://artifacts.apis.io/loyverse/packages/loyverse-packages.yml
  title: ''
  type: SDKs
  url: packages/loyverse-packages.yml
- group: build
  href: https://artifacts.apis.io/loyverse/packages/loyverse-packages.yml
  title: ''
  type: Packages
  url: packages/loyverse-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loyverse.com/terms-use
- group: operate
  title: ''
  type: StatusPage
  url: https://loyverse.statuspage.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loyverse.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://loyverse.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://help.loyverse.com/help/start
- group: auth
  href: https://artifacts.apis.io/loyverse/scopes/loyverse-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/loyverse-scopes.yml
- group: auth
  href: https://artifacts.apis.io/loyverse/security/loyverse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loyverse-domain-security.yml
- group: other
  href: https://artifacts.apis.io/loyverse/capabilities/loyverse-capability-edges.yml
  title: Loyverse Business Capability Map
  type: CapabilityMap
  url: capabilities/loyverse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/loyverse/agentic-access/loyverse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loyverse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/loyverse/authentication/loyverse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/loyverse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://loyverse.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.loyverse.com/docs/
- group: start
  title: ''
  type: SignUp
  url: https://developer.loyverse.com
- group: commercial
  href: https://artifacts.apis.io/loyverse/plans/loyverse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loyverse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/loyverse/rate-limits/loyverse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/loyverse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/loyverse/finops/loyverse-finops.yml
  title: ''
  type: FinOps
  url: finops/loyverse-finops.yml
- group: operate
  title: ''
  type: Support
  url: https://help.loyverse.com/help/api-marketplace
- group: operate
  title: ''
  type: Community
  url: https://loyverse.town/clubs/2-loyverse-api/
- group: company
  title: ''
  type: Blog
  url: https://loyverse.com/blog
created: '2026-07-11'
description: Loyverse is a free point of sale (POS) platform for small and independent retail stores, cafes, bars, and restaurants, spanning the Loyverse POS app, Back Office dashboard, Kitchen Display, and Customer Display. The Loyverse API is a documented REST API at https://api.loyverse.com/v1.0 that exposes the same POS data - items and variants, categories, receipts (sales), customers and loyalty, inventory levels, stores, employees, payment types, taxes, discounts, modifiers, suppliers, POS devices, and shifts - so developers can build integrations for accounting, e-commerce order sync, inventory synchronization, loyalty and marketing, e-invoicing compliance, and custom reporting. Authentication is by personal access token (Bearer) or OAuth 2.0 authorization-code flow with scoped permissions, and webhooks push events such as receipts and inventory changes to consumer endpoints.
finops:
- has_sources: true
  method: generated
  name: Loyverse Finops
  primary_unit: ''
  service_category: Point of Sale and Commerce
  slug: loyverse-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loyverse.png
json_schemas:
- name: Category
  property_count: 5
  slug: loyverse-category
- name: Customer
  property_count: 16
  slug: loyverse-customer
- name: CustomersPage
  property_count: 2
  slug: loyverse-customers-page
- name: Employee
  property_count: 8
  slug: loyverse-employee
- name: InventoryLevel
  property_count: 4
  slug: loyverse-inventory-level
- name: InventoryPage
  property_count: 2
  slug: loyverse-inventory-page
- name: Item
  property_count: 14
  slug: loyverse-item
- name: ItemsPage
  property_count: 2
  slug: loyverse-items-page
- name: Receipt
  property_count: 16
  slug: loyverse-receipt
- name: ReceiptsPage
  property_count: 2
  slug: loyverse-receipts-page
- name: Store
  property_count: 11
  slug: loyverse-store
- name: StoresPage
  property_count: 2
  slug: loyverse-stores-page
jsonld:
- class_count: 10
  name: Loyverse Context
  property_count: 62
  slug: loyverse-context
layout: provider
modified: '2026-07-11'
name: Loyverse
nav: Providers
network: true
overview: 'Loyverse publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Categories API, Customers API, Discounts API, and 12 more. Tagged areas include Point-of-Sale, Retail, Inventory, Cafe and Restaurant, and Loyalty.


  The Loyverse catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Loyverse''s developer surface includes pricing, getting-started guide, authentication, documentation, signup flow, support, engineering blog, and 29 more developer resources.'
plans:
- name: Loyverse Plans Pricing
  plan_count: 4
  slug: loyverse-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Loyverse Rate Limits
  slug: loyverse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Loyverse API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: loyverse-rules
scopes:
- name: Loyverse Scopes
  scope_count: 12
  slug: loyverse-scopes
  summary_line: 12 scopes · authorizationCode
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 19.5
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 38.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.77
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 14.8
    developer_ergonomics: 65.7
    discoverability: 83.9
    operational_transparency: 31.0
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/loyverse/loyverse-2026-07-25T225626.png
security:
- kind: authentication
  name: Loyverse Authentication
  slug: loyverse-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Loyverse Domain Security
  slug: loyverse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: loyverse-create-employee
  slug: loyverse-create-employee
  url: https://artifacts.apis.io/loyverse/skills/loyverse-create-employee.md
- name: loyverse-create-or-update-item
  slug: loyverse-create-or-update-item
  url: https://artifacts.apis.io/loyverse/skills/loyverse-create-or-update-item.md
- name: loyverse-inventory-update
  slug: loyverse-inventory-update
  url: https://artifacts.apis.io/loyverse/skills/loyverse-inventory-update.md
- name: loyverse-receipts-create-and-retrieve
  slug: loyverse-receipts-create-and-retrieve
  url: https://artifacts.apis.io/loyverse/skills/loyverse-receipts-create-and-retrieve.md
slug: loyverse
tags:
- Point-of-Sale
- Retail
- Inventory
- Cafe and Restaurant
- Loyalty
- Payments
- Commerce
website: https://loyverse.com
---
