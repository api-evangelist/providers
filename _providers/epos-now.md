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
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Epos Now Agentic Access
  operation_count: 25
  slug: epos-now-agentic-access
  summary_line: 25 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.eposnowhq.com/api/V2
  baseurl_source: declared
  description: Categories that group products for the till and reporting.
  name: Epos Now Categories API
  phrasing_intents:
  - id: listCategories
    intent: List product categories
    question: What product categories are set up in my EposNow account?
  - id: createCategory
    intent: Create a product category
    question: How do I add a new category for my products?
  - id: getCategory
    intent: Get a product category
    question: What parent and name does one category have?
  - id: updateCategory
    intent: Update a product category
    question: Can I rename an existing category?
  - id: deleteCategory
    intent: Delete a product category
    question: How do I remove a category I no longer sell?
  phrasing_ops: 5
  slug: epos-now-categories-api
- baseURL: https://api.eposnowhq.com/api/V2
  baseurl_source: declared
  description: Customer records for loyalty, accounts, and CRM.
  name: Epos Now Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: How do I get the customer list from EposNow?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to EposNow?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up one customer by ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change an existing customer's email address?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from EposNow?
  phrasing_ops: 5
  slug: epos-now-customers-api
- baseURL: https://api.eposnowhq.com/api/V2
  baseurl_source: declared
  description: Registered tills and API devices on the account.
  name: Epos Now Devices API
  phrasing_intents:
  - id: listDevices
    intent: List tills and API devices
    question: Which tills and API devices are registered on my account?
  - id: getDevice
    intent: Get a device
    question: What is the status of a specific device?
  phrasing_ops: 2
  slug: epos-now-devices-api
- baseURL: https://api.eposnowhq.com/api/V2
  baseurl_source: declared
  description: The product catalog sold at the point of sale.
  name: Epos Now Products API
  phrasing_intents:
  - id: listProducts
    intent: List products in the catalog
    question: What products are in my EposNow catalog?
  - id: createProduct
    intent: Add a product to the catalog
    question: How do I add a new product to the catalog with a sale price and barcode?
  - id: getProduct
    intent: Get a product by ID
    question: What are the details of one product in the catalog?
  - id: updateProduct
    intent: Update a product
    question: How do I change the sale price of an existing product?
  - id: deleteProduct
    intent: Delete a product from the catalog
    question: How do I remove a product from the catalog?
  - id: listTaxRates
    intent: List tax rates
    question: What tax rates are set up in my account?
  phrasing_ops: 6
  slug: epos-now-products-api
- baseURL: https://api.eposnowhq.com/api/V2
  baseurl_source: declared
  description: Product stock levels and stock control.
  name: Epos Now Stock API
  phrasing_intents:
  - id: listProductStock
    intent: List product stock levels
    question: How much of each product do I have on hand?
  - id: listStockTransfers
    intent: List stock transfers between locations
    question: Which products have moved between my store locations?
  phrasing_ops: 2
  slug: epos-now-stock-api
- baseURL: https://api.eposnowhq.com/api/V2
  baseurl_source: declared
  description: Sales records (orders) captured at the point of sale.
  name: Epos Now Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List sales transactions
    question: What sales transactions have been recorded in my EposNow store?
  - id: createTransaction
    intent: Record a new sale
    question: How do I record a new sale with line items and tenders?
  - id: getTransaction
    intent: Get a transaction
    question: How do I look up one sale by its ID?
  - id: updateTransaction
    intent: Update a transaction
    question: Can I change the amount or items on a sale I already recorded?
  - id: deleteTransaction
    intent: Delete a transaction
    question: How do I delete a sale I recorded by mistake?
  phrasing_ops: 5
  slug: epos-now-transactions-api
artifact_total: 21
collections:
- collection_type: open
  name: EposNow HQ REST Categories API
  slug: open-epos-now-categories-api
- collection_type: open
  name: EposNow HQ REST Categories Customers API
  slug: open-epos-now-customers-api
- collection_type: open
  name: EposNow HQ REST Categories Devices API
  slug: open-epos-now-devices-api
- collection_type: open
  name: EposNow HQ REST Categories Products API
  slug: open-epos-now-products-api
- collection_type: open
  name: EposNow HQ REST Categories Stock API
  slug: open-epos-now-stock-api
- collection_type: open
  name: EposNow HQ REST Categories Transactions API
  slug: open-epos-now-transactions-api
- collection_type: open
  name: EposNow HQ REST API
  slug: open-epos-now
common:
- group: auth
  href: https://artifacts.apis.io/epos-now/security/epos-now-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epos-now-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.eposnow.com/us/news/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eposnow.com/us/pricing/
- group: other
  href: https://artifacts.apis.io/epos-now/capabilities/epos-now-capability-edges.yml
  title: Epos Now Business Capability Map
  type: CapabilityMap
  url: capabilities/epos-now-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/epos-now/agentic-access/epos-now-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epos-now-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/epos-now/authentication/epos-now-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epos-now-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/epos-now
- group: company
  title: ''
  type: Website
  url: https://www.eposnow.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.eposnowhq.com/
- group: commercial
  href: https://artifacts.apis.io/epos-now/plans/epos-now-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epos-now-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epos-now/rate-limits/epos-now-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epos-now-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/epos-now/finops/epos-now-finops.yml
  title: ''
  type: FinOps
  url: finops/epos-now-finops.yml
created: '2026-07-11'
description: Epos Now is a cloud-based point of sale (POS) platform for retail and hospitality businesses, pairing countertop and mobile till hardware with a cloud Back Office for products, inventory, customers, staff, reporting, and payments. The EposNow HQ REST API lets developers programmatically read and write that cloud data - products, categories, transactions (sales), customers, stock, tax rates, and devices - using per-device Basic authentication, with Webhooks for event notifications. API access is enabled per registered API Device from the Back Office and is available through the Epos Now AppStore rather than sold as a standalone metered API product.
finops:
- has_sources: true
  method: generated
  name: Epos Now Finops
  primary_unit: ''
  service_category: Point of Sale and Commerce
  slug: epos-now-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/epos-now.png
layout: provider
modified: '2026-10-06'
name: Epos Now
nav: Providers
network: true
overview: 'Epos Now publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Categories API, Customers API, Devices API, and 3 more. Tagged areas include Point-of-Sale, Retail, Hospitality, Payments, and Inventory.


  The Epos Now catalog on APIs.io includes 1 Spectral governance ruleset.


  Epos Now''s developer surface includes engineering blog, pricing, authentication, documentation, and 8 more developer resources.'
plans:
- name: Epos Now Plans Pricing
  plan_count: 4
  slug: epos-now-plans-pricing
- name: Epos Now Price Estimates
  plan_count: 0
  slug: epos-now-price-estimates
random_paper: 24
rate_limits:
- limit_count: 3
  name: Epos Now Rate Limits
  slug: epos-now-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Epos Now API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: epos-now-rules
score:
  band: thin
  composite: 33.8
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
    base: 36.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 31.4
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/epos-now/epos-now-2026-07-25T213541.png
security:
- kind: authentication
  name: Epos Now Authentication
  slug: epos-now-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Epos Now Domain Security
  slug: epos-now-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: epos-now
tags:
- Point-of-Sale
- Retail
- Hospitality
- Payments
- Inventory
- Commerce
- E-Commerce
website: https://www.eposnow.com/
---
