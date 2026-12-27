---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: National Renewable Energy Laboratory Agentic Access
  operation_count: 5
  slug: national-renewable-energy-laboratory-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- description: Locate alternative fuel stations across the United States with filters for fuel type, location, status, and access.
  name: Alternative Fuel Stations
  slug: alternative-fuel-stations
- description: Estimate the energy production and cost of grid-connected photovoltaic energy systems for any location.
  name: PVWatts
  slug: pvwatts
- description: Average commercial, industrial, and residential utility rates by US location.
  name: Utility Rates
  slug: utility-rates
- description: Average direct normal, global horizontal, and tilt at latitude irradiance for a US location.
  name: Solar Resource Data
  slug: solar-resource-data
- baseURL: https://developer.nrel.gov/api/
  baseurl_source: declared
  description: The Alt Fuel Stations API from National Renewable Energy Laboratory — 2 operation(s) for alt fuel stations.
  name: National Renewable Energy Laboratory Alt Fuel Stations API
  slug: national-renewable-energy-laboratory-alt-fuel-stations-api
- baseURL: https://developer.nrel.gov/api/
  baseurl_source: declared
  description: The Pvwatts API from National Renewable Energy Laboratory — 1 operation(s) for pvwatts.
  name: National Renewable Energy Laboratory Pvwatts API
  slug: national-renewable-energy-laboratory-pvwatts-api
- baseURL: https://developer.nrel.gov/api/
  baseurl_source: declared
  description: The Solar API from National Renewable Energy Laboratory — 1 operation(s) for solar.
  name: National Renewable Energy Laboratory Solar API
  slug: national-renewable-energy-laboratory-solar-api
- baseURL: https://developer.nrel.gov/api/
  baseurl_source: declared
  description: The Utility Rates API from National Renewable Energy Laboratory — 1 operation(s) for utility rates.
  name: National Renewable Energy Laboratory Utility Rates API
  slug: national-renewable-energy-laboratory-utility-rates-api
artifact_total: 19
collections:
- collection_type: open
  name: NREL Developer Network APIs Alt Fuel Stations API
  slug: open-national-renewable-energy-laboratory-alt-fuel-stations-api
- collection_type: open
  name: NREL Developer Network APIs Alt Fuel Stations Pvwatts API
  slug: open-national-renewable-energy-laboratory-pvwatts-api
- collection_type: open
  name: NREL Developer Network APIs Alt Fuel Stations Solar API
  slug: open-national-renewable-energy-laboratory-solar-api
- collection_type: open
  name: NREL Developer Network APIs Alt Fuel Stations Utility Rates API
  slug: open-national-renewable-energy-laboratory-utility-rates-api
- collection_type: open
  name: NREL Developer Network APIs
  slug: open-national-renewable-energy-laboratory
common:
- group: commercial
  href: https://artifacts.apis.io/national-renewable-energy-laboratory/plans/national-renewable-energy-laboratory-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-renewable-energy-laboratory-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/national-renewable-energy-laboratory/rate-limits/national-renewable-energy-laboratory-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/national-renewable-energy-laboratory-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/national-renewable-energy-laboratory/finops/national-renewable-energy-laboratory-finops.yml
  title: ''
  type: FinOps
  url: finops/national-renewable-energy-laboratory-finops.yml
- group: agent
  href: https://artifacts.apis.io/national-renewable-energy-laboratory/agentic-access/national-renewable-energy-laboratory-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/national-renewable-energy-laboratory-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/national-renewable-energy-laboratory/authentication/national-renewable-energy-laboratory-authentication.yml
  title: ''
  type: Authentication
  url: authentication/national-renewable-energy-laboratory-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NREL
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-renewable-energy-laboratory
- group: company
  title: ''
  type: Website
  url: https://www.nrel.gov/
- group: start
  title: ''
  type: Portal
  url: https://developer.nrel.gov/
- group: start
  title: ''
  type: Signup
  url: https://developer.nrel.gov/signup/
created: '2025-05-02'
description: The National Renewable Energy Laboratory (NREL) developer network provides a catalog of public APIs that give developers access to renewable energy, alternative fuel, electricity, building, climate, solar, wind, and transportation data and analysis services produced by NREL.
finops:
- has_sources: true
  method: generated
  name: National Renewable Energy Laboratory Finops
  primary_unit: ''
  service_category: Open Data / Public Sector / Energy
  slug: national-renewable-energy-laboratory-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-renewable-energy-laboratory.png
layout: provider
modified: '2026-05-19'
name: National Renewable Energy Laboratory
nav: Providers
network: true
overview: 'National Renewable Energy Laboratory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Alt Fuel Stations API, Pvwatts API, Solar API, and 5 more. Tagged areas include Energy, Renewable Energy, Federal Government, Climate, and Research.


  The National Renewable Energy Laboratory catalog on APIs.io includes 1 Spectral governance ruleset.


  National Renewable Energy Laboratory''s developer surface includes authentication, developer portal, signup flow, and 7 more developer resources.'
plans:
- name: National Renewable Energy Laboratory Plans Pricing
  plan_count: 2
  slug: national-renewable-energy-laboratory-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: National Renewable Energy Laboratory Rate Limits
  slug: national-renewable-energy-laboratory-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: National Renewable Energy Laboratory API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: national-renewable-energy-laboratory-rules
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.24
      facet: regulatory
      mean: 13.2
      score: 4.9
      weight: 0.15
    base: 29.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.07
  coverage:
    artifact_dirs: 13
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 45.7
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 11.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 4.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: National Renewable Energy Laboratory Authentication
  slug: national-renewable-energy-laboratory-authentication
  summary_line: apiKey · 1 scheme
slug: national-renewable-energy-laboratory
tags:
- Energy
- Renewable Energy
- Federal Government
- Climate
- Research
website: https://www.nrel.gov/
---
