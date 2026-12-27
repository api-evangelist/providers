---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Archer Daniels Midland Agentic Access
  operation_count: 4
  slug: archer-daniels-midland-agentic-access
  summary_line: 4 operations
api_count: 3
apis:
- baseURL: https://api.adm.com
  baseurl_source: declared
  description: Agricultural commodity pricing and market data
  name: Archer Daniels Midland Commodities API
  slug: archer-daniels-midland-commodities-api
- baseURL: https://api.adm.com
  baseurl_source: declared
  description: ADM global facility and processing plant locations
  name: Archer Daniels Midland Locations API
  slug: archer-daniels-midland-locations-api
- baseURL: https://api.adm.com
  baseurl_source: declared
  description: ADM food ingredients and product catalog
  name: Archer Daniels Midland Products API
  slug: archer-daniels-midland-products-api
artifact_total: 54
collections:
- collection_type: open
  name: Archer Daniels Midland Commodity Data Commodities API
  slug: open-archer-daniels-midland-commodities-api
- collection_type: open
  name: Archer Daniels Midland Commodity Data API
  slug: open-archer-daniels-midland-commodity-data-api
- collection_type: open
  name: Archer Daniels Midland Commodity Data Commodities Locations API
  slug: open-archer-daniels-midland-locations-api
- collection_type: open
  name: Archer Daniels Midland Commodity Data Commodities Products API
  slug: open-archer-daniels-midland-products-api
common:
- group: commercial
  href: https://artifacts.apis.io/archer-daniels-midland/finops/archer-daniels-midland-finops.yml
  title: ''
  type: FinOps
  url: finops/archer-daniels-midland-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.adm.com/
- group: agent
  href: https://artifacts.apis.io/archer-daniels-midland/agentic-access/archer-daniels-midland-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/archer-daniels-midland-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/archer-daniels-midland/security/archer-daniels-midland-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archer-daniels-midland-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/archer-daniels-midland/authentication/archer-daniels-midland-authentication.yml
  title: ''
  type: Authentication
  url: authentication/archer-daniels-midland-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adm
- group: start
  title: ''
  type: Portal
  url: https://www.adm.com/en-us/
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/archer-daniels-midland/refs/heads/main/rules/archer-daniels-midland-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/archer-daniels-midland/refs/heads/main/vocabulary/archer-daniels-midland-vocabulary.yaml
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/archer-daniels-midland/refs/heads/main/json-ld/archer-daniels-midland-commodity-data-api-context.jsonld
- group: company
  title: ''
  type: Blog
  url: https://www.adm.com/en-us/news/
- group: agent
  href: https://artifacts.apis.io/archer-daniels-midland/well-known/archer-daniels-midland-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/archer-daniels-midland-well-known.yml
- group: agent
  href: https://artifacts.apis.io/archer-daniels-midland/llms/archer-daniels-midland-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archer-daniels-midland-llms.txt
- group: auth
  href: https://artifacts.apis.io/archer-daniels-midland/scopes/archer-daniels-midland-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/archer-daniels-midland-scopes.yml
- group: design
  href: https://artifacts.apis.io/archer-daniels-midland/conformance/archer-daniels-midland-conformance.yml
  title: ''
  type: Conformance
  url: conformance/archer-daniels-midland-conformance.yml
- group: design
  href: https://artifacts.apis.io/archer-daniels-midland/conventions/archer-daniels-midland-conventions.yml
  title: ''
  type: Conventions
  url: conventions/archer-daniels-midland-conventions.yml
- group: design
  href: https://artifacts.apis.io/archer-daniels-midland/lifecycle/archer-daniels-midland-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archer-daniels-midland-lifecycle.yml
- group: commercial
  href: https://artifacts.apis.io/archer-daniels-midland/plans/archer-daniels-midland-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/archer-daniels-midland-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/archer-daniels-midland/rate-limits/archer-daniels-midland-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/archer-daniels-midland-rate-limits.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.adm.com/en-us/legal/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.adm.com/en-us/legal/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.adm.com/en-us/contact-us/
