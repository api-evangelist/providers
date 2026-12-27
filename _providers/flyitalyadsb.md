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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 2
  name: FlyItalyADSB Agentic Access
  operation_count: 27
  slug: flyitalyadsb-agentic-access
  summary_line: 27 operations · 9 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: What the network is receiving now.
  name: FlyItalyADSB Live API
  slug: flyitalyadsb-live-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: 'The key''s account: the position saved for "aircraft near me".'
  name: FlyItalyADSB Account API
  slug: flyitalyadsb-account-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: 'Emergencies and notable aircraft recorded by the network: emergency squawks, military, "interesting". https://flyitalyadsb.com/data/api/docs/alerts/'
  name: FlyItalyADSB Events API
  slug: flyitalyadsb-events-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: 'Flight history: the flights the network saw (departure and arrival airport, times, duration), built every night from its own tracks since 2026-10-23; yesterday and earlier; not airline schedules. How '
  name: FlyItalyADSB Flights API
  slug: flyitalyadsb-flights-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: 'Tracks: per-aircraft daily tracks, every day since 2023-03-03 except 2026-05-05 and 2026-05-06, and the first and last point of each flight from 2022-04-10; and the aircraft that flew over a place (si'
  name: FlyItalyADSB History API
  slug: flyitalyadsb-history-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: Self-serve API keys.
  name: FlyItalyADSB Keys API
  slug: flyitalyadsb-keys-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: The aircraft the account watches for takeoff and landing webhooks (Fleet 25). Not counted as requests. https://flyitalyadsb.com/data/api/docs/alerts/#aircraft
  name: FlyItalyADSB Watch API
  slug: flyitalyadsb-watch-api
- baseURL: https://api.flyitalyadsb.com
  baseurl_source: declared
  description: Signed push alerts on the same events, paid plans only; on Fleet also the takeoffs and landings of the watched aircraft. https://flyitalyadsb.com/data/api/docs/alerts/
  name: FlyItalyADSB Webhooks API
  slug: flyitalyadsb-webhooks-api
artifact_total: 43
asyncapis:
- description: ''
  name: Flyitalyadsb Webhooks
  slug: flyitalyadsb-webhooks
common:
- group: build
  href: https://artifacts.apis.io/flyitalyadsb/integrations/flyitalyadsb-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flyitalyadsb-integration-edges.yml
- group: company
  title: ''
  type: Newsroom
  url: https://flyitalyadsb.com/news/
- group: other
  href: https://artifacts.apis.io/flyitalyadsb/capabilities/flyitalyadsb-capability-edges.yml
  title: FlyItalyADSB Business Capability Map
  type: CapabilityMap
  url: capabilities/flyitalyadsb-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/json-ld/flyitalyadsb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flyitalyadsb-context.jsonld
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/asyncapi/flyitalyadsb-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flyitalyadsb-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://flyitalyadsb.com/security/
- group: auth
  href: https://artifacts.apis.io/flyitalyadsb/authentication/flyitalyadsb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flyitalyadsb-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flyitalyadsb/well-known/flyitalyadsb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flyitalyadsb-security.txt
- group: auth
  title: ''
  type: Security
  url: https://flyitalyadsb.com/security/
- group: auth
  href: https://artifacts.apis.io/flyitalyadsb/security/flyitalyadsb-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flyitalyadsb-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flyitalyadsb/security/flyitalyadsb-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flyitalyadsb-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/data-model/flyitalyadsb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flyitalyadsb-data-model.yml
- group: agent
  href: https://artifacts.apis.io/flyitalyadsb/agentic-access/flyitalyadsb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flyitalyadsb-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/rules/flyitalyadsb-rules.yml
  title: ''
  type: Spectral
  url: rules/flyitalyadsb-rules.yml
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/vocabulary/flyitalyadsb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flyitalyadsb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flyitalyadsb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/errors/flyitalyadsb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flyitalyadsb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flyitalyadsb/conformance/flyitalyadsb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flyitalyadsb-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flyitalyadsb/llms/flyitalyadsb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flyitalyadsb-llms.txt
- group: agent
  href: https://artifacts.apis.io/flyitalyadsb/mcp/flyitalyadsb-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flyitalyadsb-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flyitalyadsb/well-known/flyitalyadsb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flyitalyadsb-well-known.yml
