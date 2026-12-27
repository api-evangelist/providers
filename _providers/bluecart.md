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
    error_semantics: derived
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
    pagination_ratio: na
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
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 1
  name: BlueCart Agentic Access
  operation_count: 22
  slug: bluecart-agentic-access
  summary_line: 22 operations · 13 acting · 1 human-in-the-loop
api_count: 5
apis:
- baseURL_template: https://{invokeUrl}
  baseurl_source: spec_template
  description: Manage client-specific catalogs of products and pricing.
  name: BlueCart Catalogs API
  slug: bluecart-catalogs-api
- baseURL_template: https://{invokeUrl}
  baseurl_source: spec_template
  description: Manage buyer/client associations and their account details.
  name: BlueCart Clients API
  slug: bluecart-clients-api
- baseURL_template: https://{invokeUrl}
  baseurl_source: spec_template
  description: Search, retrieve, place, and modify wholesale orders.
  name: BlueCart Orders API
  slug: bluecart-orders-api
- baseURL_template: https://{invokeUrl}
  baseurl_source: spec_template
  description: Manage the product catalog including pricing and inventory.
  name: BlueCart Products API
  slug: bluecart-products-api
- baseURL_template: https://{invokeUrl}
  baseurl_source: spec_template
  description: Manage platform users and their roles and notifications.
  name: BlueCart Users API
  slug: bluecart-users-api
artifact_total: 77
collections:
- collection_type: open
  name: BlueCart Catalogs API
  slug: open-bluecart-catalogs-api
- collection_type: open
  name: BlueCart Catalogs Clients API
  slug: open-bluecart-clients-api
- collection_type: open
  name: BlueCart Catalogs Orders API
  slug: open-bluecart-orders-api
- collection_type: open
  name: BlueCart Catalogs Products API
  slug: open-bluecart-products-api
- collection_type: open
  name: BlueCart Catalogs Users API
  slug: open-bluecart-users-api
- collection_type: open
  name: BlueCart API
  slug: open-bluecart
common:
- group: agent
  href: https://artifacts.apis.io/bluecart/agentic-access/bluecart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bluecart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bluecart/security/bluecart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluecart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bluecart/authentication/bluecart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bluecart-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.bluecart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bluecart.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bluecart.com/endpoints
- group: auth
  title: ''
  type: Authentication
  url: https://docs.bluecart.com/authentication
- group: design
  title: ''
  type: Pagination
  url: https://docs.bluecart.com/pagination
- group: operate
  title: ''
  type: Support
  url: https://www.bluecart.com/contact
- group: start
  title: ''
  type: Signup
  url: https://www.bluecart.com/
- group: design
  href: https://artifacts.apis.io/bluecart/rules/bluecart-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/bluecart-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bluecart/vocabulary/bluecart-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/bluecart-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/bluecart/json-ld/bluecart-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluecart-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/bluecart/plans/bluecart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluecart-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bluecart/rate-limits/bluecart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bluecart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bluecart/finops/bluecart-finops.yml
  title: ''
  type: FinOps
  url: finops/bluecart-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bluecart.com/blog
created: '2026-06-02'
description: BlueCart is an end-to-end eCommerce and procurement platform for the hospitality and food and beverage industries, connecting restaurants and buyers with wholesale distributors and suppliers. It streamlines wholesale ordering, order management, inventory, and payments for both sides of the supply chain. BlueCart exposes a public REST API that lets distributors and partners programmatically manage products, orders, customers, catalogs, and users, returning JSON responses and integrating BlueCart data with external accounting, eCommerce, and logistics systems used across foodservice operations.
examples:
- key_count: 3
  name: BlueCart Catalog Create Example
  slug: bluecart-catalog-create-example
- key_count: 5
  name: BlueCart Catalog Example
  slug: bluecart-catalog-example
- key_count: 2
  name: BlueCart Catalog List Example
  slug: bluecart-catalog-list-example
- key_count: 4
  name: BlueCart Catalog Update Example
  slug: bluecart-catalog-update-example
- key_count: 9
  name: BlueCart Client Create Example
  slug: bluecart-client-create-example
- key_count: 13
  name: BlueCart Client Example
  slug: bluecart-client-example
- key_count: 9
  name: BlueCart Client Update Example
  slug: bluecart-client-update-example
- key_count: 9
  name: BlueCart Order Create Example
  slug: bluecart-order-create-example
- key_count: 2
  name: BlueCart Order Create Result Example
  slug: bluecart-order-create-result-example
- key_count: 15
  name: BlueCart Order Example
  slug: bluecart-order-example
- key_count: 2
  name: BlueCart Order List Example
  slug: bluecart-order-list-example
- key_count: 5
  name: BlueCart Order Product Example
  slug: bluecart-order-product-example
- key_count: 10
  name: BlueCart Order Update Example
  slug: bluecart-order-update-example
- key_count: 9
  name: BlueCart Product Create Example
  slug: bluecart-product-create-example
- key_count: 12
  name: BlueCart Product Example
  slug: bluecart-product-example
- key_count: 2
  name: BlueCart Product List Example
  slug: bluecart-product-list-example
- key_count: 9
  name: BlueCart User Create Example
  slug: bluecart-user-create-example
- key_count: 12
  name: BlueCart User Example
  slug: bluecart-user-example
