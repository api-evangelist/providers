---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: The EcoStruxure IT Expert API provides programmatic access to data center infrastructure management data. It enables integrations to query locations, devices, alarms, sensors, and measurements from th
  name: EcoStruxure IT Expert API
  slug: ecostruxure-it-expert-api
- description: API providing time series data and alarms access for buildings and equipment monitored by EcoStruxure Facility Expert. Enables facility managers and integrators to retrieve energy measurements, equipm
  name: EcoStruxure Facility Expert Data API
  slug: ecostruxure-facility-expert-api
- description: Provides contextualized energy data from EcoStruxure Energy hubs, including consumption metrics, load profiles, and energy optimization data for buildings and industrial sites.
  name: EcoStruxure Energy Contextualized Data API
  slug: ecostruxure-energy-contextualized-data-api
- description: API providing transformer health analytics and monitoring data. Enables integration of transformer assets into enterprise applications, delivering condition monitoring, diagnostics, and predictive mai
  name: EcoStruxure Transformer Expert Data API
  slug: ecostruxure-transformer-expert-api
- description: Provides access to comprehensive technical data for Schneider Electric products from a single source, including product specifications, technical documentation, and ETIM 10.0 classification data.
  name: Partner Product Catalog API
  slug: partner-product-catalog-api
- description: Provides the date when a required quantity of a product can be delivered to a defined address. Queries Schneider Electric's supply chain for delivery lead times by product reference and delivery locat
  name: Partner Product Availability API
  slug: partner-product-availability-api
- description: Provides real-time access to both public list price and personalized net price for Schneider Electric products based on the partner account and standard commercial discounts.
  name: Partner Net Price API
  slug: partner-net-price-api
- description: Provides current order status, shipment schedule, and list of items for orders associated with a registered buying account. Enables distributors to track order fulfillment in real time.
  name: Partner Order Status API
  slug: partner-order-status-api
- description: A read-only service allowing distributors to retrieve quote-lines based on quotes associated with their accounts. Supports the conversion workflow from quote to order in the partner sales process.
  name: Partner Distributor Quote API
  slug: partner-distributor-quote-api
- description: Retrieves public information about installed product warranty start and end dates by providing a product serial number. Supports asset lifecycle management and warranty tracking for field-installed eq
  name: Partner Installed Product API
  slug: partner-installed-product-api
- description: Provides access to product-related digital assets and visualization services including 360-degree image sets and 3D models for Schneider Electric products.
  name: Partner Product Digital Asset API
  slug: partner-digital-asset-api
artifact_total: 22
common:
- group: commercial
  href: https://artifacts.apis.io/schneider-electric-exchange/plans/schneider-electric-exchange-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schneider-electric-exchange-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/schneider-electric-exchange/rate-limits/schneider-electric-exchange-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/schneider-electric-exchange-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/schneider-electric-exchange/finops/schneider-electric-exchange-finops.yml
  title: ''
  type: FinOps
  url: finops/schneider-electric-exchange-finops.yml
- group: auth
  href: https://artifacts.apis.io/schneider-electric-exchange/security/schneider-electric-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schneider-electric-exchange-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://devportal.exchange.se.com/
- group: company
  title: ''
  type: Website
  url: https://exchange.se.com/develop
- group: start
  title: ''
  type: Partner Portal
  url: https://api-explorer.se.com/en
- group: operate
  title: ''
  type: Community
  url: https://community.se.com/t5/EcoStruxure-IT-Expert-API/tkb-p/ecostruxure-it-expert-api
- group: docs
  title: ''
  type: Documentation
  url: https://exchange.se.com/develop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/schneider-electric-exchange/
- group: design
  title: ''
  type: JSONStructure
  url: https://raw.githubusercontent.com/api-evangelist/schneider-electric-exchange/refs/heads/main/json-structure/schneider-electric-exchange-api-structure.json
- group: design
  title: ''
  type: JSONLD
  url: https://raw.githubusercontent.com/api-evangelist/schneider-electric-exchange/refs/heads/main/json-ld/schneider-electric-exchange-context.jsonld
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/schneider-electric-exchange/refs/heads/main/vocabulary/schneider-electric-exchange-vocabulary.yml
- group: build
  title: ''
  type: Examples
  url: https://raw.githubusercontent.com/api-evangelist/schneider-electric-exchange/refs/heads/main/examples/ecostruxure-it-get-devices-example.json
created: '2026-03-16'
description: Schneider Electric Exchange is a developer platform providing APIs for EcoStruxure energy management, building automation, industrial IoT, and commerce partner integrations. The Exchange platform enables partners and developers to build integrations with Schneider Electric products and services. APIs span EcoStruxure data services (IT Expert, Facility Expert, Transformer Expert, Energy Contextualized Data) and Partner Commerce APIs for product catalog, inventory, pricing, orders, quotes, and marketplace integrations. Authentication uses OAuth 2.0 with client credentials for Partner APIs and subscription-based API keys for EcoStruxure data APIs.
examples:
- key_count: 7
  name: Ecostruxure It Get Devices Example
  slug: ecostruxure-it-get-devices-example
- key_count: 7
  name: Partner Get Product Availability Example
  slug: partner-get-product-availability-example
finops:
- has_sources: false
  method: generated
  name: Schneider Electric Exchange Finops
  primary_unit: request
  service_category: API
  slug: schneider-electric-exchange-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/schneider-electric-exchange.png
json_schemas:
- name: EcoStruxure IT Device
  property_count: 13
  slug: ecostruxure-it-device
- name: Schneider Electric Partner Product
  property_count: 10
  slug: partner-product
json_structures:
- name: Schneider Electric Exchange Api Structure
  property_count: 0
  slug: schneider-electric-exchange-api-structure
jsonld:
- class_count: 32
  name: Schneider Electric Exchange Context
  property_count: 3
  slug: schneider-electric-exchange-context
layout: provider
modified: '2026-05-02'
name: Schneider Electric Exchange
nav: Providers
network: true
overview: 'Schneider Electric Exchange is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Building Automation, Commerce APIs, Eco Struxure, Energy Management, and Industrial IoT.


  The Schneider Electric Exchange catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Schneider Electric Exchange''s developer surface includes developer portal, documentation, code examples, and 11 more developer resources.'
plans:
- name: Schneider Electric Exchange Plans Pricing
  plan_count: 3
  slug: schneider-electric-exchange-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Schneider Electric Exchange Rate Limits
  slug: schneider-electric-exchange-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Schneider Electric Exchange — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: schneider-electric-exchange-jsonschema-spectral-rules
score:
  band: emerging
  composite: 23.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.97
      facet: regulatory
      mean: 13.2
      score: 6.7
      weight: 0.15
    base: 24.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.59
  coverage:
    artifact_dirs: 13
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 23.5
    contract_quality: 29.0
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 23.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/schneider-electric-exchange/schneider-electric-exchange-2026-06-20T193528.png
security:
- kind: domain-security
  name: Schneider Electric Exchange Domain Security
  slug: schneider-electric-exchange-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: schneider-electric-exchange
tags:
- Building Automation
- Commerce APIs
- Eco Struxure
- Energy Management
- Industrial IoT
- Schneider Electric
website: https://exchange.se.com/develop
---
