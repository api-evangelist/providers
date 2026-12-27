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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 36
  human_in_the_loop: 0
  name: Damoov Agentic Access
  operation_count: 93
  slug: damoov-agentic-access
  summary_line: 93 operations · 36 acting
api_count: 21
apis:
- description: HTTP-only server for real-time telematics data with JWT authentication
  name: Real-time Data HTTP API
  slug: real-time-data-http-api
- baseURL: https://mobilesdk.telematicssdk.com/api/rewarding/
  baseurl_source: declared
  description: The Admin API from Damoov, for admin.
  name: Damoov Admin API
  slug: damoov-admin-api
- baseURL: https://analytics.telematicssdk.com/system/
  baseurl_source: declared
  description: The Analytics API from Damoov, for analytics.
  name: Damoov Analytics API
  slug: damoov-analytics-api
- baseURL: https://accounts.telematicssdk.com/
  baseurl_source: declared
  description: The Applications API from Damoov, for applications.
  name: Damoov Applications API
  slug: damoov-applications-api
- baseURL: https://user.telematicssdk.com
  baseurl_source: declared
  description: The Auth API from Damoov, for auth.
  name: Damoov Auth API
  slug: damoov-auth-api
- baseURL: https://api.telematicssdk.com/blockchain
  baseurl_source: declared
  description: The BlockchainNetworks API from Damoov, for blockchainnetworks.
  name: Damoov Blockchain Networks API
  slug: damoov-blockchainnetworks-api
- baseURL: https://user.telematicssdk.com
  baseurl_source: declared
  description: The Check API from Damoov, for check.
  name: Damoov Check API
  slug: damoov-check-api
- baseURL: https://accounts.telematicssdk.com/
  baseurl_source: declared
  description: The Companies API from Damoov, for companies.
  name: Damoov Companies API
  slug: damoov-companies-api
- baseURL: https://services.telematicssdk.com/api/carservice
  baseurl_source: declared
  description: The Directories API from Damoov, for directories.
  name: Damoov Directories API
  slug: damoov-directories-api
- baseURL: https://mobilesdk.telematicssdk.com/api/rewarding/
  baseurl_source: declared
  description: The DriveCoins API from Damoov, for drivecoins.
  name: Damoov Drive Coins API
  slug: damoov-drivecoins-api
- baseURL: https://api.telematicssdk.com/blockchain
  baseurl_source: declared
  description: The Funds API from Damoov, for funds.
  name: Damoov Funds API
  slug: damoov-funds-api
- baseURL: https://accounts.telematicssdk.com/
  baseurl_source: declared
  description: The Instances API from Damoov, for instances.
  name: Damoov Instances API
  slug: damoov-instances-api
- baseURL: https://mobilesdk.telematicssdk.com/api/heartbeats/get/
  baseurl_source: declared
  description: The Latest API from Damoov, for latest.
  name: Damoov Latest API
  slug: damoov-latest-api
- baseURL: https://leaderboard.telematicssdk.com/
  baseurl_source: declared
  description: The Leaderboard API from Damoov, for leaderboard.
  name: Damoov Leaderboard API
  slug: damoov-leaderboard-api
- baseURL: https://user.telematicssdk.com
  baseurl_source: declared
  description: The Management API from Damoov, for management.
  name: Damoov Management API
  slug: damoov-management-api
- baseURL: https://mobilesdk.telematicssdk.com
  baseurl_source: declared
  description: The Mobilesdk API from Damoov, for mobilesdk.
  name: Damoov Mobilesdk API
  slug: damoov-mobilesdk-api
- baseURL: https://portal-apis.telematicssdk.com/realtime
  baseurl_source: declared
  description: The Real-time Data API from Damoov, for real-time data.
  name: Damoov Real-time Data API
  slug: damoov-real-time-data-api
- baseURL: https://user.telematicssdk.com
  baseurl_source: declared
  description: The Registration API from Damoov, for registration.
  name: Damoov Registration API
  slug: damoov-registration-api
- baseURL: https://extras.telematicssdk.com
  baseurl_source: declared
  description: The Reporting API from Damoov, for reporting.
  name: Damoov Reporting API
  slug: damoov-reporting-api
- baseURL: https://api.telematicssdk.com/indicators/
  baseurl_source: declared
  description: The Scores API from Damoov, for scores.
  name: Damoov Scores API
  slug: damoov-scores-api
- baseURL: https://api.telematicssdk.com/trips/get/
  baseurl_source: declared
  description: The Short API from Damoov, for short.
  name: Damoov Short API
  slug: damoov-short-api