coverage:
  checked: '2026-09-04'
  detail: ADM runs no public developer program at all — its own llms.txt enumerates every key page on adm.com and names no API, developer portal or SDK, and api.adm.com, the host this record's baseURLs point at, has no DNS record whatsoever.
  evidence:
  - status: 200
    url: https://www.adm.com/llms.txt
  - status: 0
    url: https://api.adm.com/
  - status: 0
    url: https://developer.adm.com/
  - status: 404
    url: https://www.adm.com/.well-known/api-catalog
  - status: 200
    url: https://www.adm.com/.well-known/openid-configuration
  reason: no-developer-program
  state: none
created: '2026-03-23'
description: Archer Daniels Midland (ADM) is a Fortune 100 global leader in agricultural processing and food ingredient manufacturing, providing nutrition solutions for food, beverage, health, and industrial markets worldwide.
examples:
- key_count: 10
  name: Archer Daniels Midland Commodity Data Api Commodity Detail Example
  slug: archer-daniels-midland-commodity-data-api-commodity-detail-example
- key_count: 7
  name: Archer Daniels Midland Commodity Data Api Commodity Example
  slug: archer-daniels-midland-commodity-data-api-commodity-example
- key_count: 2
  name: Archer Daniels Midland Commodity Data Api Commodity List Example
  slug: archer-daniels-midland-commodity-data-api-commodity-list-example
- key_count: 2
  name: Archer Daniels Midland Commodity Data Api Error Response Example
  slug: archer-daniels-midland-commodity-data-api-error-response-example
- key_count: 8
  name: Archer Daniels Midland Commodity Data Api Location Example
  slug: archer-daniels-midland-commodity-data-api-location-example
- key_count: 2
  name: Archer Daniels Midland Commodity Data Api Location List Example
  slug: archer-daniels-midland-commodity-data-api-location-list-example
- key_count: 6
  name: Archer Daniels Midland Commodity Data Api Product Example
  slug: archer-daniels-midland-commodity-data-api-product-example
- key_count: 2
  name: Archer Daniels Midland Commodity Data Api Product List Example
  slug: archer-daniels-midland-commodity-data-api-product-list-example
features:
- description: Agricultural commodity pricing, market trends, and availability data for corn, soybeans, wheat, and other grains.
  name: Commodity Data
- description: API integrations for supply chain visibility, logistics, and sourcing of agricultural raw materials.
  name: Supply Chain Integration
- description: ADM processed food ingredients and agricultural product specifications, nutritional data, and documentation.
  name: Product Catalog
- description: Global network of processing facilities, grain elevators, and distribution centers.
  name: Facility Locations
- description: B2B API integrations for key customers and supply chain partners.
  name: Partner Integration
finops:
- has_sources: true
  method: generated
  name: Archer Daniels Midland Finops
  primary_unit: ''
  service_category: Industrial / Agriculture
  slug: archer-daniels-midland-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/archer-daniels-midland.png
integrations:
- description: Integration with SAP ERP for procurement, supply chain, and financial management.
  name: SAP
- description: Oracle ERP integration for commodity trading and logistics management.
  name: Oracle
- description: Integration with commodity futures and options data from CME Group.
  name: CME Group
- description: Commodity market data integration with Bloomberg terminal services.
  name: Bloomberg
json_schemas:
- name: CommodityDetail
  property_count: 10
  slug: archer-daniels-midland-commodity-data-api-commodity-detail
- name: CommodityList
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-commodity-list
- name: Commodity
  property_count: 7
  slug: archer-daniels-midland-commodity-data-api-commodity
- name: ErrorResponse
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-error-response
- name: LocationList
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-location-list
- name: Location
  property_count: 8
  slug: archer-daniels-midland-commodity-data-api-location
- name: ProductList
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-product-list
- name: Product
  property_count: 6
  slug: archer-daniels-midland-commodity-data-api-product
json_structures:
- name: Archer Daniels Midland Commodity Data Api Commodity Detail Structure
  property_count: 10
  slug: archer-daniels-midland-commodity-data-api-commodity-detail-structure
- name: Archer Daniels Midland Commodity Data Api Commodity List Structure
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-commodity-list-structure
- name: Archer Daniels Midland Commodity Data Api Commodity Structure
  property_count: 7
  slug: archer-daniels-midland-commodity-data-api-commodity-structure
