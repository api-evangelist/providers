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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.3
  scored_at: '2026-12-26'
api_count: 10
apis:
- description: Access flight schedules and status per individual flight, including on-time performance indicators and diversion and recovery flight information.
  name: Flight Info API
  slug: flight-info-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Alerts API from OAG — 2 operation(s) for alerts.
  name: OAG Alerts API
  slug: oag-alerts-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Flight Connections API from OAG — 1 operation(s) for flight connections.
  name: OAG Flight Connections API
  slug: oag-flight-connections-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Flight Info Alerts API from OAG — 5 operation(s) for flight info alerts.
  name: OAG Flight Info Alerts API
  slug: oag-flight-info-alerts-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Flight Instances API from OAG — 3 operation(s) for flight instances.
  name: OAG Flight Instances API
  slug: oag-flight-instances-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Flights API from OAG — 1 operation(s) for flights.
  name: OAG Flights API
  slug: oag-flights-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Locations API from OAG — 1 operation(s) for locations.
  name: OAG Locations API
  slug: oag-locations-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The OAG API API from OAG — 1 operation(s) for oag api.
  name: OAG OAG API
  slug: oag-oag-api-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Profile API from OAG — 2 operation(s) for profile.
  name: OAG Profile API
  slug: oag-profile-api
- baseURL: https://api.oag.com
  baseurl_source: declared
  description: The Status API from OAG — 1 operation(s) for status.
  name: OAG Status API
  slug: oag-status-api
artifact_total: 27
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.oag.com/blog/rss.xml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.oag.com/legal-notices
- group: design
  href: https://artifacts.apis.io/oag/rules/oag-rules.yml
  title: ''
  type: Spectral
  url: rules/oag-rules.yml
- group: design
  href: https://artifacts.apis.io/oag/json-ld/oag-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oag-context.jsonld
- group: design
  href: https://artifacts.apis.io/oag/vocabulary/oag-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oag-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oag/data-model/oag-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oag-data-model.yml
- group: operate
  href: https://artifacts.apis.io/oag/changelog/oag-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oag-changelog.yml
- group: design
  href: https://artifacts.apis.io/oag/conformance/oag-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oag-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oag/llms/oag-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oag-llms.txt
- group: other
  href: https://artifacts.apis.io/oag/hosts/oag-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oag-hosts.yml
- group: other
  href: https://artifacts.apis.io/oag/vendors/oag-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oag-vendors.yml
- group: auth
  href: https://artifacts.apis.io/oag/security/oag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oag.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.oag.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://www.oag.com/flight-info-api
- group: docs
  title: ''
  type: APIReference
  url: https://www.oag.com/flight-info-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.oag.com/flight-info-api
- group: operate
  title: ''
  type: Support
  url: https://www.oag.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.oag.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oag.com/privacy-notice
- group: other
  href: https://artifacts.apis.io/oag/privacy/oag-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oag-privacy-policy.yml
coverage:
  checked: 2026-09-23
  detail: Developer portal pages are rendered with JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://developers.oag.com/apis/flight-info-v2
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-23'
description: OAG provides comprehensive aviation data and analytics, delivering real‑time flight schedules, status, fares, historical records, and passenger booking information. Their platform powers airlines, airports, travel tech, and finance firms with APIs that enable data‑driven decisions across the global travel ecosystem.
image: https://www.oag.com/hubfs/Podcast/2022%20Featured%20Images/OAG_Podcast%20%287%29.jpg
json_schemas:
- name: GetDeparturedateScheduleinstancekeyResponse
  property_count: 30
  slug: oag-get-departuredate-scheduleinstancekey-response
- name: GetFlightConnectionsResponse
  property_count: 5
  slug: oag-get-flight-connections-response
- name: GetFlightInstancesDeparturedateScheduleinstancekeyResponse
  property_count: 30
  slug: oag-get-flight-instances-departuredate-scheduleinstancekey-response
- name: GetFlightsResponse
  property_count: 5
  slug: oag-get-flights-response
- name: GetLocationsResponse
  property_count: 5
  slug: oag-get-locations-response
- name: GetStatusResponse
  property_count: 6
  slug: oag-get-status-response
- name: PatchAlertsRequest
  property_count: 29
  slug: oag-patch-alerts-request
- name: PatchFlightInfoAlertsAlertsRequest
  property_count: 29
  slug: oag-patch-flight-info-alerts-alerts-request
- name: PatchProfileAccountidRequest
  property_count: 7
  slug: oag-patch-profile-accountid-request
- name: PatchProfileAccountidResponse
  property_count: 7
  slug: oag-patch-profile-accountid-response
- name: PostAlertsRequest
  property_count: 22
  slug: oag-post-alerts-request
- name: PostFlightInfoAlertsFlightinfoalertidRequest
  property_count: 22
  slug: oag-post-flight-info-alerts-flightinfoalertid-request
- name: PostProfileRequest
  property_count: 7
  slug: oag-post-profile-request
- name: PostProfileResponse
  property_count: 3
  slug: oag-post-profile-response
jsonld:
- class_count: 25
  name: Oag Context
  property_count: 72
  slug: oag-context
layout: provider
modified: '2026-10-06'
name: OAG
nav: Providers
network: true
overview: 'OAG is listed with 10 APIs on the [APIs.io](https://apis.io/) network, including Alerts API, Flight Connections API, Flight Info Alerts API, and 7 more. Tagged areas include Company, Aviation, Data, Analytics, and Travel.


  The OAG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OAG''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: OAG API Rules
  rule_count: 11
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 2
  slug: oag-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.63
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 32.3
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 14.3
  previous_composite: 31.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 11
      marker_coverage: 100.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/oag/oag-2026-10-11T111712.png
security:
- kind: domain-security
  name: OAG Domain Security
  slug: oag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oag
tags:
- Company
- Aviation
- Data
- Analytics
- Travel
website: https://www.oag.com/
---
