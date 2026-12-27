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
  name: Danish Meteorological Institutes Agentic Access
  operation_count: 5
  slug: danish-meteorological-institutes-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://opendataapi.dmi.dk/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Quality-checked climate data at multiple aggregation levels.
  name: Danish Meteorological Institutes Climate Data API
  phrasing_intents:
  - id: listClimateStationValues
    intent: List climate station values
    question: What temperature and precipitation did a DMI weather station record?
  phrasing_ops: 1
  slug: danish-meteorological-institutes-climatedata-api
- baseURL: https://opendataapi.dmi.dk/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Lightning strike observations.
  name: Danish Meteorological Institutes Lightning Data API
  phrasing_intents:
  - id: listLightningObservations
    intent: List lightning strike observations
    question: Where were lightning strikes detected in the DMI area?
  phrasing_ops: 1
  slug: danish-meteorological-institutes-lightningdata-api
- baseURL: https://opendataapi.dmi.dk/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Raw weather observations from Danish and Greenlandic stations.
  name: Danish Meteorological Institutes Met Obs API
  phrasing_intents:
  - id: listMetObservations
    intent: List weather observations from stations
    question: What temperature and wind speed were recorded at a weather station on a given day?
  - id: listMetStations
    intent: List weather stations
    question: Which weather stations are located in a given bounding box?
  phrasing_ops: 2
  slug: danish-meteorological-institutes-metobs-api
- baseURL: https://opendataapi.dmi.dk/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Sea-level and water-temperature observations.
  name: Danish Meteorological Institutes Ocean Obs API
  phrasing_intents:
  - id: listOceanObservations
    intent: List sea-level and water-temperature observations
    question: Can I get sea-level and water-temperature readings from a buoy?
  phrasing_ops: 1
  slug: danish-meteorological-institutes-oceanobs-api
artifact_total: 21
collections:
- collection_type: open
  name: DMI Open Data climateData API
  slug: open-danish-meteorological-institutes-climatedata-api
- collection_type: open
  name: DMI Open Data climateData lightningData API
  slug: open-danish-meteorological-institutes-lightningdata-api
- collection_type: open
  name: DMI Open Data climateData metObs API
  slug: open-danish-meteorological-institutes-metobs-api
- collection_type: open
  name: DMI Open Data climateData oceanObs API
  slug: open-danish-meteorological-institutes-oceanobs-api
- collection_type: open
  name: DMI Open Data API
  slug: open-dmi-open-data-api
common:
- group: other
  href: https://artifacts.apis.io/danish-meteorological-institutes/capabilities/danish-meteorological-institutes-capability-edges.yml
  title: Danish Meteorological Institutes Business Capability Map
  type: CapabilityMap
  url: capabilities/danish-meteorological-institutes-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/danish-meteorological-institutes/plans/danish-meteorological-institutes-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/danish-meteorological-institutes-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/danish-meteorological-institutes/rate-limits/danish-meteorological-institutes-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/danish-meteorological-institutes-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/danish-meteorological-institutes/finops/danish-meteorological-institutes-finops.yml
  title: ''
  type: FinOps
  url: finops/danish-meteorological-institutes-finops.yml
- group: agent
  href: https://artifacts.apis.io/danish-meteorological-institutes/agentic-access/danish-meteorological-institutes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/danish-meteorological-institutes-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/danish-meteorological-institutes/security/danish-meteorological-institutes-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/danish-meteorological-institutes-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/danish-meteorological-institutes/security/danish-meteorological-institutes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/danish-meteorological-institutes-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/danish-meteorological-institutes/authentication/danish-meteorological-institutes-authentication.yml
  title: ''
  type: Authentication
  url: authentication/danish-meteorological-institutes-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dmi-danmarks-meteorologiske-institut
- group: company
  title: ''
  type: Website
  url: https://www.dmi.dk/
- group: start
  title: ''
  type: Open Data Portal
  url: https://opendatadocs.dmi.govcloud.dk/
- group: operate
  title: ''
  type: Open Data FAQ
  url: https://opendatadocs.dmi.govcloud.dk/en/FAQ
- group: other
  title: ''
  type: AWS Open Data
  url: https://registry.opendata.aws/dmi-opendata/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dmidk
- group: design
  href: https://artifacts.apis.io/danish-meteorological-institutes/json-ld/dmi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dmi-context.jsonld
- group: design
  href: https://artifacts.apis.io/danish-meteorological-institutes/vocabulary/dmi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dmi-vocabulary.yml
created: '2025-02-06'
description: The Danish Meteorological Institute is a government agency responsible for providing meteorological and climate services in Denmark. DMI publishes weather observations, climate data, ocean observations, and lightning data through its Open Data API and supplies forecast products via the AWS Open Data registry. The agency operates weather stations, radar systems, and satellites to monitor and forecast weather across Denmark, Greenland, and the Faroe Islands.
finops:
- has_sources: false
  method: generated
  name: Danish Meteorological Institutes Finops
  primary_unit: request
  service_category: API
  slug: danish-meteorological-institutes-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/danish-meteorological-institutes.png
json_schemas:
- name: Observation
  property_count: 4
  slug: observation
- name: Station
  property_count: 4
  slug: station
jsonld:
- class_count: 2
  name: Dmi Context
  property_count: 8
  slug: dmi-context
layout: provider
modified: '2026-05-19'
name: Danish Meteorological Institutes
nav: Providers
network: true
overview: 'Danish Meteorological Institutes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Climate Data API, Lightning Data API, Met Obs API, and 1 more. Tagged areas include Climate, Environment, Lightning, Meteorological, and Ocean.


  The Danish Meteorological Institutes catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Danish Meteorological Institutes'' developer surface includes authentication and 15 more developer resources.'
plans:
- name: Danish Meteorological Institutes Plans Pricing
  plan_count: 3
  slug: danish-meteorological-institutes-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Danish Meteorological Institutes Rate Limits
  slug: danish-meteorological-institutes-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Danish Meteorological Institutes — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: danish-meteorological-institutes-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 46
  extends:
  - spectral:oas
  name: Danish Meteorological Institutes — dmi open data api rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: dmi-open-data-api-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.3
      score: 24.6
      weight: 0.15
    base: 29.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.0
    catalog_earned_first_party: 0.0
    catalog_gap: 49.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 63.7
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/danish-meteorological-institutes/danish-meteorological-institutes-2026-06-20T175450.png
security:
- kind: authentication
  name: Danish Meteorological Institutes Authentication
  slug: danish-meteorological-institutes-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Danish Meteorological Institutes Domain Security
  slug: danish-meteorological-institutes-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Danish Meteorological Institutes Vulnerability Disclosure
  slug: danish-meteorological-institutes-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: danish-meteorological-institutes
tags:
- Climate
- Environment
- Lightning
- Meteorological
- Ocean
- Open Data
- Weather
website: https://www.dmi.dk/
---