- name: Archer Daniels Midland Commodity Data Api Error Response Structure
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-error-response-structure
- name: Archer Daniels Midland Commodity Data Api Location List Structure
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-location-list-structure
- name: Archer Daniels Midland Commodity Data Api Location Structure
  property_count: 8
  slug: archer-daniels-midland-commodity-data-api-location-structure
- name: Archer Daniels Midland Commodity Data Api Product List Structure
  property_count: 2
  slug: archer-daniels-midland-commodity-data-api-product-list-structure
- name: Archer Daniels Midland Commodity Data Api Product Structure
  property_count: 6
  slug: archer-daniels-midland-commodity-data-api-product-structure
jsonld:
- class_count: 7
  name: Archer Daniels Midland Commodity Data Api Context
  property_count: 22
  slug: archer-daniels-midland-commodity-data-api-context
layout: provider
modified: '2026-09-04'
name: Archer Daniels Midland
nav: Providers
network: true
overview: 'Archer Daniels Midland is listed with 3 APIs on the [APIs.io](https://apis.io/) network: Commodities API, Locations API, and Products API. Tagged areas include Agriculture, Food Processing, Commodities, Supply Chain, and Fortune 100.


  The Archer Daniels Midland catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Archer Daniels Midland''s developer surface includes authentication, developer portal, engineering blog, support, and 18 more developer resources.'
plans:
- name: Archer Daniels Midland Plans Pricing
  plan_count: 0
  slug: archer-daniels-midland-plans-pricing
press:
- date: ''
  title: ADM settles accounting scandal—can AI help prevent the ...
  url: https://finance.yahoo.com/news/adm-settles-accounting-scandal-ai-125235091.html
- date: ''
  title: 21st-century neural value chains
  url: https://www.tcs.com/what-we-do/industries/manufacturing/white-paper/digital-capabilities-21st-century-value-chains
- date: ''
  title: How ADM and Brightseed are using AI to expand ...
  url: https://www.fooddive.com/news/adm-brightseed-gut-health-ai-artificial-intelligence-tech-plant-based-microbiome-immunity/647378/
- date: ''
  title: ADM Archer-Daniels-Midland Company Stock Price & ...
  url: https://seekingalpha.com/symbol/ADM
- date: ''
  title: AI could pose risk for food and ag companies
  url: https://www.agriculturedive.com/news/ai-could-create-risk-for-food-and-ag-companies-ADM-Coca-Cola/724981/
random_paper: 24
rate_limits:
- limit_count: 0
  name: Archer Daniels Midland Rate Limits
  slug: archer-daniels-midland-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Archer Daniels Midland — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: archer-daniels-midland-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 62
  extends:
  - spectral:oas
  name: Archer Daniels Midland API Rules
  rule_count: 21
  severity_counts:
    error: 10
    hint: 0
    info: 0
    warn: 11
  slug: archer-daniels-midland-spectral-rules
scopes:
- name: Archer Daniels Midland Scopes
  scope_count: 5
  slug: archer-daniels-midland-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 26.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.17
  coverage:
    artifact_dirs: 30
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 25.0
    developer_ergonomics: 27.9
    discoverability: 78.6
    operational_transparency: 0.0
  previous_composite: 29.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/archer-daniels-midland/archer-daniels-midland-2026-06-20T172404.png
security:
- kind: authentication
  name: Archer Daniels Midland Authentication
  slug: archer-daniels-midland-authentication
  summary_line: openIdConnect/apiKey · 2 schemes
- kind: domain-security
  name: Archer Daniels Midland Domain Security
  slug: archer-daniels-midland-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archer-daniels-midland
tags:
- Agriculture
- Food Processing
- Commodities
- Supply Chain
- Fortune 100
- Nutrition
use_cases:
- description: Automate commodity price tracking and procurement workflows for food manufacturers.
  name: Commodity Procurement
- description: Integrate ADM supply chain data with enterprise ERP and logistics systems.
  name: Supply Chain Visibility
- description: Search and source ADM processed food ingredients for product development.
  name: Food Ingredient Sourcing
- description: Access commodity pricing and market trend data for agricultural commodity risk management.
  name: Risk Management
website: https://www.adm.com/
---