- group: other
  href: https://artifacts.apis.io/flyitalyadsb/hosts/flyitalyadsb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flyitalyadsb-hosts.yml
- group: other
  href: https://artifacts.apis.io/flyitalyadsb/vendors/flyitalyadsb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flyitalyadsb-vendors.yml
- group: build
  href: https://artifacts.apis.io/flyitalyadsb/packages/flyitalyadsb-packages.yml
  title: ''
  type: SDKs
  url: packages/flyitalyadsb-packages.yml
- group: build
  href: https://artifacts.apis.io/flyitalyadsb/packages/flyitalyadsb-packages.yml
  title: ''
  type: Packages
  url: packages/flyitalyadsb-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flyitalyadsb.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flyitalyadsb.com/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://flyitalyadsb.com/dati/api/docs/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://flyitalyadsb.com/data/api/docs/
- group: auth
  href: https://artifacts.apis.io/flyitalyadsb/security/flyitalyadsb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flyitalyadsb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flyitalyadsb.com
- group: docs
  title: ''
  type: Documentation
  url: https://flyitalyadsb.com/data/api/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/flyitalyadsb
- group: docs
  title: ''
  type: APIReference
  url: https://flyitalyadsb.com/openapi.json
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/flyitalyadsb/adsb-api
- group: commercial
  href: https://artifacts.apis.io/flyitalyadsb/plans/flyitalyadsb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flyitalyadsb-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://flyitalyadsb.com/data/api/#piani
- group: docs
  title: ''
  type: MCPServerDocumentation
  url: https://flyitalyadsb.com/data/mcp/
- group: operate
  title: ''
  type: StatusPage
  url: https://flyitalyadsb.com/status/
- group: commercial
  href: https://artifacts.apis.io/flyitalyadsb/terms/flyitalyadsb-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/flyitalyadsb-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/flyitalyadsb/privacy/flyitalyadsb-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/flyitalyadsb-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/flyitalyadsb/eligibility/flyitalyadsb-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/flyitalyadsb-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/flyitalyadsb/data-license/flyitalyadsb-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/flyitalyadsb-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flyitalyadsb.com/.well-known/agent-skills/index.json
created: '2026-11-02'
description: FlyItalyADSB operates a global community network that collects unfiltered ADS‑B and MLAT data from around 3,200 volunteer receivers worldwide. Founded in Italy in 2020, the service provides live aircraft positions as well as historical tracks, accessible via a public API with generous free limits and paid plans for higher usage. The API returns data in the same format as readsb and tar1090, and also offers an ADS‑B Exchange‑compatible endpoint. Users can obtain free self‑serve API keys, view aircraft on the live map at map.flyitalyadsb.com, and contribute data through feeder scripts. The API is operated by Nesso Labs S.r.l. (Brescia, Italy). The platform supports commercial use under its licensing terms and is documented in an OpenAPI 3.1 specification published at flyitalyadsb.com/openapi.json and mirrored on GitHub.
image: https://avatars.githubusercontent.com/u/77549844?v=4
json_schemas:
- name: AircraftFlights
  property_count: 7
  slug: flyitalyadsb-aircraft-flights
- name: AircraftList
  property_count: 0
  slug: flyitalyadsb-aircraft-list
- name: Aircraft
  property_count: 0
  slug: flyitalyadsb-aircraft
- name: AirportFlights
  property_count: 5
  slug: flyitalyadsb-airport-flights
- name: CallsignFlights
  property_count: 9
  slug: flyitalyadsb-callsign-flights
- name: DeliveryList
  property_count: 1
  slug: flyitalyadsb-delivery-list
- name: EventList
  property_count: 9
  slug: flyitalyadsb-event-list
