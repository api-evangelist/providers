---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    error_semantics: verified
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
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NASA FIRMS Agentic Access
  operation_count: 6
  slug: nasa-firms-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://firms.modaps.eosdis.nasa.gov
  baseurl_source: spec
  description: Active fire hotspot detections within a bounding box area
  name: NASA FIRMS Area Fire Detections API
  slug: nasa-firms-area-fire-detections-api
- baseURL: https://firms.modaps.eosdis.nasa.gov
  baseurl_source: spec
  description: Check which dates have Standard Processing or Near Real-Time data
  name: NASA FIRMS Data Availability API
  slug: nasa-firms-data-availability-api
- baseURL: https://firms.modaps.eosdis.nasa.gov
  baseurl_source: spec
  description: KMZ files containing color-coded fire footprint polygons by region
  name: NASA FIRMS KML Fire Footprints API
  slug: nasa-firms-kml-fire-footprints-api
- baseURL: https://firms.modaps.eosdis.nasa.gov
  baseurl_source: spec
  description: Identify dates with absent satellite fire detection data
  name: NASA FIRMS Missing Data API
  slug: nasa-firms-missing-data-api
artifact_total: 21
collections:
- collection_type: open
  name: NASA FIRMS Area Fire Detections API
  slug: open-nasa-firms-area-fire-detections-api
- collection_type: open
  name: NASA FIRMS Area Fire Detections Data Availability API
  slug: open-nasa-firms-data-availability-api
- collection_type: open
  name: NASA FIRMS Area Fire Detections KML Fire Footprints API
  slug: open-nasa-firms-kml-fire-footprints-api
- collection_type: open
  name: NASA FIRMS Area Fire Detections Missing Data API
  slug: open-nasa-firms-missing-data-api
common:
- group: design
  href: https://artifacts.apis.io/nasa-firms/rules/nasa-firms-rules.yml
  title: ''
  type: Spectral
  url: rules/nasa-firms-rules.yml
- group: design
  href: https://artifacts.apis.io/nasa-firms/rules/nasa-firms-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/nasa-firms-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/nasa-firms/json-ld/nasa-firms-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nasa-firms-context.jsonld
- group: design
  href: https://artifacts.apis.io/nasa-firms/errors/nasa-firms-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nasa-firms-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nasa-firms/conformance/nasa-firms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nasa-firms-conformance.yml
- group: other
  href: https://artifacts.apis.io/nasa-firms/hosts/nasa-firms-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nasa-firms-hosts.yml
- group: agent
  href: https://artifacts.apis.io/nasa-firms/agentic-access/nasa-firms-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nasa-firms-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/nasa-firms/security/nasa-firms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nasa-firms-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firms.modaps.eosdis.nasa.gov/
- group: docs
  title: ''
  type: Documentation
  url: https://firms.modaps.eosdis.nasa.gov/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://firms.modaps.eosdis.nasa.gov/api/area/
- group: auth
  title: ''
  type: Authentication
  url: https://firms.modaps.eosdis.nasa.gov/api/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/nasa
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.earthdata.nasa.gov/engage/open-data-services-and-software/data-and-information-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://firms.modaps.eosdis.nasa.gov/api/
- group: company
  title: ''
  type: Blog
  url: https://earthdata.nasa.gov/
- group: commercial
  href: https://artifacts.apis.io/nasa-firms/plans/nasa-firms-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nasa-firms-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/nasa-firms/rate-limits/nasa-firms-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nasa-firms-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nasa-firms/finops/nasa-firms-finops.yml
  title: ''
  type: FinOps
  url: finops/nasa-firms-finops.yml
- group: design
  href: https://artifacts.apis.io/nasa-firms/vocabulary/nasa-firms-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nasa-firms-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nasa-firms/json-ld/nasa-firms-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/nasa-firms-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/nasa-firms/terms/nasa-firms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nasa-firms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nasa-firms/eligibility/nasa-firms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nasa-firms-eligibility.yml
coverage:
  checked: '2026-12-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known endpoints and documentation pages.
  evidence:
  - status: 200
    url: https://firms.modaps.eosdis.nasa.gov/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-13'
description: NASA Fire Information for Resource Management System (FIRMS) REST API providing near-real-time satellite fire detections globally from MODIS (Terra/Aqua), VIIRS (S-NPP, NOAA-20, NOAA-21), and LANDSAT instruments. Data is available within 3 hours of satellite observation worldwide, with Ultra Real-Time detections available within 60 seconds for the US and Canada. Supports area-based bounding box queries, KML fire footprints by region, data availability checks, and missing data identification. Free MAP_KEY registration required.
examples:
- key_count: 5
  name: Area Fire Detections Request
  slug: area-fire-detections-request
- key_count: 5
  name: Data Availability Request
  slug: data-availability-request
- key_count: 5
  name: Kml Fire Footprints Request
  slug: kml-fire-footprints-request
finops:
- has_sources: false
  method: generated
  name: NASA FIRMS Finops
  primary_unit: ''
  service_category: ''
  slug: nasa-firms-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nasa-firms.png
json_schemas:
- name: Data Availability Record
  property_count: 4
  slug: data-availability
- name: Fire Detection Record
  property_count: 13
  slug: fire-detection
jsonld:
- class_count: 0
  name: Nasa Firms Context
  property_count: 3
  slug: nasa-firms-context
layout: provider
modified: '2026-06-13'
name: NASA FIRMS
nav: Providers
network: true
overview: 'NASA FIRMS publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Area Fire Detections API, Data Availability API, KML Fire Footprints API, and 1 more. Tagged areas include NASA, Fire Detection, Satellite, MODIS, and VIIRS.


  The NASA FIRMS catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  NASA FIRMS''s developer surface includes documentation, getting-started guide, authentication, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: NASA FIRMS Plans Pricing
  plan_count: 2
  slug: nasa-firms-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: NASA FIRMS Rate Limits
  slug: nasa-firms-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: NASA FIRMS — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: nasa-firms-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: NASA FIRMS API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: nasa-firms-rules
score:
  band: developing
  composite: 40.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.75
      facet: regulatory
      mean: 13.3
      score: 18.3
      weight: 0.15
    base: 39.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 59.0
    catalog_earned_first_party: 0.0
    catalog_gap: 56.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 66.0
    developer_ergonomics: 34.9
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/nasa-firms/nasa-firms-2026-06-20T185947.png
security:
- kind: domain-security
  name: NASA FIRMS Domain Security
  slug: nasa-firms-domain-security
  summary_line: TLSv1.2 · HSTS · DNSSEC · DMARC
slug: nasa-firms
tags:
- NASA
- Fire Detection
- Satellite
- MODIS
- VIIRS
- Remote Sensing
- Open Data
- Environmental
- Geospatial
- Science
website: https://firms.modaps.eosdis.nasa.gov/
---
