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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MarginEdge Agentic Access
  operation_count: 10
  slug: marginedge-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://api.marginedge.com/public
  baseurl_source: declared
  description: Accounting categories
  name: MarginEdge Categories API
  slug: marginedge-categories-api
- baseURL: https://api.marginedge.com/public
  baseurl_source: declared
  description: Invoices/orders processed in MarginEdge
  name: MarginEdge Orders API
  slug: marginedge-orders-api
- baseURL: https://api.marginedge.com/public
  baseurl_source: declared
  description: Products tracked in a restaurant
  name: MarginEdge Products API
  slug: marginedge-products-api
- baseURL: https://api.marginedge.com/public
  baseurl_source: declared
  description: Restaurants, groups, and group categories you can access
  name: MarginEdge Restaurant Units API
  slug: marginedge-restaurant-units-api
- baseURL: https://api.marginedge.com/public
  baseurl_source: declared
  description: Vendors and their items and packaging
  name: MarginEdge Vendors API
  slug: marginedge-vendors-api
artifact_total: 64
collections:
- collection_type: open
  name: MarginEdge Public Categories API
  slug: open-marginedge-categories-api
- collection_type: open
  name: MarginEdge Public Categories Orders API
  slug: open-marginedge-orders-api
- collection_type: open
  name: MarginEdge Public Categories Products API
  slug: open-marginedge-products-api
- collection_type: open
  name: MarginEdge Public Categories Restaurant Units API
  slug: open-marginedge-restaurant-units-api
- collection_type: open
  name: MarginEdge Public Categories Vendors API
  slug: open-marginedge-vendors-api
- collection_type: open
  name: MarginEdge Public API
  slug: open-marginedge
common:
- group: design
  href: https://artifacts.apis.io/marginedge/conventions/marginedge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/marginedge-conventions.yml
- group: design
  href: https://artifacts.apis.io/marginedge/rules/marginedge-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/marginedge-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/marginedge/rules/marginedge-rules.yml
  title: ''
  type: Spectral
  url: rules/marginedge-rules.yml
- group: design
  href: https://artifacts.apis.io/marginedge/rules/marginedge-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/marginedge-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/marginedge/json-ld/marginedge-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/marginedge-context.jsonld
- group: agent
  href: https://artifacts.apis.io/marginedge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/marginedge/data-model/marginedge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/marginedge-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.marginedge.com/security
- group: design
  href: https://artifacts.apis.io/marginedge/errors/marginedge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/marginedge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/marginedge/conformance/marginedge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/marginedge-conformance.yml
- group: agent
  href: https://artifacts.apis.io/marginedge/mcp/marginedge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/marginedge-mcp.yml
- group: agent
  href: https://artifacts.apis.io/marginedge/well-known/marginedge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/marginedge-well-known.yml
- group: other
  href: https://artifacts.apis.io/marginedge/hosts/marginedge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/marginedge-hosts.yml
- group: build
  href: https://artifacts.apis.io/marginedge/integrations/marginedge-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/marginedge-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/marginedge/vendors/marginedge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/marginedge-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.marginedge.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.marginedge.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.marginedge.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.marginedge.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.marginedge.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/MarginEdge
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/marginedge/overview
- group: agent
  href: https://artifacts.apis.io/marginedge/agentic-access/marginedge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/marginedge-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/marginedge/security/marginedge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/marginedge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/marginedge/security/marginedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marginedge-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/marginedge/authentication/marginedge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/marginedge-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.marginedge.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.marginedge.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.marginedge.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.marginedge.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.marginedge.com/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/marginedge
- group: design
  href: https://artifacts.apis.io/marginedge/rules/marginedge-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/marginedge-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/marginedge/vocabulary/marginedge-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/marginedge-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/marginedge/plans/marginedge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/marginedge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/marginedge/rate-limits/marginedge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/marginedge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/marginedge/finops/marginedge-finops.yml
  title: ''
  type: FinOps
  url: finops/marginedge-finops.yml
