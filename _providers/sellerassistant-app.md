---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 70
  human_in_the_loop: 1
  name: Seller Assistant Agentic Access
  operation_count: 160
  slug: sellerassistant-app-agentic-access
  summary_line: 160 operations · 70 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Account (Beta) API
  slug: sellerassistant-app-account-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Documents (Beta) API
  slug: sellerassistant-app-documents-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: FBA Inbound Shipments
  name: Seller Assistant FBA Inbound Shipments API
  slug: sellerassistant-app-fba-inbound-shipments-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Inventory Products (Beta) API
  slug: sellerassistant-app-inventory-products-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice. The IP-Alert warnings of an ASIN, of a brand or of the storefront of a seller, as the High-Risk Product note of the extension shows them. See [IP-Alert wa'
  name: Seller Assistant IP-Alert (Beta) API
  slug: sellerassistant-app-ip-alert-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: Keepa
  name: Seller Assistant Keepa API
  slug: sellerassistant-app-keepa-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Listings (Beta) API
  slug: sellerassistant-app-listings-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: Listings Items
  name: Seller Assistant Listings Items API
  slug: sellerassistant-app-listings-items-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Notes (Beta) API
  slug: sellerassistant-app-notes-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: Price List Analyzer
  name: Seller Assistant Price List Analyzer API
  slug: sellerassistant-app-price-list-analyzer-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Product History (Beta) API
  slug: sellerassistant-app-product-history-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: Products
  name: Seller Assistant Products API
  slug: sellerassistant-app-products-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Purchase Orders (Beta) API
  slug: sellerassistant-app-purchase-orders-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Repricer (Beta) API
  slug: sellerassistant-app-repricer-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: Restrictions
  name: Seller Assistant Restrictions API
  slug: sellerassistant-app-restrictions-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: Sales Estimation
  name: Seller Assistant Sales Estimation API
  slug: sellerassistant-app-sales-estimation-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Seller Spy (Beta) API
  slug: sellerassistant-app-seller-spy-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant SKUs (Beta) API
  slug: sellerassistant-app-skus-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: SP-API Catalog Items
  name: Seller Assistant SP-API Catalog Items API
  slug: sellerassistant-app-sp-api-catalog-items-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: SP-API FBA Inventory
  name: Seller Assistant SP-API FBA Inventory API
  slug: sellerassistant-app-sp-api-fba-inventory-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: SP-API FBA Shipments
  name: Seller Assistant SP-API FBA Shipments API
  slug: sellerassistant-app-sp-api-fba-shipments-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: SP-API Listings Items
  name: Seller Assistant SP-API Listings Items API
  slug: sellerassistant-app-sp-api-listings-items-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: SP-API Product Pricing
  name: Seller Assistant SP-API Product Pricing API
  slug: sellerassistant-app-sp-api-product-pricing-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: SP-API Product Type Definitions
  name: Seller Assistant SP-API Product Type Definitions API
  slug: sellerassistant-app-sp-api-product-type-definitions-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Supplier Offers (Beta) API
  slug: sellerassistant-app-supplier-offers-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Suppliers (Beta) API
  slug: sellerassistant-app-suppliers-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Tags (Beta) API
  slug: sellerassistant-app-tags-beta-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: UPC-EAN-ASIN converters
  name: Seller Assistant UPC-EAN-ASIN converters API
  slug: sellerassistant-app-upc-ean-asin-converters-api
- baseURL: https://app.sellerassistant.app/api
  baseurl_source: declared
  description: 'Beta: this section can change without notice.'
  name: Seller Assistant Warehouses (Beta) API
  slug: sellerassistant-app-warehouses-beta-api
artifact_total: 49
common:
- group: other
  href: https://artifacts.apis.io/sellerassistant-app/capabilities/sellerassistant-app-capability-edges.yml
  title: Seller Assistant Business Capability Map
  type: CapabilityMap
  url: capabilities/sellerassistant-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sellerassistant-app/agentic-access/sellerassistant-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sellerassistant-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sellerassistant-app/rate-limits/sellerassistant-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sellerassistant-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sellerassistant-app/plans/sellerassistant-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sellerassistant-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/rules/sellerassistant-app-rules.yml
  title: ''
  type: Spectral
  url: rules/sellerassistant-app-rules.yml
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/json-ld/sellerassistant-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sellerassistant-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/vocabulary/sellerassistant-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sellerassistant-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sellerassistant-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/data-model/sellerassistant-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sellerassistant-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/conventions/sellerassistant-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sellerassistant-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sellerassistant-app/authentication/sellerassistant-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sellerassistant-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/errors/sellerassistant-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sellerassistant-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sellerassistant-app/conformance/sellerassistant-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sellerassistant-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sellerassistant-app/llms/sellerassistant-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellerassistant-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/sellerassistant-app/well-known/sellerassistant-app-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sellerassistant-app-help-security.txt
- group: agent
  href: https://artifacts.apis.io/sellerassistant-app/well-known/sellerassistant-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sellerassistant-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/sellerassistant-app/hosts/sellerassistant-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sellerassistant-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sellerassistant-app/vendors/sellerassistant-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sellerassistant-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/sellerassistant-app/packages/sellerassistant-app-packages.yml
  title: ''
  type: SDKs
  url: packages/sellerassistant-app-packages.yml
- group: build
  href: https://artifacts.apis.io/sellerassistant-app/packages/sellerassistant-app-packages.yml
  title: ''
  type: Packages
  url: packages/sellerassistant-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sellerassistant.app/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://help.sellerassistant.app
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sellerassistant.app/
- group: start
  title: ''
  type: SignUp
  url: https://sellerassistant.app/register
- group: operate
  title: ''
  type: Roadmap
  url: https://feedback.sellerassistant.app/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sellerassistant.app/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://sellerassistant.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.sellerassistant.app/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.sellerassistant.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sellerassistant
- group: auth
  href: https://artifacts.apis.io/sellerassistant-app/scopes/sellerassistant-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sellerassistant-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sellerassistant-app/security/sellerassistant-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellerassistant-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sellerassistant.app/
- group: docs
  title: ''
  type: APIReference
  url: https://www.sellerassistant.app/products/api/
- group: agent
  title: ''
  type: MCPServer
  url: https://www.sellerassistant.app/mcp/
created: '2026-11-24'
description: Seller Assistant provides Amazon seller software for wholesale, online arbitrage, and agency workflows. The platform offers tools such as a repricer, profitability analyzer, price‑list analyzer, lister, AI supplier finder, brand analyzer, bulk restriction checker, and a full API/MCP server for integration. Founded by Linen Art, LLC, it serves sellers looking to automate and optimize their Amazon business across multiple channels.
image: https://www.sellerassistant.app/og/pages/index.png
json_schemas:
- name: KeepaProduct
  property_count: 94
  slug: sellerassistant-app-keepa-product
- name: ListingsItem
  property_count: 9
  slug: sellerassistant-app-listings-item
- name: ProductProfit
  property_count: 5
  slug: sellerassistant-app-product-profit
- name: ProductStats
  property_count: 11
  slug: sellerassistant-app-product-stats
- name: RepricerProductHistoryItem
  property_count: 26
  slug: sellerassistant-app-repricer-product-history-item
- name: RepricerStrategy
  property_count: 16
  slug: sellerassistant-app-repricer-strategy
jsonld:
- class_count: 120
  name: Sellerassistant App Context
  property_count: 550
  slug: sellerassistant-app-context
layout: provider
mcp_servers:
- description: ''
  name: Seller Assistant MCP Server
  slug: https-www-sellerassistant-app-mcp
modified: '2026-11-24'
name: Seller Assistant
nav: Providers
network: true
overview: 'Seller Assistant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Account (Beta) API, Documents (Beta) API, FBA Inbound Shipments API, and 26 more. Tagged areas include Company, Amazon, E-Commerce, Software-as-a-Service, and Automation.


  The Seller Assistant catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Seller Assistant''s developer surface includes authentication, support, signup flow, pricing, engineering blog, documentation, API reference, and 28 more developer resources.'
plans:
- name: Seller Assistant Plans Pricing
  plan_count: 4
  slug: sellerassistant-app-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: Seller Assistant Rate Limits
  slug: sellerassistant-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Seller Assistant API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 13
  slug: sellerassistant-app-rules
scopes:
- name: Seller Assistant Scopes
  scope_count: 1
  slug: sellerassistant-app-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 61.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.09
      facet: regulatory
      mean: 15.1
      score: 35.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 57.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.71
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Seller Assistant Authentication
  slug: sellerassistant-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Seller Assistant Domain Security
  slug: sellerassistant-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: sellerassistant-app-create-and-retrieve-inventory-product
  slug: sellerassistant-app-create-and-retrieve-inventory-product
  url: https://artifacts.apis.io/sellerassistant-app/skills/sellerassistant-app-create-and-retrieve-inventory-product.md
- name: sellerassistant-app-create-purchase-order-with-items
  slug: sellerassistant-app-create-purchase-order-with-items
  url: https://artifacts.apis.io/sellerassistant-app/skills/sellerassistant-app-create-purchase-order-with-items.md
- name: sellerassistant-app-list-all-listings
  slug: sellerassistant-app-list-all-listings
  url: https://artifacts.apis.io/sellerassistant-app/skills/sellerassistant-app-list-all-listings.md
- name: sellerassistant-app-product-analysis
  slug: sellerassistant-app-product-analysis
  url: https://artifacts.apis.io/sellerassistant-app/skills/sellerassistant-app-product-analysis.md
- name: sellerassistant-app-suppliers-crud
  slug: sellerassistant-app-suppliers-crud
  url: https://artifacts.apis.io/sellerassistant-app/skills/sellerassistant-app-suppliers-crud.md
slug: sellerassistant-app
tags:
- Company
- Amazon
- E-Commerce
- Software-as-a-Service
- Automation
- Wholesale
website: https://www.sellerassistant.app/
---
