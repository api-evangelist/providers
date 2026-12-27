---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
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
    auth_clarity: false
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
  score: 24.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: FuelEconomy.gov Agentic Access
  operation_count: 12
  slug: fueleconomy-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://www.fueleconomy.gov/ws/rest
  baseurl_source: declared
  description: EPA tailpipe emissions data per vehicle
  name: FuelEconomy.gov Emissions API
  slug: fueleconomy-emissions-api
- baseURL: https://www.fueleconomy.gov/ws/rest
  baseurl_source: declared
  conformant_ops: 0
  description: Current US fuel prices used by the FuelEconomy.gov platform
  name: FuelEconomy.gov Fuel Prices API
  slug: fueleconomy-fuel-prices-api
- baseURL: https://www.fueleconomy.gov/ws/rest
  baseurl_source: declared
  conformant_ops: 0
  description: Navigation menus for year/make/model vehicle lookup
  name: FuelEconomy.gov Menus API
  slug: fueleconomy-menus-api
- baseURL: https://www.fueleconomy.gov/ws/rest
  baseurl_source: declared
  description: Community-contributed real-world MPG data
  name: FuelEconomy.gov User MPG API
  slug: fueleconomy-user-mpg-api
- baseURL: https://www.fueleconomy.gov/ws/rest
  baseurl_source: declared
  conformant_ops: 0
  description: Navigation menus for community MPG data lookup
  name: FuelEconomy.gov User MPG Menus API
  slug: fueleconomy-user-mpg-menus-api
- baseURL: https://www.fueleconomy.gov/ws/rest
  baseurl_source: declared
  description: Retrieve EPA fuel economy and specifications for specific vehicles
  name: FuelEconomy.gov Vehicles API
  slug: fueleconomy-vehicles-api
artifact_total: 23
collections:
- collection_type: open
  name: Fuel Economy Web Services Emissions API
  slug: open-fueleconomy-emissions-api
- collection_type: open
  name: Fuel Economy Web Services Emissions Fuel Prices API
  slug: open-fueleconomy-fuel-prices-api
- collection_type: open
  name: Fuel Economy Web Services Emissions Menus API
  slug: open-fueleconomy-menus-api
- collection_type: open
  name: Fuel Economy Web Services Emissions User MPG API
  slug: open-fueleconomy-user-mpg-api
- collection_type: open
  name: Fuel Economy Web Services Emissions User MPG Menus API
  slug: open-fueleconomy-user-mpg-menus-api
- collection_type: open
  name: Fuel Economy Web Services Emissions Vehicles API
  slug: open-fueleconomy-vehicles-api
common:
- group: other
  href: https://artifacts.apis.io/fueleconomy/capabilities/fueleconomy-capability-edges.yml
  title: FuelEconomy.gov Business Capability Map
  type: CapabilityMap
  url: capabilities/fueleconomy-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fueleconomy/agentic-access/fueleconomy-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fueleconomy-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fueleconomy/security/fueleconomy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fueleconomy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fueleconomy.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fueleconomy.gov/feg/ws/index.shtml
- group: other
  title: ''
  type: DataDownload
  url: https://www.fueleconomy.gov/feg/download.shtml
- group: other
  title: ''
  type: Widgets
  url: https://www.fueleconomy.gov/widgets/
- group: company
  title: ''
  type: Newsletter
  url: mailto:FuelEconomyNews-join@elist.ornl.gov
- group: commercial
  href: https://artifacts.apis.io/fueleconomy/plans/fueleconomy-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fueleconomy-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fueleconomy/rate-limits/fueleconomy-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fueleconomy-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fueleconomy/finops/fueleconomy-finops.yml
  title: ''
  type: FinOps
  url: finops/fueleconomy-finops.yml
created: '2026-06-13'
description: US Department of Energy REST API providing official EPA fuel economy ratings, vehicle specifications, CO2 emissions data, and energy cost comparisons for all model years from 1984 to present. Administered by Oak Ridge National Laboratory for the DOE and EPA, the API offers free, unauthenticated access to vehicle lookup menus, per-vehicle MPG records, emissions data, current fuel prices, and community-contributed real-world fuel economy data.
finops:
- has_sources: false
  method: generated
  name: FuelEconomy.gov Finops
  primary_unit: ''
  service_category: ''
  slug: fueleconomy-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fueleconomy.png
json_schemas:
- name: FuelPrices
  property_count: 8
  slug: fuel-prices
- name: MenuItems
  property_count: 1
  slug: menu-items
- name: Vehicle
  property_count: 65
  slug: vehicle
- name: YmpgVehicle
  property_count: 7
  slug: ympg-vehicle
jsonld:
- class_count: 7
  name: Fueleconomy Context
  property_count: 75
  slug: fueleconomy-context
layout: provider
modified: '2026-06-13'
name: FuelEconomy.gov
nav: Providers
network: true
overview: 'FuelEconomy.gov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Emissions API, Fuel Prices API, Menus API, and 3 more. Tagged areas include Fuel Economy, EPA, DOE, Energy, and Vehicles.


  The FuelEconomy.gov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FuelEconomy.gov''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: FuelEconomy.gov Plans Pricing
  plan_count: 1
  slug: fueleconomy-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: FuelEconomy.gov Rate Limits
  slug: fueleconomy-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: FuelEconomy.gov — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fueleconomy-jsonschema-spectral-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 13.3
      score: 8.0
      weight: 0.15
    base: 25.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.51
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 59.2
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 24.5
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
    regime: Government & Public Sector
    regime_id: government
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fueleconomy/fueleconomy-2026-06-20T181604.png
security:
- kind: domain-security
  name: FuelEconomy.gov Domain Security
  slug: fueleconomy-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fueleconomy
tags:
- Fuel Economy
- EPA
- DOE
- Energy
- Vehicles
- Emissions
- CO2
- MPG
- Automotive
- Government
- Open Data
website: https://www.fueleconomy.gov/
---