- group: other
  href: https://artifacts.apis.io/marginedge/compliance/marginedge-compliance.yml
  title: ''
  type: Attestations
  url: compliance/marginedge-compliance.yml
created: '2026-06-02'
description: MarginEdge is a restaurant back-office platform that automates invoice processing, inventory, recipe costing, and bill payment, syncing daily food cost and sales data into a restaurant's accounting system. Founded in 2015, it serves over 7,000 restaurants across all 50 states. For developers, MarginEdge publishes a public API through a dedicated developer portal that lets authorized parties programmatically retrieve invoice and product data from the restaurants they are permitted to access. Typical consumers include multi-unit operators building custom reporting, accounting groups, and business intelligence providers contracting with MarginEdge customers to deliver data services.
examples:
- key_count: 1
  name: Public Api Get Available Restaurant Units Response Model Example
  slug: public-api-get-available-restaurant-units-response-model-example
- key_count: 2
  name: Public Api Get Categories Response Model Example
  slug: public-api-get-categories-response-model-example
- key_count: 1
  name: Public Api Get Group Categories Response Model Example
  slug: public-api-get-group-categories-response-model-example
- key_count: 1
  name: Public Api Get Groups Response Model Example
  slug: public-api-get-groups-response-model-example
- key_count: 19
  name: Public Api Get Order Detail Response Model Example
  slug: public-api-get-order-detail-response-model-example
- key_count: 2
  name: Public Api Get Orders Response Model Example
  slug: public-api-get-orders-response-model-example
- key_count: 2
  name: Public Api Get Products Response Model Example
  slug: public-api-get-products-response-model-example
- key_count: 2
  name: Public Api Get Vendor Items Packaging Response Model Example
  slug: public-api-get-vendor-items-packaging-response-model-example
- key_count: 2
  name: Public Api Get Vendor Items Response Model Example
  slug: public-api-get-vendor-items-response-model-example
- key_count: 2
  name: Public Api Get Vendors Response Model Example
  slug: public-api-get-vendors-response-model-example
finops:
- has_sources: true
  method: generated
  name: MarginEdge Finops
  primary_unit: location-month
  service_category: Restaurant Back-Office Management
  slug: marginedge-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marginedge.png
json_schemas:
- name: GetAvailableRestaurantUnitsResponseModel
  property_count: 1
  slug: marginedge-get-available-restaurant-units-response-model
- name: GetCategoriesResponseModel
  property_count: 2
  slug: marginedge-get-categories-response-model
- name: GetGroupCategoriesResponseModel
  property_count: 1
  slug: marginedge-get-group-categories-response-model
- name: GetGroupsResponseModel
  property_count: 1
  slug: marginedge-get-groups-response-model
- name: GetOrderDetailResponseModel
  property_count: 19
  slug: marginedge-get-order-detail-response-model
- name: GetOrdersResponseModel
  property_count: 2
  slug: marginedge-get-orders-response-model
- name: GetProductsResponseModel
  property_count: 2
  slug: marginedge-get-products-response-model
- name: GetVendorItemsPackagingResponseModel
  property_count: 2
  slug: marginedge-get-vendor-items-packaging-response-model
- name: GetVendorItemsResponseModel
  property_count: 2
  slug: marginedge-get-vendor-items-response-model
- name: GetVendorsResponseModel
  property_count: 2
  slug: marginedge-get-vendors-response-model
- name: GetAvailableRestaurantUnitsResponseModel
  property_count: 1
  slug: public-api-get-available-restaurant-units-response-model
- name: GetCategoriesResponseModel
  property_count: 2
  slug: public-api-get-categories-response-model
- name: GetGroupCategoriesResponseModel
  property_count: 1
  slug: public-api-get-group-categories-response-model
- name: GetGroupsResponseModel
  property_count: 1
  slug: public-api-get-groups-response-model
