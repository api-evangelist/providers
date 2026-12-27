---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Acuity Brands Agentic Access
  operation_count: 9
  slug: acuity-brands-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.acuitybrands.com/v1
  baseurl_source: spec
  description: Product catalog and item details
  name: acuity-brands Catalog API
  slug: acuity-brands-catalog-api
- baseURL: https://api.acuitybrands.com/v1
  baseurl_source: spec
  description: Product inventory and availability
  name: acuity-brands Inventory API
  slug: acuity-brands-inventory-api
- baseURL: https://api.acuitybrands.com/v1
  baseurl_source: spec
  description: Order status and shipment tracking
  name: acuity-brands Orders API
  slug: acuity-brands-orders-api
- baseURL: https://api.acuitybrands.com/v1
  baseurl_source: spec
  description: Web content and product page data
  name: Acuity Brands Web Pages API
  slug: acuity-brands-web-pages-api
artifact_total: 48
collections:
- collection_type: open
  name: Acuity Brands Catalog API
  slug: open-acuity-brands-catalog-api
- collection_type: open
  name: Acuity Brands Catalog Inventory API
  slug: open-acuity-brands-inventory-api
- collection_type: open
  name: Acuity Brands Catalog Orders API
  slug: open-acuity-brands-orders-api
- collection_type: open
  name: Acuity Brands Catalog Webpages API
  slug: open-acuity-brands-webpages-api
- collection_type: open
  name: Acuity Brands API
  slug: open-acuity-brands
common:
- group: commercial
  href: https://artifacts.apis.io/acuity-brands/plans/acuity-brands-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acuity-brands-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acuity-brands/rate-limits/acuity-brands-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acuity-brands-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/acuity-brands/finops/acuity-brands-finops.yml
  title: ''
  type: FinOps
  url: finops/acuity-brands-finops.yml
- group: other
  href: https://artifacts.apis.io/acuity-brands/capabilities/acuity-brands-capability-edges.yml
  title: Acuity Brands Business Capability Map
  type: CapabilityMap
  url: capabilities/acuity-brands-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acuity-brands/agentic-access/acuity-brands-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acuity-brands-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/acuity-brands/security/acuity-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acuity-brands-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/acuity-brands/authentication/acuity-brands-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acuity-brands-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/acuitybrands
- group: company
  title: ''
  type: Website
  url: https://www.acuity-brands.com
- group: start
  title: ''
  type: Portal
  url: https://api-docs.acuitybrands.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.acuitybrands.com/docs/intro/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/acuitybrands
- group: design
  href: https://artifacts.apis.io/acuity-brands/rules/acuity-brands-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/acuity-brands-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/acuity-brands/vocabulary/acuity-brands-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/acuity-brands-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/acuity-brands/json-ld/acuity-brands-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/acuity-brands-context.jsonld
description: Acuity Brands is a provider of lighting, lighting controls, building management systems, and location-aware applications for commercial, industrial, institutional, and residential markets.
examples:
- key_count: 12
  name: Acuity Brands Catalog Item Example
  slug: acuity-brands-catalog-item-example
- key_count: 3
  name: Acuity Brands Catalog Item List Example
  slug: acuity-brands-catalog-item-list-example
- key_count: 6
  name: Acuity Brands Inventory Item Example
  slug: acuity-brands-inventory-item-example
- key_count: 3
  name: Acuity Brands Inventory List Example
  slug: acuity-brands-inventory-list-example
- key_count: 9
  name: Acuity Brands Order Example
  slug: acuity-brands-order-example
- key_count: 3
  name: Acuity Brands Order List Example
  slug: acuity-brands-order-list-example
- key_count: 9
  name: Acuity Brands Shipment Example
  slug: acuity-brands-shipment-example
- key_count: 2
  name: Acuity Brands Shipment List Example
  slug: acuity-brands-shipment-list-example
- key_count: 8
  name: Acuity Brands Webpage Example
  slug: acuity-brands-webpage-example
- key_count: 3
  name: Acuity Brands Webpage List Example
  slug: acuity-brands-webpage-list-example
finops:
- has_sources: true
  method: generated
  name: Acuity Brands Finops
  primary_unit: ''
  service_category: Lighting / Building Controls
  slug: acuity-brands-finops
  template: false
image: /assets/icons/acuity-brands.png
json_schemas:
- name: CatalogItemList
  property_count: 3
  slug: acuity-brands-catalog-item-list
- name: CatalogItem
  property_count: 12
  slug: acuity-brands-catalog-item
- name: InventoryItem
  property_count: 6
  slug: acuity-brands-inventory-item
