---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NOAA CO-OPS Agentic Access
  operation_count: 14
  slug: noaa-co-ops-agentic-access
  summary_line: 14 operations
api_count: 3
apis:
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Benchmarks API from NOAA CO-OPS — 1 operation(s) for benchmarks.
  name: NOAA CO-OPS Benchmarks API
  slug: noaa-co-ops-benchmarks-api
- baseURL: https://api.tidesandcurrents.noaa.gov/api/prod/
  baseurl_source: declared
  description: The Datagetter API from NOAA CO-OPS — 1 operation(s) for datagetter.
  name: NOAA CO-OPS Datagetter API
  slug: noaa-co-ops-datagetter-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Extremewaterlevels API from NOAA CO-OPS — 1 operation(s) for extremewaterlevels.
  name: NOAA CO-OPS Extremewaterlevels API
  slug: noaa-co-ops-extremewaterlevels-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Htf Annual API from NOAA CO-OPS — 1 operation(s) for htf annual.
  name: NOAA CO-OPS Htf Annual API
  slug: noaa-co-ops-htf-annual-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Htf Monthly API from NOAA CO-OPS — 1 operation(s) for htf monthly.
  name: NOAA CO-OPS Htf Monthly API
  slug: noaa-co-ops-htf-monthly-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Htf Projection Decadal API from NOAA CO-OPS — 1 operation(s) for htf projection decadal.
  name: NOAA CO-OPS Htf Projection Decadal API
  slug: noaa-co-ops-htf-projection-decadal-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Peakwaterlevels API from NOAA CO-OPS — 1 operation(s) for peakwaterlevels.
  name: NOAA CO-OPS Peakwaterlevels API
  slug: noaa-co-ops-peakwaterlevels-api
- baseURL: https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi
  baseurl_source: contract
  conformant_ops: 1
  description: The Ports.json API from NOAA CO-OPS — 1 operation(s) for ports.json.
  name: NOAA CO-OPS Ports.json API
  slug: noaa-co-ops-ports-json-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Sealvltrends API from NOAA CO-OPS — 1 operation(s) for sealvltrends.
  name: NOAA CO-OPS Sealvltrends API
  slug: noaa-co-ops-sealvltrends-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Slr Projections API from NOAA CO-OPS — 1 operation(s) for slr projections.
  name: NOAA CO-OPS Slr Projections API
  slug: noaa-co-ops-slr-projections-api
- baseURL: https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi
  baseurl_source: contract
  conformant_ops: 0
  description: NOAA CO-OPS station metadata, sensors, datums, and configuration
  name: NOAA CO-OPS Stations API
  slug: noaa-co-ops-stations-api
- baseURL: https://api.tidesandcurrents.noaa.gov/mdapi/prod/webapi
  baseurl_source: contract
  conformant_ops: 0
  description: The Stations.json API from NOAA CO-OPS — 1 operation(s) for stations.json.
  name: NOAA CO-OPS Stations.json API
  slug: noaa-co-ops-stations-json-api
- baseURL: https://api.tidesandcurrents.noaa.gov/dpapi/prod/webapi
  baseurl_source: contract
  description: The Toptenwaterlevels API from NOAA CO-OPS — 1 operation(s) for toptenwaterlevels.
  name: NOAA CO-OPS Toptenwaterlevels API
  slug: noaa-co-ops-toptenwaterlevels-api
artifact_total: 36
collections:
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks API
  slug: open-noaa-co-ops-benchmarks-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Datagetter API
  slug: open-noaa-co-ops-datagetter-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Extremewaterlevels API
  slug: open-noaa-co-ops-extremewaterlevels-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Htf Annual API
  slug: open-noaa-co-ops-htf-annual-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Htf Monthly API
  slug: open-noaa-co-ops-htf-monthly-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Htf Projection Decadal API
  slug: open-noaa-co-ops-htf-projection-decadal-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Peakwaterlevels API
  slug: open-noaa-co-ops-peakwaterlevels-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Ports.json API
  slug: open-noaa-co-ops-ports-json-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Sealvltrends API
  slug: open-noaa-co-ops-sealvltrends-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Slr Projections API
  slug: open-noaa-co-ops-slr-projections-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Stations API
  slug: open-noaa-co-ops-stations-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Stations.json API
  slug: open-noaa-co-ops-stations-json-api
- collection_type: open
  name: NOAA CO-OPS Data Retrieval Benchmarks Toptenwaterlevels API
  slug: open-noaa-co-ops-toptenwaterlevels-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.noaa.gov/
