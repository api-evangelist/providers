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
  score: 19.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sound Transit Agentic Access
  operation_count: 20
  slug: sound-transit-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: Transit agency information and coverage
  name: Sound Transit Agencies API
  slug: sound-transit-agencies-api
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: Real-time and scheduled arrival/departure information
  name: Sound Transit Arrivals And Departures API
  slug: sound-transit-arrivals-and-departures-api
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: Route definitions and schedules
  name: Sound Transit Routes API
  slug: sound-transit-routes-api
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: Stop locations and schedules
  name: Sound Transit Stops API
  slug: sound-transit-stops-api
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: System utilities and configuration
  name: Sound Transit System API
  slug: sound-transit-system-api
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: Trip details and active vehicle positions
  name: Sound Transit Trips API
  slug: sound-transit-trips-api
- baseURL: https://api.pugetsound.onebusaway.org/api/where
  baseurl_source: declared
  description: Active vehicle locations and assignments
  name: Sound Transit Vehicles API
  slug: sound-transit-vehicles-api
artifact_total: 27
collections:
- collection_type: open
  name: Sound Transit OneBusAway Agencies API
  slug: open-sound-transit-agencies-api
- collection_type: open
  name: Sound Transit OneBusAway Agencies Arrivals And Departures API
  slug: open-sound-transit-arrivals-and-departures-api
- collection_type: open
  name: Sound Transit OneBusAway API
  slug: open-sound-transit-onebusaway
- collection_type: open
  name: Sound Transit OneBusAway Agencies Routes API
  slug: open-sound-transit-routes-api
- collection_type: open
  name: Sound Transit OneBusAway Agencies Stops API
  slug: open-sound-transit-stops-api
- collection_type: open
  name: Sound Transit OneBusAway Agencies System API
  slug: open-sound-transit-system-api
- collection_type: open
  name: Sound Transit OneBusAway Agencies Trips API
  slug: open-sound-transit-trips-api
- collection_type: open
  name: Sound Transit OneBusAway Agencies Vehicles API
  slug: open-sound-transit-vehicles-api
common:
- group: other
  href: https://artifacts.apis.io/sound-transit/capabilities/sound-transit-capability-edges.yml
  title: Sound Transit Business Capability Map
  type: CapabilityMap
  url: capabilities/sound-transit-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/sound-transit/plans/sound-transit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sound-transit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sound-transit/rate-limits/sound-transit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sound-transit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sound-transit/finops/sound-transit-finops.yml
  title: ''
  type: FinOps
  url: finops/sound-transit-finops.yml
- group: agent
  href: https://artifacts.apis.io/sound-transit/agentic-access/sound-transit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sound-transit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sound-transit/security/sound-transit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sound-transit-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SoundTransit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sound-transit
- group: start
  title: ''
  type: Portal
  url: https://www.soundtransit.org/help-contacts/business-information/open-transit-data-otd
- group: company
  title: ''
  type: Website
  url: https://www.soundtransit.org/
- group: other
  title: ''
  type: GTFS Static Feeds
  url: https://www.soundtransit.org/help-contacts/business-information/open-transit-data-otd/otd-downloads
- group: other
  title: ''
  type: GTFS-RT Service Alerts (Protocol Buffers)
  url: https://s3.amazonaws.com/st-service-alerts-prod/alerts.pb
- group: other
  title: ''
  type: GTFS-RT Service Alerts (JSON)
  url: https://s3.amazonaws.com/st-service-alerts-prod/alerts_pb.json
- group: other
  title: ''
  type: Transitland Feed
  url: https://www.transit.land/feeds/f-c23-soundtransit
- group: other
  title: ''
  type: OneBusAway
  url: https://onebusaway.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soundtransit.org/help-contacts/business-information/open-transit-data-otd/transit-data-terms-use
- group: auth
  title: ''
  type: API Key Request
  url: mailto:oba_api_key@soundtransit.org
- group: operate
  title: ''
  type: Support
  url: mailto:open_transit_data@soundtransit.org
- group: commercial
  title: ''
  type: Trip Planner
  url: https://tripplanner.kingcounty.gov/
- group: other
  title: ''
  type: Real-Time Coverage
  url: https://www.soundtransit.org/help-contacts/business-information/open-transit-data-otd
- group: commercial
  href: https://artifacts.apis.io/sound-transit/terms/sound-transit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sound-transit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sound-transit/eligibility/sound-transit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sound-transit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sound-transit/data-license/sound-transit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sound-transit-data-license.yml
created: '2026-03-16'
description: Sound Transit is a regional transit authority serving the Seattle-Puget Sound area of Washington State, operating light rail, commuter rail, and express bus services. The Sound Transit Open Transit Data (OTD) program provides GTFS static and real-time data feeds, OneBusAway API access, and GTFS-RT service alerts for transit application developers and researchers.
examples:
- key_count: 2
  name: Sound Transit Get Arrivals Example
  slug: sound-transit-get-arrivals-example
finops:
- has_sources: false
  method: generated
  name: Sound Transit Finops
  primary_unit: request
  service_category: API
  slug: sound-transit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sound-transit.png
json_schemas:
- name: Sound Transit Arrival And Departure
  property_count: 14
  slug: sound-transit-arrival
- name: Sound Transit Stop
  property_count: 9
  slug: sound-transit-stop
json_structures:
- name: Sound Transit Arrivals Structure
  property_count: 0
  slug: sound-transit-arrivals-structure
jsonld:
- class_count: 7
  name: Sound Transit Context
  property_count: 15
  slug: sound-transit-context
layout: provider
modified: '2026-05-19'
name: Sound Transit
nav: Providers
network: true
overview: 'Sound Transit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agencies API, Arrivals And Departures API, Routes API, and 4 more. Tagged areas include Transit, Transportation, GTFS, Real-Time, and Public Transit.


  The Sound Transit catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sound Transit''s developer surface includes developer portal, support, and 21 more developer resources.'
plans:
- name: Sound Transit Plans Pricing
  plan_count: 3
  slug: sound-transit-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 5
  name: Sound Transit Rate Limits
  slug: sound-transit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sound Transit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sound-transit-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Sound Transit API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 7
  slug: sound-transit-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 13.3
      score: 10.6
      weight: 0.15
    base: 34.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.35
  coverage:
    artifact_dirs: 22
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sound-transit/sound-transit-2026-06-20T194217.png
security:
- kind: domain-security
  name: Sound Transit Domain Security
  slug: sound-transit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sound-transit
tags:
- Transit
- Transportation
- GTFS
- Real-Time
- Public Transit
- Government
- Seattle
website: https://www.soundtransit.org/
---
