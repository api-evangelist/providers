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
    pagination_ratio: false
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
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OpenSky Network Agentic Access
  operation_count: 7
  slug: opensky-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: SQL query interface powered by Trino for accessing the full OpenSky historical dataset including state vectors, raw Mode S messages, ADS-C and MLAT data, and flight records. Available to university-af
  name: OpenSky Network Trino Historical Data API
  slug: opensky-network-trino-historical-data-api
- baseURL: https://opensky-network.org/api
  baseurl_source: declared
  description: Endpoints for retrieving flight records including arrivals, departures, and flights by aircraft.
  name: OpenSky Network Flights API
  slug: opensky-flights-api
- baseURL: https://opensky-network.org/api
  baseurl_source: declared
  conformant_ops: 1
  description: Endpoints for retrieving real-time and historical aircraft state vectors (position, velocity, altitude, etc.).
  name: OpenSky Network State Vectors API
  slug: opensky-state-vectors-api
- baseURL: https://opensky-network.org/api
  baseurl_source: declared
  description: Endpoints for retrieving aircraft trajectory tracks with detailed waypoint data.
  name: OpenSky Network Tracks API
  slug: opensky-tracks-api
artifact_total: 26
collections:
- collection_type: open
  name: OpenSky Network REST Flights API
  slug: open-opensky-flights-api
- collection_type: open
  name: OpenSky Network REST Flights State Vectors API
  slug: open-opensky-state-vectors-api
- collection_type: open
  name: OpenSky Network REST Flights Tracks API
  slug: open-opensky-tracks-api
common:
- group: design
  href: https://artifacts.apis.io/opensky/rules/opensky-rules.yml
  title: ''
  type: Spectral
  url: rules/opensky-rules.yml
- group: design
  href: https://artifacts.apis.io/opensky/rules/opensky-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/opensky-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/opensky/json-ld/opensky-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/opensky-context.jsonld
- group: design
  href: https://artifacts.apis.io/opensky/vocabulary/opensky-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/opensky-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/opensky/data-model/opensky-data-model.yml
  title: ''
  type: DataModel
  url: data-model/opensky-data-model.yml
- group: design
  href: https://artifacts.apis.io/opensky/errors/opensky-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/opensky-problem-types.yml
- group: design
  href: https://artifacts.apis.io/opensky/conformance/opensky-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opensky-conformance.yml
- group: other
  href: https://artifacts.apis.io/opensky/hosts/opensky-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opensky-hosts.yml
- group: other
  href: https://artifacts.apis.io/opensky/vendors/opensky-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opensky-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.opensky-network.org/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opensky-network.org/about/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.opensky-network.org/
- group: commercial
  href: https://artifacts.apis.io/opensky/plans/opensky-rest-api.yml
  title: ''
  type: Plans
  url: plans/opensky-rest-api.yml
- group: operate
  href: https://artifacts.apis.io/opensky/rate-limits/opensky-rest-api.yml
  title: ''
  type: RateLimits
  url: rate-limits/opensky-rest-api.yml
- group: company
  title: ''
  type: Website
  url: https://opensky-network.org/
- group: other
  href: https://artifacts.apis.io/opensky/capabilities/opensky-capability-edges.yml
  title: OpenSky Network Business Capability Map
  type: CapabilityMap
  url: capabilities/opensky-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/openskynetwork/opensky-api/issues
- group: commercial
  title: GPL-3.0
  type: License
  url: https://github.com/openskynetwork/opensky-api/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/opensky/agentic-access/opensky-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/opensky-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/opensky/security/opensky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opensky-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/opensky/authentication/opensky-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opensky-authentication.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/openskynetwork
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/openskynetwork/opensky-api
- group: docs
  title: ''
  type: Documentation
  url: https://openskynetwork.github.io/opensky-api/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opensky-network.org/about/terms-of-use
- group: start
  title: ''
  type: Login
  url: https://opensky-network.org/login
- group: operate
  title: ''
  type: Forums
  url: https://community.opensky-network.org
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/openskynetwork
- group: commercial
  href: https://artifacts.apis.io/opensky/terms/opensky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/opensky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/opensky/eligibility/opensky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/opensky-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/opensky/ai-preferences/opensky-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/opensky-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/opensky/data-license/opensky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/opensky-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Documentation pages are static HTML without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 404
    url: https://opensky-network.org/api/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-06-13'
description: Open-source flight tracking network with a REST API for accessing real-time and historical ADS-B aircraft state vectors, flight tracks, and airport arrivals and departures. The network is powered by a community of volunteer ADS-B receiver operators and is intended for non-commercial research and educational use.
examples:
- key_count: 2
  name: States All Response
  slug: states-all-response
- key_count: 5
  name: Track Response
  slug: track-response
finops:
- has_sources: false
  method: generated
  name: Opensky
  primary_unit: ''
  service_category: ''
  slug: opensky
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/opensky.png
json_schemas:
- name: FlightObject
  property_count: 12
  slug: flight-object
- name: FlightObject
  property_count: 12
  slug: opensky-flight-object
- name: StateVectorResponse
  property_count: 2
  slug: opensky-state-vector-response
- name: TrackResponse
  property_count: 5
  slug: opensky-track-response
- name: StateVectorResponse
  property_count: 2
  slug: state-vector-response
- name: TrackResponse
  property_count: 5
  slug: track-response
jsonld:
- class_count: 4
  name: Opensky Context
  property_count: 33
  slug: opensky-context
layout: provider
modified: '2026-06-13'
name: OpenSky Network
nav: Providers
network: true
overview: 'OpenSky Network publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Flights API, State Vectors API, Tracks API, and 1 more. Tagged areas include Aviation, Flight Tracking, ADS-B, Aircraft, and Airport.


  The OpenSky Network catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  OpenSky Network''s developer surface includes authentication, GitHub presence, documentation, and 29 more developer resources.'
plans:
- name: OpenSky Network Rest Api
  plan_count: 4
  slug: opensky-rest-api
- name: OpenSky Network Trino Api
  plan_count: 2
  slug: opensky-trino-api
random_paper: 17
rate_limits:
- limit_count: 4
  name: OpenSky Network Rest Api
  slug: opensky-rest-api
- limit_count: 3
  name: OpenSky Network Trino Api
  slug: opensky-trino-api
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: OpenSky Network — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: opensky-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: OpenSky Network API Rules
  rule_count: 68
  severity_counts:
    error: 65
    hint: 0
    info: 2
    warn: 1
  slug: opensky-rules
score:
  band: developing
  composite: 43.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: base
      contribution: -4.79
      facet: open_source
      score: 0.0
      weight: 0.1
    base: 47.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.66
  coverage:
    artifact_dirs: 33
    catalog_earned: 62.2
    catalog_earned_first_party: 0.0
    catalog_gap: 52.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 0.0
  previous_composite: 43.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/opensky/opensky-2026-08-17T081130.png
security:
- kind: authentication
  name: OpenSky Network Authentication
  slug: opensky-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenSky Network Domain Security
  slug: opensky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opensky
tags:
- Aviation
- Flight Tracking
- ADS-B
- Aircraft
- Airport
- Real-Time
- Historical Data
website: https://opensky-network.org/
---