- group: agent
  href: https://artifacts.apis.io/noaa-co-ops/agentic-access/noaa-co-ops-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/noaa-co-ops-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/noaa-co-ops/security/noaa-co-ops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noaa-co-ops-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://tidesandcurrents.noaa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://tidesandcurrents.noaa.gov/web_services_info.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.noaa.gov/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.noaa.gov/disclaimer
- group: operate
  title: ''
  type: Contact
  url: https://tidesandcurrents.noaa.gov/contact.html
- group: operate
  title: ''
  type: StatusPage
  url: https://tidesandcurrents.noaa.gov/
- group: docs
  href: https://artifacts.apis.io/noaa-co-ops/json-schema/data-point.json
  title: ''
  type: JSONSchema
  url: /json-schema/data-point.json
- group: docs
  href: https://artifacts.apis.io/noaa-co-ops/json-schema/station.json
  title: ''
  type: JSONSchema
  url: /json-schema/station.json
- group: build
  href: https://artifacts.apis.io/noaa-co-ops/examples/water-level-request.json
  title: ''
  type: Examples
  url: /examples/water-level-request.json
- group: build
  href: https://artifacts.apis.io/noaa-co-ops/examples/water-level-response.json
  title: ''
  type: Examples
  url: /examples/water-level-response.json
- group: build
  href: https://artifacts.apis.io/noaa-co-ops/examples/tide-predictions-request.json
  title: ''
  type: Examples
  url: /examples/tide-predictions-request.json
- group: build
  href: https://artifacts.apis.io/noaa-co-ops/examples/station-metadata-response.json
  title: ''
  type: Examples
  url: /examples/station-metadata-response.json
- group: build
  href: https://artifacts.apis.io/noaa-co-ops/examples/sea-level-trend-response.json
  title: ''
  type: Examples
  url: /examples/sea-level-trend-response.json
- group: design
  href: https://artifacts.apis.io/noaa-co-ops/vocabulary/vocabulary.json
  title: ''
  type: Vocabulary
  url: /vocabulary/vocabulary.json
- group: design
  href: https://artifacts.apis.io/noaa-co-ops/json-ld/context.json
  title: ''
  type: JSONLDContext
  url: /json-ld/context.json
- group: design
  href: https://artifacts.apis.io/noaa-co-ops/json-ld/station.json
  title: ''
  type: JSONLD
  url: /json-ld/station.json
created: '2026-06-13'
description: NOAA Center for Operational Oceanographic Products and Services (CO-OPS) provides REST APIs for tides and currents predictions, observed water levels, meteorological data (wind, barometric pressure, air and water temperature), and oceanographic products. The APIs serve real-time and historical data from NOAA observation stations across the United States coastline and Great Lakes.
examples:
- key_count: 3
  name: Sea Level Trend Response
  slug: sea-level-trend-response
- key_count: 3
  name: Station Metadata Response
  slug: station-metadata-response
- key_count: 4
  name: Tide Predictions Request
  slug: tide-predictions-request
- key_count: 4
  name: Water Level Request
  slug: water-level-request
- key_count: 3
  name: Water Level Response
  slug: water-level-response
image: https://tidesandcurrents.noaa.gov/images/noaa-logo.png
json_schemas:
- name: CO-OPS Data Point
  property_count: 9
  slug: data-point
- name: CO-OPS Station
  property_count: 14
  slug: station
layout: provider
modified: '2026-06-13'
name: NOAA CO-OPS
nav: Providers
network: true
overview: 'NOAA CO-OPS publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Benchmarks API, Datagetter API, Extremewaterlevels API, and 10 more. Tagged areas include NOAA, Tides, Currents, Oceanographic, and Water Level.


  The NOAA CO-OPS catalog on APIs.io includes 1 Spectral governance ruleset.


  NOAA CO-OPS''s developer surface includes developer portal, documentation, code examples, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NOAA CO-OPS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: noaa-co-ops-jsonschema-spectral-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 13.3
      score: 12.8
      weight: 0.15
    base: 30.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 23.5
    contract_quality: 53.4
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/noaa-co-ops/noaa-co-ops-2026-06-20T190339.png
security:
- kind: domain-security
  name: NOAA CO-OPS Domain Security
  slug: noaa-co-ops-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: noaa-co-ops
tags:
- NOAA
- Tides
- Currents
- Oceanographic
- Water Level
- Weather
- Predictions
- Government
website: https://www.noaa.gov/
---
