---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Open Waters Agentic Access
  operation_count: 35
  slug: openwaters-io-agentic-access
  summary_line: 35 operations · 2 acting
api_count: 2
apis:
- baseURL: https://ais.openwaters.io
  baseurl_source: declared
  description: Create a token over HTTP. Feeder, peer, partner, and admin tokens are issued by the operator.
  name: Open Waters Authentication API
  slug: openwaters-io-authentication-api
- baseURL: https://ais.openwaters.io
  baseurl_source: declared
  description: 'Send what your receiver hears. Everything you feed is credited to your station, and 1,000 messages a day earns a personal token the feeder tier. A UDP station that delivers as much earns it for every '
  name: Open Waters Contributing API
  slug: openwaters-io-contributing-api
- baseURL: https://api.openwaters.io
  baseurl_source: declared
  description: The Currents API from Open Waters — 11 operation(s) for currents.
  name: Open Waters Currents API
  slug: openwaters-io-currents-api
- baseURL: https://ais.openwaters.io
  baseurl_source: declared
  description: The receivers that feed the network and the areas they cover. No token needed, 120 requests per minute per address. A token can carry its own limit.
  name: Open Waters Stations API
  slug: openwaters-io-stations-api
- baseURL: https://ais.openwaters.io
  baseurl_source: declared
  description: For status pages and monitors. No token needed.
  name: Open Waters Status API
  slug: openwaters-io-status-api
- baseURL: https://api.openwaters.io
  baseurl_source: declared
  description: The Tides API from Open Waters — 9 operation(s) for tides.
  name: Open Waters Tides API
  slug: openwaters-io-tides-api
- baseURL: https://ais.openwaters.io
  baseurl_source: declared
  description: Where vessels are and where they have been, for a map or a lookup. No token needed, 120 requests per minute per address. A token can carry its own limit. For continuous updates, use a stream instead o
  name: Open Waters Vessels API
  slug: openwaters-io-vessels-api
artifact_total: 25
common:
- group: other
  href: https://artifacts.apis.io/openwaters-io/capabilities/openwaters-io-capability-edges.yml
  title: Open Waters Business Capability Map
  type: CapabilityMap
  url: capabilities/openwaters-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openwaters-io/agentic-access/openwaters-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openwaters-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/openwaters-io/rules/openwaters-io-rules.yml
  title: ''
  type: Spectral
  url: rules/openwaters-io-rules.yml
- group: design
  href: https://artifacts.apis.io/openwaters-io/json-ld/openwaters-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openwaters-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/openwaters-io/vocabulary/openwaters-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openwaters-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openwaters-io/data-model/openwaters-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openwaters-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/openwaters-io/errors/openwaters-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/openwaters-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/openwaters-io/conformance/openwaters-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openwaters-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openwaters-io/llms/openwaters-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openwaters-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/openwaters-io/mcp/openwaters-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/openwaters-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/openwaters-io/hosts/openwaters-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openwaters-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/openwaters-io/vendors/openwaters-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openwaters-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/openwaters-io/packages/openwaters-io-packages.yml
  title: ''
  type: SDKs
  url: packages/openwaters-io-packages.yml
- group: build
  href: https://artifacts.apis.io/openwaters-io/packages/openwaters-io-packages.yml
  title: ''
  type: Packages
  url: packages/openwaters-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.openwaters.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://openwaters.io/updates/releases/
- group: start
  title: ''
  type: GettingStarted
  url: https://openwaters.io/ais/getting-started/ashore/
- group: auth
  href: https://artifacts.apis.io/openwaters-io/authentication/openwaters-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openwaters-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/openwaters-io/security/openwaters-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openwaters-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openwaters.io/
- group: docs
  title: ''
  type: APIReference
  url: https://openwaters.io/api/
- group: docs
  title: ''
  type: Documentation
  url: https://openwaters.io/api/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openwaters.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openwaters.io/license/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openwatersio
created: '2026-11-20'
description: Open Waters provides open source marine software and data, offering free APIs for tide predictions, currents, AIS vessel tracking, charts, and bathymetry. The platform is run by Open Water Software, LLC, and aims to enable developers, mariners, and ocean enthusiasts to build applications that navigate and understand the sea using community‑contributed data and tools.
image: https://openwaters.io/og/openwaters.png
json_schemas:
- name: Claims
  property_count: 12
  slug: openwaters-io-claims
- name: CurrentEventsResponse
  property_count: 6
  slug: openwaters-io-current-events-response
- name: CurrentStation
  property_count: 23
  slug: openwaters-io-current-station
- name: CurrentStationSummary
  property_count: 14
  slug: openwaters-io-current-station-summary
- name: CurrentTimelineResponse
  property_count: 6
  slug: openwaters-io-current-timeline-response
- name: ExtremesResponse
  property_count: 5
  slug: openwaters-io-extremes-response
- name: FeatureCollection
  property_count: 4
  slug: openwaters-io-feature-collection
- name: Particulars
  property_count: 25
  slug: openwaters-io-particulars
- name: Station
  property_count: 20
  slug: openwaters-io-station
- name: Stats
  property_count: 6
  slug: openwaters-io-stats
- name: TimelineResponse
  property_count: 5
  slug: openwaters-io-timeline-response
- name: VesselFeature
  property_count: 4
  slug: openwaters-io-vessel-feature
jsonld:
- class_count: 21
  name: Openwaters Io Context
  property_count: 102
  slug: openwaters-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at ais.openwaters.io.
  name: Open Waters MCP Server
  slug: openwaters-io-mcp-yml
modified: '2026-11-20'
name: Open Waters
nav: Providers
network: true
overview: 'Open Waters publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Authentication API, Contributing API, Currents API, and 4 more. Tagged areas include Marine, Open Source, Data, and Navigation.


  The Open Waters catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Open Waters'' developer surface includes changelog, getting-started guide, authentication, API reference, documentation, and 20 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Open Waters API Rules
  rule_count: 58
  severity_counts:
    error: 48
    hint: 0
    info: 3
    warn: 7
  slug: openwaters-io-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 70.4
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Open Waters Authentication
  slug: openwaters-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Open Waters Domain Security
  slug: openwaters-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openwaters-io
tags:
- Marine
- Open Source
- Data
- Navigation
website: https://openwaters.io/
---