- baseURL: https://api.telematicssdk.com/indicators/
  baseurl_source: declared
  description: The Statistics API from Damoov, for statistics.
  name: Damoov Statistics API
  slug: damoov-statistics-api
- baseURL: https://lowcode.telematicssdk.com
  baseurl_source: declared
  description: The Token API from Damoov, for token.
  name: Damoov Token API
  slug: damoov-token-api
- baseURL: https://api.telematicssdk.com/blockchain
  baseurl_source: declared
  description: The Tokens API from Damoov, for tokens.
  name: Damoov Tokens API
  slug: damoov-tokens-api
- baseURL: https://api.telematicssdk.com/processeddata
  baseurl_source: declared
  description: The Tracks API from Damoov, for tracks.
  name: Damoov Tracks API
  slug: damoov-tracks-api
- baseURL: https://api.telematicssdk.com/trips/get/
  baseurl_source: declared
  description: The Trips Service New Nosql API from Damoov, for trips service new nosql.
  name: Damoov Trips Service New Nosql API
  slug: damoov-trips-service-new-nosql-api
- baseURL: https://mobilesdk.telematicssdk.com/api/rewarding/
  baseurl_source: declared
  description: The V2​ API from Damoov, for v2​.
  name: Damoov V2​ API
  slug: damoov-v2-api
- baseURL: https://services.telematicssdk.com/api/carservice
  baseurl_source: declared
  description: The Vehicles API from Damoov, for vehicles.
  name: Damoov Vehicles API
  slug: damoov-vehicles-api
- baseURL: https://api.telematicssdk.com/trips/get/
  baseurl_source: declared
  description: The Waypoints API from Damoov, for waypoints.
  name: Damoov Waypoints API
  slug: damoov-waypoints-api
artifact_total: 35
common:
- group: other
  href: https://artifacts.apis.io/damoov/capabilities/damoov-capability-edges.yml
  title: Damoov Business Capability Map
  type: CapabilityMap
  url: capabilities/damoov-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/damoov/agentic-access/damoov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/damoov-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/damoov/rules/damoov-rules.yml
  title: ''
  type: Spectral
  url: rules/damoov-rules.yml
- group: design
  href: https://artifacts.apis.io/damoov/json-ld/damoov-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/damoov-context.jsonld
- group: design
  href: https://artifacts.apis.io/damoov/vocabulary/damoov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/damoov-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/damoov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/damoov/data-model/damoov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/damoov-data-model.yml
- group: design
  href: https://artifacts.apis.io/damoov/errors/damoov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/damoov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/damoov/conformance/damoov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/damoov-conformance.yml
- group: other
  href: https://artifacts.apis.io/damoov/hosts/damoov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/damoov-hosts.yml
- group: other
  href: https://artifacts.apis.io/damoov/vendors/damoov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/damoov-vendors.yml
- group: auth
  href: https://artifacts.apis.io/damoov/security/damoov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/damoov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/damoov/authentication/damoov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/damoov-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.damoov.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.damoov.com/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://damoov.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.damoov.com/docs/quick-start
- group: operate
  title: ''
  type: Support
  url: https://docs.damoov.com/docs/get-support
created: '2026-11-30'
description: Damoov provides a telematics SDK and API platform delivering driving scores, crash detection, and safety insights for insurance, fleet management, and mobility applications. Their services include real‑time vehicle data, driver behavior analytics, crash signal processing, and customizable reports, enabling developers to integrate safe‑driving features into apps. The platform offers a 90‑day sandbox with no credit card required, extensive documentation, and support for various industries.
jsonld:
- class_count: 4
  name: Damoov Context
  property_count: 18
  slug: damoov-context
layout: provider
modified: '2026-11-30'
name: Damoov
nav: Providers
network: true
overview: 'Damoov publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Admin API, Analytics API, Applications API, and 26 more. Tagged areas include Company, Telematics, SDK, Driving, and Safety.


  The Damoov catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Damoov''s developer surface includes authentication, documentation, API reference, pricing, getting-started guide, support, and 12 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Damoov API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 13
  slug: damoov-rules
scopes:
- name: Damoov Scopes
  scope_count: 0
  slug: damoov-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 68.0
    developer_ergonomics: 34.2
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 35.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 28
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Damoov Authentication
  slug: damoov-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Damoov Domain Security
  slug: damoov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: damoov
tags:
- Company
- Telematics
- SDK
- Driving
- Safety
---