- name: HistoryDates
  property_count: 4
  slug: flyitalyadsb-history-dates
- name: LocationResult
  property_count: 1
  slug: flyitalyadsb-location-result
- name: Overflights
  property_count: 12
  slug: flyitalyadsb-overflights
- name: Profile
  property_count: 6
  slug: flyitalyadsb-profile
- name: RouteFlights
  property_count: 7
  slug: flyitalyadsb-route-flights
- name: Trace
  property_count: 3
  slug: flyitalyadsb-trace
- name: WatchList
  property_count: 7
  slug: flyitalyadsb-watch-list
- name: WebhookCreated
  property_count: 3
  slug: flyitalyadsb-webhook-created
- name: WebhookList
  property_count: 2
  slug: flyitalyadsb-webhook-list
- name: WebhookResult
  property_count: 1
  slug: flyitalyadsb-webhook-result
jsonld:
- class_count: 40
  name: Flyitalyadsb Context
  property_count: 143
  slug: flyitalyadsb-context
layout: provider
mcp_servers:
- description: Remote MCP server at flyitalyadsb.com.
  name: FlyItalyADSB MCP Server
  slug: flyitalyadsb-mcp-yml
modified: '2026-11-11'
name: FlyItalyADSB
nav: Providers
network: true
overview: 'FlyItalyADSB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Live API, Account API, Events API, and 5 more. Tagged areas include ADS-B, MLAT, Aviation, Flight Tracking, and Open Data.


  The FlyItalyADSB catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FlyItalyADSB''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, and 38 more developer resources.'
plans:
- name: FlyItalyADSB Plans Pricing
  plan_count: 4
  slug: flyitalyadsb-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: FlyItalyADSB API Rules
  rule_count: 70
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 10
  slug: flyitalyadsb-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.67
      facet: regulatory
      mean: 13.3
      score: 37.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.0
  coverage:
    artifact_dirs: 32
    catalog_earned: 73.6
    catalog_earned_first_party: 0.0
    catalog_gap: 41.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.0
    contract_governance: 22.0
    contract_quality: 72.4
    developer_ergonomics: 48.3
    discoverability: 93.3
    operational_transparency: 50.0
  previous_composite: 64.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 37.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flyitalyadsb/flyitalyadsb-2026-12-08T210231.png
security:
- kind: authentication
  name: FlyItalyADSB Authentication
  slug: flyitalyadsb-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: FlyItalyADSB Domain Security
  slug: flyitalyadsb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FlyItalyADSB Vulnerability Disclosure
  slug: flyitalyadsb-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: FlyItalyADSB Trust Center
  slug: flyitalyadsb-trust-center
  summary_line: ISO 27001, ISO 27017, ISO 27018
skill_count: 8
skills:
- name: aircraft-history
  slug: aircraft-history
  url: https://artifacts.apis.io/flyitalyadsb/skills/aircraft-history.md
- name: aircraft-near
  slug: aircraft-near
  url: https://artifacts.apis.io/flyitalyadsb/skills/aircraft-near.md
- name: aircraft-profile
  slug: aircraft-profile
  url: https://artifacts.apis.io/flyitalyadsb/skills/aircraft-profile.md
- name: find-aircraft
  slug: find-aircraft
  url: https://artifacts.apis.io/flyitalyadsb/skills/find-aircraft.md
- name: my-location
  slug: my-location
  url: https://artifacts.apis.io/flyitalyadsb/skills/my-location.md
- name: notable-traffic
  slug: notable-traffic
  url: https://artifacts.apis.io/flyitalyadsb/skills/notable-traffic.md
- name: overflights
  slug: overflights
  url: https://artifacts.apis.io/flyitalyadsb/skills/overflights.md
- name: special-traffic
  slug: special-traffic
  url: https://artifacts.apis.io/flyitalyadsb/skills/special-traffic.md
slug: flyitalyadsb
tags:
- ADS-B
- MLAT
- Aviation
- Flight Tracking
- Open Data
website: https://flyitalyadsb.com
---
