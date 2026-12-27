---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 1
  name: ClimbCast Agentic Access
  operation_count: 56
  slug: climbcast-io-agentic-access
  summary_line: 56 operations · 24 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Public, anonymous, read-only remote MCP server over Streamable HTTP (server version 8.0.0, MCP Registry name io.climbcast/climbcast). Tools search public objectives and areas and read objective and ro
  name: ClimbCast MCP Server
  slug: climbcast-mcp-server
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Admin review panel operations
  name: ClimbCast Admin API
  slug: climbcast-io-admin-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Public agent-facing endpoints (machine-readable conditions for AI tools; free, unauthenticated, and excluded from generated clients).
  name: ClimbCast Agent API
  slug: climbcast-io-agent-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Geographic area forecast operations
  name: ClimbCast Areas API
  slug: climbcast-io-areas-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Conditions report operations (Surface B engine boundary)
  name: ClimbCast Conditions API
  slug: climbcast-io-conditions-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Feature-flag resolution (global + user-scoped overrides)
  name: ClimbCast Flags API
  slug: climbcast-io-flags-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Health operations
  name: ClimbCast Health API
  slug: climbcast-io-health-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Authenticated user (favorites, activity kill-switch)
  name: ClimbCast Me API
  slug: climbcast-io-me-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Mountain and route operations
  name: ClimbCast Mountains API
  slug: climbcast-io-mountains-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Party, membership, trip planning (authenticated)
  name: ClimbCast Parties API
  slug: climbcast-io-parties-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: SNOTEL snowpack data operations
  name: ClimbCast Snotel API
  slug: climbcast-io-snotel-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Data ingestion and sync operations
  name: ClimbCast Sync API
  slug: climbcast-io-sync-api
- baseURL: https://climbcast.io/api
  baseurl_source: declared
  description: Weather forecast operations
  name: ClimbCast Weather API
  slug: climbcast-io-weather-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/climbcast-io/agentic-access/climbcast-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/climbcast-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/climbcast-io/rate-limits/climbcast-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/climbcast-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/climbcast-io/plans/climbcast-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/climbcast-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/rules/climbcast-io-rules.yml
  title: ''
  type: Spectral
  url: rules/climbcast-io-rules.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/json-ld/climbcast-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/climbcast-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/climbcast-io/vocabulary/climbcast-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/climbcast-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/climbcast-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/data-model/climbcast-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/climbcast-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/conventions/climbcast-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/climbcast-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/conventions/climbcast-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/climbcast-io-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.climbcast.io/
- group: design
  href: https://artifacts.apis.io/climbcast-io/lifecycle/climbcast-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/climbcast-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/errors/climbcast-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/climbcast-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/climbcast-io/conformance/climbcast-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/climbcast-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/climbcast-io/overlays/climbcast-io-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/climbcast-io-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/climbcast-io/llms/climbcast-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/climbcast-io-llms.txt
- group: build
  href: https://artifacts.apis.io/climbcast-io/mcp/climbcast-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/climbcast-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/climbcast-io/mcp/climbcast-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/climbcast-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/climbcast-io/hosts/climbcast-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/climbcast-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/climbcast-io/integrations/climbcast-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/climbcast-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/climbcast-io/vendors/climbcast-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/climbcast-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/climbcast-io/authentication/climbcast-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/climbcast-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/climbcast-io/security/climbcast-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/climbcast-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://climbcast.io/
- group: docs
  title: ''
  type: Documentation
  url: https://climbcast.io/docs/mcp
- group: commercial
  title: ''
  type: TermsOfService
  url: https://climbcast.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://climbcast.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://climbcast.io/contact
- group: other
  title: ''
  type: Subprocessors
  url: https://climbcast.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://climbcast.io/privacy
created: '2026-12-24'
description: ClimbCast is a free, beta trip-planning tool for climbers, skiers, hikers and alpinists, operated by ClimbCast LLC, a Washington limited liability company. It blends point forecasts from Open-Meteo, NOAA / National Weather Service, MET Norway and Environment Canada with avalanche bulletins, SNOTEL snowpack observations, road and permit status and agency alerts into plain-language, activity-specific conditions for mountain objectives in Washington, Oregon and British Columbia. It publishes an anonymous read-only conditions API with an OpenAPI contract and a public remote MCP server listed in the official MCP Registry.
image: https://climbcast.io/og-image.jpg
json_schemas:
- name: AreaForecastResponse
  property_count: 17
  slug: climbcast-io-area-forecast-response
- name: CustomForecastResponse
  property_count: 20
  slug: climbcast-io-custom-forecast-response
- name: ForecastResponse
  property_count: 26
  slug: climbcast-io-forecast-response
- name: ForecastSourceSummary
  property_count: 16
  slug: climbcast-io-forecast-source-summary
- name: NpsAlertsResponse
  property_count: 16
  slug: climbcast-io-nps-alerts-response
- name: WeatherSummary
  property_count: 15
  slug: climbcast-io-weather-summary
jsonld:
- class_count: 120
  name: Climbcast Io Context
  property_count: 522
  slug: climbcast-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at climbcast.io over streamable HTTP; 9 tools listed.
  name: ClimbCast MCP Server
  slug: climbcast
modified: '2026-12-24'
name: ClimbCast
nav: Providers
network: true
overview: 'ClimbCast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Admin API, Agent API, Areas API, and 10 more. Tagged areas include Company, Weather, Outdoor Recreation, Mountaineering, and Avalanche.


  The ClimbCast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClimbCast''s developer surface includes authentication, documentation, support, and 27 more developer resources.'
plans:
- name: ClimbCast Plans Pricing
  plan_count: 1
  slug: climbcast-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: ClimbCast Rate Limits
  slug: climbcast-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: ClimbCast API Rules
  rule_count: 53
  severity_counts:
    error: 40
    hint: 0
    info: 4
    warn: 9
  slug: climbcast-io-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 65.8
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ClimbCast Authentication
  slug: climbcast-io-authentication
  summary_line: none/http · 2 schemes
- kind: domain-security
  name: ClimbCast Domain Security
  slug: climbcast-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: climbcast-io-check-forecast-accuracy
  slug: climbcast-io-check-forecast-accuracy
  url: https://artifacts.apis.io/climbcast-io/skills/climbcast-io-check-forecast-accuracy.md
- name: climbcast-io-check-route-conditions
  slug: climbcast-io-check-route-conditions
  url: https://artifacts.apis.io/climbcast-io/skills/climbcast-io-check-route-conditions.md
- name: climbcast-io-plan-area-trip
  slug: climbcast-io-plan-area-trip
  url: https://artifacts.apis.io/climbcast-io/skills/climbcast-io-plan-area-trip.md
slug: climbcast-io
tags:
- Company
- Weather
- Outdoor Recreation
- Mountaineering
- Avalanche
- Forecasting
- MCP
- Trip Planning
website: https://climbcast.io/
---