- name: InventoryList
  property_count: 3
  slug: acuity-brands-inventory-list
- name: OrderList
  property_count: 3
  slug: acuity-brands-order-list
- name: Order
  property_count: 9
  slug: acuity-brands-order
- name: ShipmentList
  property_count: 2
  slug: acuity-brands-shipment-list
- name: Shipment
  property_count: 9
  slug: acuity-brands-shipment
- name: WebpageList
  property_count: 3
  slug: acuity-brands-webpage-list
- name: Webpage
  property_count: 8
  slug: acuity-brands-webpage
json_structures:
- name: Acuity Brands Catalog Item List Structure
  property_count: 3
  slug: acuity-brands-catalog-item-list-structure
- name: Acuity Brands Catalog Item Structure
  property_count: 12
  slug: acuity-brands-catalog-item-structure
- name: Acuity Brands Inventory Item Structure
  property_count: 6
  slug: acuity-brands-inventory-item-structure
- name: Acuity Brands Inventory List Structure
  property_count: 3
  slug: acuity-brands-inventory-list-structure
- name: Acuity Brands Order List Structure
  property_count: 3
  slug: acuity-brands-order-list-structure
- name: Acuity Brands Order Structure
  property_count: 9
  slug: acuity-brands-order-structure
- name: Acuity Brands Shipment List Structure
  property_count: 2
  slug: acuity-brands-shipment-list-structure
- name: Acuity Brands Shipment Structure
  property_count: 9
  slug: acuity-brands-shipment-structure
- name: Acuity Brands Webpage List Structure
  property_count: 3
  slug: acuity-brands-webpage-list-structure
- name: Acuity Brands Webpage Structure
  property_count: 8
  slug: acuity-brands-webpage-structure
jsonld:
- class_count: 50
  name: Acuity Brands Context
  property_count: 7
  slug: acuity-brands-context
layout: provider
modified: '2026-05-19'
name: Acuity Brands
nav: Providers
network: true
overview: 'Acuity Brands publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including acuity-brands Catalog API, acuity-brands Inventory API, acuity-brands Orders API, and 1 more. Tagged areas include Fortune 1000.


  The Acuity Brands catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Acuity Brands'' developer surface includes authentication, developer portal, documentation, and 12 more developer resources.'
plans:
- name: Acuity Brands Plans Pricing
  plan_count: 1
  slug: acuity-brands-plans-pricing
press:
- date: ''
  title: Distech Controls Collaborates with École de Technologie ...
  url: https://insights.acuitybrands.com/news-releases-blog/distech-controls-collaborates-with-%C3%A9cole-de-technologie-sup%C3%A9rieure-to-develop-machine-learning-solutions-in-connected-buildings
- date: ''
  title: Acuity Brands Names Peter Han President of Intelligent ...
  url: https://www.investors.acuitybrands.com/news-releases/news-release-details/acuity-brands-names-peter-han-president-intelligent-spaces-group
- date: ''
  title: Acuity Brands Names Peter Han President of Intelligent ...
  url: https://www.nasdaq.com/press-release/acuity-brands-names-peter-han-president-of-intelligent-spaces-group-isg-and-acquires
- date: ''
  title: Acuity Brands Snaps Up AI Accelerator Rockpile Ventures
  url: https://www.mdm.com/news/mergers-acquisitions/acuity-buys-rockpile/
- date: ''
  title: 6 Nuanced Takeaways from Acuity's Boldest Year Yet
  url: https://inside.lighting/news/25-10/6-nuanced-takeaways-acuitys-boldest-year-yet
random_paper: 14
rate_limits:
- limit_count: 0
  name: Acuity Brands Rate Limits
  slug: acuity-brands-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Acuity Brands — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: acuity-brands-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Acuity Brands API Rules
  rule_count: 29
  severity_counts:
    error: 9
    hint: 0
    info: 3
    warn: 17
  slug: acuity-brands-spectral-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 30.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.44
  coverage:
    artifact_dirs: 23
    catalog_earned: 38.4
    catalog_earned_first_party: 0.0
    catalog_gap: 76.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 27.3
    contract_quality: 70.2
    developer_ergonomics: 30.2
    discoverability: 25.0
    operational_transparency: 4.8
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/acuity-brands/acuity-brands-2026-06-20T164408.png
security:
- kind: authentication
  name: Acuity Brands Authentication
  slug: acuity-brands-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Acuity Brands Domain Security
  slug: acuity-brands-domain-security
  summary_line: TLSv1.3 · DMARC
slug: acuity-brands
tags:
- Fortune 1000
website: https://www.acuity-brands.com
---
