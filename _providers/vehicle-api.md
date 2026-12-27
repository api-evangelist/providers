---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    pagination_ratio: na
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
  score: 27.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Vehicle API Agentic Access
  operation_count: 7
  slug: vehicle-api-agentic-access
  summary_line: 7 operations
api_count: 7
apis:
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: Dealer vehicle inventory
  name: Vehicle API Inventory API
  slug: vehicle-api-inventory-api
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: Vehicle manufacturer make data
  name: Vehicle API Makes API
  slug: vehicle-api-makes-api
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: Vehicle photos and videos
  name: Vehicle API Media API
  slug: vehicle-api-media-api
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: Vehicle model information
  name: Vehicle API Models API
  slug: vehicle-api-models-api
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: True Market Value pricing data
  name: Vehicle API Pricing API
  slug: vehicle-api-pricing-api
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: Vehicle technical specifications
  name: Vehicle API Specs API
  slug: vehicle-api-specs-api
- baseURL: https://api.edmunds.com/api
  baseurl_source: spec
  description: Vehicle trim and style configurations
  name: Vehicle API Styles API
  slug: vehicle-api-styles-api
artifact_total: 62
collections:
- collection_type: open
  name: Vehicle API (Edmunds) Inventory API
  slug: open-vehicle-api-inventory-api
- collection_type: open
  name: Vehicle API (Edmunds) Inventory Makes API
  slug: open-vehicle-api-makes-api
- collection_type: open
  name: Vehicle API (Edmunds) Inventory Media API
  slug: open-vehicle-api-media-api
- collection_type: open
  name: Vehicle API (Edmunds) Inventory Models API
  slug: open-vehicle-api-models-api
- collection_type: open
  name: Vehicle API (Edmunds) Inventory Pricing API
  slug: open-vehicle-api-pricing-api
- collection_type: open
  name: Vehicle API (Edmunds) Inventory Specs API
  slug: open-vehicle-api-specs-api
- collection_type: open
  name: Vehicle API (Edmunds) Inventory Styles API
  slug: open-vehicle-api-styles-api
- collection_type: open
  name: Vehicle API (Edmunds)
  slug: open-vehicle-api
common:
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/vehicle-api/overview
- group: commercial
  href: https://artifacts.apis.io/vehicle-api/plans/vehicle-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vehicle-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vehicle-api/rate-limits/vehicle-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vehicle-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vehicle-api/finops/vehicle-api-finops.yml
  title: ''
  type: FinOps
  url: finops/vehicle-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/vehicle-api/agentic-access/vehicle-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vehicle-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vehicle-api/security/vehicle-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vehicle-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vehicle-api/authentication/vehicle-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vehicle-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://developer.edmunds.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.edmunds.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.edmunds.com/api-documentation/vehicle/
- group: auth
  title: ''
  type: Authentication
  url: https://developer.edmunds.com/api-documentation/overview/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.edmunds.com/api-documentation/overview/
- group: operate
  title: ''
  type: Support
  url: https://developer.edmunds.com/support/
- group: design
  href: https://artifacts.apis.io/vehicle-api/rules/vehicle-api-spectral-rules.yml
  title: Vehicle API Spectral Rules
  type: SpectralRules
  url: rules/vehicle-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/vehicle-api/vocabulary/vehicle-api-vocabulary.yml
  title: Vehicle API Vocabulary
  type: Vocabulary
  url: vocabulary/vehicle-api-vocabulary.yml
created: '2025-01-07'
description: The Vehicle API by Edmunds provides comprehensive access to automotive datasets covering vehicle makes, models, trims, specs, media, pricing (TMV), incentives, dealer information, and reviews. Enables developers to build automotive shopping tools, vehicle configurators, and consumer research applications.
examples:
- key_count: 12
  name: Vehicle API Inventory Item Example
  slug: vehicle-api-inventory-item-example
- key_count: 4
  name: Vehicle API Make Example
  slug: vehicle-api-make-example
- key_count: 5
  name: Vehicle API Model Example
  slug: vehicle-api-model-example
- key_count: 4
  name: Vehicle API Model Year Example
  slug: vehicle-api-model-year-example
- key_count: 5
  name: Vehicle API Photo Example
  slug: vehicle-api-photo-example
- key_count: 3
  name: Vehicle API Price Response Example
  slug: vehicle-api-price-response-example
- key_count: 8
  name: Vehicle API Style Example
  slug: vehicle-api-style-example
- key_count: 4
  name: Vehicle API Style Price Example
  slug: vehicle-api-style-price-example
features:
- description: Comprehensive database of vehicle makes, models, and trim levels with OEM specifications, features, and configuration options.
  name: Vehicle Make and Model Data
- description: Edmunds TMV pricing data including new vehicle suggested retail, invoice prices, and used vehicle values by condition and mileage.
  name: True Market Value Pricing
- description: Photo and video assets for vehicle makes, models, and trims including exterior, interior, color swatch, and 360-degree images.
  name: Vehicle Media
