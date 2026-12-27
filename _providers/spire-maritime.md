---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://api.spire.com/graphql
  baseurl_source: declared
  description: GraphQL `vessels` query returning up to 1,000 vessels per page - static data (name, MMSI, IMO, callsign, flag, shipType, dimensions), last position update (lat/long, course, heading, speed, collection
  name: Spire Maritime Vessels API
  slug: spire-maritime-vessels-api
- description: GraphQL query surface for decoded AIS messages (position and static/voyage reports) filtered by MMSI and time window, returned in large paginated batches. Used to pull recent and historical AIS messag
  name: Spire Maritime Messages API
  slug: spire-maritime-messages-api
- description: 'GraphQL port-event queries - `portEventsByVessel`, `portEventsByLocation`, and `portEventsByShipType` - surfacing vessel arrivals and departures (ATA/ATD), port calls, and berth/anchorage events with '
  name: Spire Maritime Port Events API
  slug: spire-maritime-port-events-api
- description: Predicted vessel routing and ETA - a `predictedVesselRoute` query taking an origin, destination, and vessel and returning the predicted sea route, distance, and estimated time of arrival / voyage dura
  name: Spire Maritime Predicted ETA / Routing API
  slug: spire-maritime-predicted-eta-api
- description: 'Always-on real-time AIS feed delivered over a RAW TCP SOCKET (not HTTP, not WebSocket). Client opens a TCP connection to streamingv2.ais.spire.com port 56784, authenticates with a token, and receives '
  name: Spire Maritime AIS TCP Stream
  slug: spire-maritime-ais-tcp-stream
- baseURL: https://api.orb.spire.com
  baseurl_source: declared
  description: Spire Maritime API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Spire Maritime API
  slug: spire-maritime-api
artifact_total: 21
collections:
- collection_type: open
  name: Spire Maritime 2.0 (GraphQL)
  slug: open-spire-maritime
common:
- group: agent
  href: https://artifacts.apis.io/spire-maritime/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kpler.com/
- group: agent
  href: https://artifacts.apis.io/spire-maritime/llms/spire-maritime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spire-maritime-llms.txt
- group: design
  href: https://artifacts.apis.io/spire-maritime/rules/spire-maritime-rules.yml
  title: ''
  type: Spectral
  url: rules/spire-maritime-rules.yml
- group: design
  href: https://artifacts.apis.io/spire-maritime/json-ld/spire-maritime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spire-maritime-context.jsonld
- group: design
  href: https://artifacts.apis.io/spire-maritime/vocabulary/spire-maritime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spire-maritime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spire-maritime/data-model/spire-maritime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spire-maritime-data-model.yml
- group: design
  href: https://artifacts.apis.io/spire-maritime/conformance/spire-maritime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spire-maritime-conformance.yml
- group: other
  href: https://artifacts.apis.io/spire-maritime/hosts/spire-maritime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spire-maritime-hosts.yml
- group: other
  href: https://artifacts.apis.io/spire-maritime/vendors/spire-maritime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spire-maritime-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kpler.com/company/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.spire.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kpler.com/company/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://spire.com/plans/
- group: company
  title: ''
  type: Newsroom
  url: https://spire.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.kpler.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.wx.spire.com/overview
- group: company
  title: ''
  type: Website
  url: https://spire.com/maritime/
- group: auth
  href: https://artifacts.apis.io/spire-maritime/security/spire-maritime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spire-maritime-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/spire-maritime/authentication/spire-maritime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spire-maritime-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/spireglobal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spire-global
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.spire.com/
- group: commercial
  href: https://artifacts.apis.io/spire-maritime/plans/spire-maritime-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spire-maritime-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spire-maritime/rate-limits/spire-maritime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spire-maritime-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spire-maritime/finops/spire-maritime-finops.yml
  title: ''
  type: FinOps
  url: finops/spire-maritime-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Public documentation exists but the GraphQL API at https://api.spire.com/graphql requires a Bearer token, preventing unauthenticated access.
  evidence:
  - status: 200
    url: https://documentation.spire.com/maritime-2-0/
  reason: auth-required
  state: gated
created: '2026-07-12'
description: Spire Maritime (Spire Global) delivers satellite and terrestrial AIS vessel data - global ship positions, static vessel characteristics, voyage and destination data, port events, and predicted ETAs. The flagship Maritime 2.0 service is GraphQL-first at a single endpoint (https://api.spire.com/graphql, Bearer token auth), with a separate raw-TCP AIS stream for real-time message delivery in NMEA 0183 format. Access is enterprise / contact-sales. NOTE - following Spire Maritime's acquisition by Kpler, these APIs are being migrated/discontinued; new integrations are directed to developers.kpler.com.
finops:
- has_sources: true
  method: generated
  name: Spire Maritime Finops
  primary_unit: ''
  service_category: Data and Analytics
  slug: spire-maritime-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spire-maritime.png
json_schemas:
- name: GetQuotaResponse
  property_count: 10
  slug: spire-maritime-get-quota-response
- name: GetSatelliteSatelliteidResponse
  property_count: 10
  slug: spire-maritime-get-satellite-satelliteid-response
- name: GetTaskingWindowsResponse
  property_count: 11
  slug: spire-maritime-get-tasking-windows-response
- name: GetUploadsResponse
  property_count: 6
  slug: spire-maritime-get-uploads-response
- name: GetV2AvailabilityResponse
  property_count: 6
  slug: spire-maritime-get-v2-availability-response
- name: GetWindowsResponse
  property_count: 11
  slug: spire-maritime-get-windows-response
jsonld:
- class_count: 17
  name: Spire Maritime Context
  property_count: 45
  slug: spire-maritime-context
layout: provider
modified: '2026-07-12'
name: Spire Maritime
nav: Providers
network: true
overview: 'Spire Maritime is listed with 6 APIs on the [APIs.io](https://apis.io/) network, including Vessels API, and 5 more. Tagged areas include Vessel Tracking, AIS, Maritime, Satellite AIS, and Ship Tracking.


  The Spire Maritime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spire Maritime''s developer surface includes pricing, engineering blog, getting-started guide, authentication, documentation, and 21 more developer resources.'
plans:
- name: Spire Maritime Plans Pricing
  plan_count: 1
  slug: spire-maritime-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 4
  name: Spire Maritime Rate Limits
  slug: spire-maritime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Spire Maritime API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 1
  slug: spire-maritime-rules
score:
  band: thin
  composite: 39.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 38.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.95
  coverage:
    artifact_dirs: 28
    catalog_earned: 70.8
    catalog_earned_first_party: 0.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 57.1
    discoverability: 80.4
    operational_transparency: 26.2
  previous_composite: 38.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spire-maritime/spire-maritime-2026-09-02T160445.png
security:
- kind: authentication
  name: Spire Maritime Authentication
  slug: spire-maritime-authentication
  summary_line: http/token · 2 schemes
- kind: domain-security
  name: Spire Maritime Domain Security
  slug: spire-maritime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-availability
  slug: spire-maritime-get-availability
  url: https://artifacts.apis.io/spire-maritime/skills/spire-maritime-get-availability.md
slug: spire-maritime
tags:
- Vessel Tracking
- AIS
- Maritime
- Satellite AIS
- Ship Tracking
- Real-Time Data
- Maritime Data
- Predicted ETA
- Port Events
- Location
- GraphQL
website: https://spire.com/maritime/
---