- name: GetOrderDetailResponseModel
  property_count: 19
  slug: public-api-get-order-detail-response-model
- name: GetOrdersResponseModel
  property_count: 2
  slug: public-api-get-orders-response-model
- name: GetProductsResponseModel
  property_count: 2
  slug: public-api-get-products-response-model
- name: GetVendorItemsPackagingResponseModel
  property_count: 2
  slug: public-api-get-vendor-items-packaging-response-model
- name: GetVendorItemsResponseModel
  property_count: 2
  slug: public-api-get-vendor-items-response-model
- name: GetVendorsResponseModel
  property_count: 2
  slug: public-api-get-vendors-response-model
json_structures:
- name: Public Api Get Available Restaurant Units Response Model Structure
  property_count: 1
  slug: public-api-get-available-restaurant-units-response-model-structure
- name: Public Api Get Categories Response Model Structure
  property_count: 2
  slug: public-api-get-categories-response-model-structure
- name: Public Api Get Group Categories Response Model Structure
  property_count: 1
  slug: public-api-get-group-categories-response-model-structure
- name: Public Api Get Groups Response Model Structure
  property_count: 1
  slug: public-api-get-groups-response-model-structure
- name: Public Api Get Order Detail Response Model Structure
  property_count: 19
  slug: public-api-get-order-detail-response-model-structure
- name: Public Api Get Orders Response Model Structure
  property_count: 2
  slug: public-api-get-orders-response-model-structure
- name: Public Api Get Products Response Model Structure
  property_count: 2
  slug: public-api-get-products-response-model-structure
- name: Public Api Get Vendor Items Packaging Response Model Structure
  property_count: 2
  slug: public-api-get-vendor-items-packaging-response-model-structure
- name: Public Api Get Vendor Items Response Model Structure
  property_count: 2
  slug: public-api-get-vendor-items-response-model-structure
- name: Public Api Get Vendors Response Model Structure
  property_count: 2
  slug: public-api-get-vendors-response-model-structure
jsonld:
- class_count: 10
  name: Marginedge Context
  property_count: 67
  slug: marginedge-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.marginedge.com over HTTP.
  name: MarginEdge MCP Server
  slug: marginedge
modified: '2026-06-02'
name: MarginEdge
nav: Providers
network: true
overview: 'MarginEdge publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Categories API, Orders API, Products API, and 2 more. Tagged areas include Restaurant, Back Office, Invoices, Inventory, and Accounting.


  The MarginEdge catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  MarginEdge''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 33 more developer resources.'
plans:
- name: MarginEdge Plans Pricing
  plan_count: 7
  slug: marginedge-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: MarginEdge Rate Limits
  slug: marginedge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: MarginEdge — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: marginedge-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: MarginEdge API Rules
  rule_count: 66
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 1
  slug: marginedge-rules
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: MarginEdge API Rules
  rule_count: 43
  severity_counts:
    error: 10
    hint: 0
    info: 11
    warn: 22
  slug: marginedge-spectral-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 53.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.77
  coverage:
    artifact_dirs: 35
    catalog_earned: 83.0
    catalog_earned_first_party: 12.0
    catalog_gap: 32.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 74.5
    contract_governance: 31.8
    contract_quality: 72.1
    developer_ergonomics: 35.3
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 55.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/marginedge/marginedge-2026-06-20T184941.png
security:
- kind: authentication
  name: MarginEdge Authentication
  slug: marginedge-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: MarginEdge Domain Security
  slug: marginedge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: MarginEdge Trust Center
  slug: marginedge-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 1
skills:
- name: get-categories
  slug: marginedge-getCategories
  url: https://artifacts.apis.io/marginedge/skills/marginedge-getCategories.md
slug: marginedge
tags:
- Restaurant
- Back Office
- Invoices
- Inventory
- Accounting
- Reporting
website: https://www.marginedge.com/
---