- description: Real-time dealer inventory search with make, model, year, zip code, radius, and price range filtering.
  name: Dealer Inventory
- description: Manufacturer incentives, rebates, financing offers, and lease programs by vehicle, region, and customer type.
  name: Incentives and Rebates
- description: Edmunds editorial reviews and consumer ratings for vehicle models including performance, comfort, value, and reliability scores.
  name: Vehicle Reviews and Ratings
finops:
- has_sources: false
  method: generated
  name: Vehicle API Finops
  primary_unit: request
  service_category: API
  slug: vehicle-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vehicle-api.png
integrations:
- description: Cross-reference vehicle listings with AutoTrader inventory using Edmunds vehicle identifiers and specs for consistent data.
  name: AutoTrader
- description: Combine Edmunds vehicle data with Cars.com listings for enriched consumer shopping experiences.
  name: Cars.com
- description: Integrate vehicle specs and pricing into Salesforce, CDK, and Reynolds and Reynolds dealer management systems.
  name: Dealer CRM Systems
json_schemas:
- name: InventoryItem
  property_count: 12
  slug: vehicle-api-inventory-item
- name: InventoryResponse
  property_count: 4
  slug: vehicle-api-inventory-response
- name: Make
  property_count: 4
  slug: vehicle-api-make
- name: Model
  property_count: 5
  slug: vehicle-api-model
- name: ModelYear
  property_count: 4
  slug: vehicle-api-model-year
- name: PhotoListResponse
  property_count: 2
  slug: vehicle-api-photo-list-response
- name: Photo
  property_count: 5
  slug: vehicle-api-photo
- name: PriceResponse
  property_count: 3
  slug: vehicle-api-price-response
- name: StylePrice
  property_count: 4
  slug: vehicle-api-style-price
- name: Style
  property_count: 8
  slug: vehicle-api-style
json_structures:
- name: Vehicle API Inventory Item Structure
  property_count: 12
  slug: vehicle-api-inventory-item-structure
- name: Vehicle API Make Structure
  property_count: 4
  slug: vehicle-api-make-structure
- name: Vehicle API Model Structure
  property_count: 5
  slug: vehicle-api-model-structure
- name: Vehicle API Model Year Structure
  property_count: 4
  slug: vehicle-api-model-year-structure
- name: Vehicle API Photo Structure
  property_count: 5
  slug: vehicle-api-photo-structure
- name: Vehicle API Price Response Structure
  property_count: 3
  slug: vehicle-api-price-response-structure
- name: Vehicle API Style Price Structure
  property_count: 4
  slug: vehicle-api-style-price-structure
- name: Vehicle API Style Structure
  property_count: 8
  slug: vehicle-api-style-structure
layout: provider
modified: '2026-05-19'
name: Vehicle API
nav: Providers
network: true
overview: 'Vehicle API is listed with 7 APIs on the [APIs.io](https://apis.io/) network, including Inventory API, Makes API, Media API, and 4 more. Tagged areas include Automotive, Cars, Edmunds, Pricing, and Vehicles.


  The Vehicle API catalog on APIs.io includes 2 Spectral governance rulesets.


  Vehicle API''s developer surface includes authentication, developer portal, documentation, getting-started guide, support, and 10 more developer resources.'
plans:
- name: Vehicle API Plans Pricing
  plan_count: 3
  slug: vehicle-api-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: Vehicle API Rate Limits
  slug: vehicle-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vehicle API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vehicle-api-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Vehicle API API Rules
  rule_count: 30
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 14
  slug: vehicle-api-spectral-rules
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 27.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.4
    catalog_earned_first_party: 0.0
    catalog_gap: 59.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 24.4
    developer_ergonomics: 50.0
    discoverability: 62.5
    operational_transparency: 7.1
  previous_composite: 27.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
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
screenshot: https://apis.io/screenshots/vehicle-api/vehicle-api-2026-06-20T200854.png
security:
- kind: authentication
  name: Vehicle API Authentication
  slug: vehicle-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Vehicle API Domain Security
  slug: vehicle-api-domain-security
  summary_line: TLSv1.3 · DMARC
slug: vehicle-api
tags:
- Automotive
- Cars
- Edmunds
- Pricing
- Vehicles
use_cases:
- description: Build vehicle search and comparison tools that let consumers filter by make, model, year, price, and features with TMV pricing guidance.
  name: Automotive Shopping Tools
- description: Power dealer websites and CRM systems with accurate vehicle specs, pricing, and inventory data synced from Edmunds.
  name: Dealer Management Systems
- description: Enable consumers to build and price vehicles with available trims, packages, options, and colors with live pricing calculations.
  name: Vehicle Configurator
- description: Integrate used vehicle pricing into trade-in calculators, appraisal tools, and consumer value estimators using TMV data.
  name: Used Car Valuation
website: https://developer.edmunds.com/
---
