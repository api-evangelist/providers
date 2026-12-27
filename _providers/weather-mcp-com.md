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
    agent_skills: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 50.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Weather MCP Agentic Access
  operation_count: 14
  slug: weather-mcp-com-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://weather-mcp.com/api
  baseurl_source: declared
  description: REST endpoints (GET and POST) for current weather, daily and hourly forecasts, weather alerts, historical weather and air quality at any location, mirroring the MCP tools one to one.
  name: Weather MCP REST API
  slug: weather-api
- description: Remote Model Context Protocol server exposing the weather tools (current, forecast, hourly, alerts, history, air quality) to Claude, Cursor, VS Code and other MCP clients over HTTP with a bearer API k
  name: Weather MCP Server
  slug: weather-mcp-server
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/weather-mcp-com/agentic-access/weather-mcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weather-mcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/weather-mcp-com/plans/weather-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weather-mcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/rules/weather-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/weather-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/json-ld/weather-mcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weather-mcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/vocabulary/weather-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weather-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/data-model/weather-mcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weather-mcp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/conventions/weather-mcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weather-mcp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/weather-mcp-com/security/weather-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/weather-mcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/errors/weather-mcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weather-mcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weather-mcp-com/conformance/weather-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weather-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/weather-mcp-com/llms/weather-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weather-mcp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/weather-mcp-com/mcp/weather-mcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/weather-mcp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/weather-mcp-com/mcp/weather-mcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weather-mcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/weather-mcp-com/well-known/weather-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weather-mcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/weather-mcp-com/well-known/weather-mcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weather-mcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/weather-mcp-com/well-known/weather-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weather-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/weather-mcp-com/hosts/weather-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weather-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/weather-mcp-com/vendors/weather-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weather-mcp-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/weather-mcp-com/authentication/weather-mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weather-mcp-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://weather-mcp.com/
- group: auth
  href: https://artifacts.apis.io/weather-mcp-com/security/weather-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/weather-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/weather-mcp-com/security/weather-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weather-mcp-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://weather-mcp.com/docs
- group: company
  title: ''
  type: Blog
  url: https://weather-mcp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://weather-mcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://weather-mcp.com/login
- group: start
  title: ''
  type: SignUp
  url: https://weather-mcp.com/login?from=nav
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://weather-mcp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://weather-mcp.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://weather-mcp.com/status
- group: start
  title: ''
  type: GettingStarted
  url: https://weather-mcp.com/connect
created: '2026-12-16'
description: 'Weather MCP, operated by Universal Data Labs LLC, gives AI assistants and developers live weather for any place: current conditions, daily forecasts up to 16 days, hour-by-hour forecasts, official weather alerts, historical weather back to 1940 and air quality (US and European AQI, PM2.5, PM10, ozone, UV). The same tools are exposed as a remote MCP server at weather-mcp.com/mcp and as a REST API described by a published OpenAPI document, authenticated with a bearer API key on credit-based plans, with pay-per-call access over HTTP 402 (Machine Payments Protocol) for agents without an account. It is a sibling of Flight MCP.'
image: https://weather-mcp.com/icon.png
jsonld:
- class_count: 1
  name: Weather Mcp Com Context
  property_count: 6
  slug: weather-mcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at weather-mcp.com over streamable HTTP requiring an API key; 6 tools listed.
  name: Weather MCP server
  slug: weather-mcp-server
modified: '2026-12-16'
name: Weather MCP
nav: Providers
network: true
overview: 'Weather MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including REST API, and 1 more. Tagged areas include Weather, Forecast, Air Quality, MCP, and Climate Data.


  The Weather MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Weather MCP''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, getting-started guide, and 25 more developer resources.'
plans:
- name: Weather MCP Plans Pricing
  plan_count: 6
  slug: weather-mcp-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Weather MCP Rate Limits
  slug: weather-mcp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Weather MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: weather-mcp-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.92
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Weather MCP Authentication
  slug: weather-mcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Weather MCP Domain Security
  slug: weather-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Weather MCP Vulnerability Disclosure
  slug: weather-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: weather-mcp-com
tags:
- Weather
- Forecast
- Air Quality
- MCP
- Climate Data
- AI Agents
- Geospatial
website: https://weather-mcp.com/
---