- key_count: 2
  name: BlueCart User List Example
  slug: bluecart-user-list-example
finops:
- has_sources: true
  method: generated
  name: BlueCart Finops
  primary_unit: ''
  service_category: Wholesale Commerce + Procurement
  slug: bluecart-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bluecart.png
json_schemas:
- name: CatalogCreate
  property_count: 3
  slug: bluecart-catalog-create
- name: CatalogList
  property_count: 2
  slug: bluecart-catalog-list
- name: Catalog
  property_count: 5
  slug: bluecart-catalog
- name: CatalogUpdate
  property_count: 4
  slug: bluecart-catalog-update
- name: ClientCreate
  property_count: 9
  slug: bluecart-client-create
- name: Client
  property_count: 13
  slug: bluecart-client
- name: ClientUpdate
  property_count: 9
  slug: bluecart-client-update
- name: OrderCreateResult
  property_count: 2
  slug: bluecart-order-create-result
- name: OrderCreate
  property_count: 9
  slug: bluecart-order-create
- name: OrderList
  property_count: 2
  slug: bluecart-order-list
- name: OrderProduct
  property_count: 5
  slug: bluecart-order-product
- name: Order
  property_count: 15
  slug: bluecart-order
- name: OrderUpdate
  property_count: 10
  slug: bluecart-order-update
- name: ProductCreate
  property_count: 9
  slug: bluecart-product-create
- name: ProductList
  property_count: 2
  slug: bluecart-product-list
- name: Product
  property_count: 12
  slug: bluecart-product
- name: UserCreate
  property_count: 9
  slug: bluecart-user-create
- name: UserList
  property_count: 2
  slug: bluecart-user-list
- name: User
  property_count: 12
  slug: bluecart-user
json_structures:
- name: BlueCart Catalog Create Structure
  property_count: 3
  slug: bluecart-catalog-create-structure
- name: BlueCart Catalog List Structure
  property_count: 2
  slug: bluecart-catalog-list-structure
- name: BlueCart Catalog Structure
  property_count: 5
  slug: bluecart-catalog-structure
- name: BlueCart Catalog Update Structure
  property_count: 4
  slug: bluecart-catalog-update-structure
- name: BlueCart Client Create Structure
  property_count: 9
  slug: bluecart-client-create-structure
- name: BlueCart Client Structure
  property_count: 13
  slug: bluecart-client-structure
- name: BlueCart Client Update Structure
  property_count: 9
  slug: bluecart-client-update-structure
- name: BlueCart Order Create Result Structure
  property_count: 2
  slug: bluecart-order-create-result-structure
- name: BlueCart Order Create Structure
  property_count: 9
  slug: bluecart-order-create-structure
- name: BlueCart Order List Structure
  property_count: 2
  slug: bluecart-order-list-structure
- name: BlueCart Order Product Structure
  property_count: 5
  slug: bluecart-order-product-structure
- name: BlueCart Order Structure
  property_count: 15
  slug: bluecart-order-structure
- name: BlueCart Order Update Structure
  property_count: 10
  slug: bluecart-order-update-structure
- name: BlueCart Product Create Structure
  property_count: 9
  slug: bluecart-product-create-structure
- name: BlueCart Product List Structure
  property_count: 2
  slug: bluecart-product-list-structure
- name: BlueCart Product Structure
  property_count: 12
  slug: bluecart-product-structure
- name: BlueCart User Create Structure
  property_count: 9
  slug: bluecart-user-create-structure
- name: BlueCart User List Structure
  property_count: 2
  slug: bluecart-user-list-structure
- name: BlueCart User Structure
  property_count: 12
  slug: bluecart-user-structure
jsonld:
- class_count: 19
  name: Bluecart Context
  property_count: 60
  slug: bluecart-context
layout: provider
modified: '2026-06-02'
name: BlueCart
nav: Providers
network: true
overview: 'BlueCart is listed with 5 APIs on the [APIs.io](https://apis.io/) network, including Catalogs API, Clients API, Orders API, and 2 more. Tagged areas include Restaurant, Procurement, Wholesale, Ordering, and Food Distribution.


  The BlueCart catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  BlueCart''s developer surface includes authentication, documentation, API reference, support, signup flow, engineering blog, and 11 more developer resources.'
plans:
- name: BlueCart Plans Pricing
  plan_count: 3
  slug: bluecart-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 3
  name: BlueCart Rate Limits
  slug: bluecart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BlueCart — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bluecart-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: BlueCart API Rules
  rule_count: 44
  severity_counts:
    error: 8
    hint: 0
    info: 14
    warn: 22
  slug: bluecart-spectral-rules
score:
  band: thin
  composite: 30.2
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
    base: 31.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.22
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 29.9
    developer_ergonomics: 46.5
    discoverability: 69.6
    operational_transparency: 7.1
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 6
      marker_coverage: 100.0
      total: 6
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
screenshot: https://apis.io/screenshots/bluecart/bluecart-2026-06-20T173530.png
security:
- kind: authentication
  name: BlueCart Authentication
  slug: bluecart-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: BlueCart Domain Security
  slug: bluecart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluecart
tags:
- Restaurant
- Procurement
- Wholesale
- Ordering
- Food Distribution
- Hospitality
- E-Commerce
website: https://www.bluecart.com/
---
