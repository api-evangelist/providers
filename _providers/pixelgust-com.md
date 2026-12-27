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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PixelGust Agentic Access
  operation_count: 15
  slug: pixelgust-com-agentic-access
  summary_line: 15 operations · 1 acting
api_count: 1
apis:
- baseURL: https://pixelgust.com/v1
  baseurl_source: declared
  description: Weather, climate, terrain, hazard, environment and polygon data
  name: PixelGust Public API v1 API
  slug: pixelgust-com-public-api-v1-api
- baseURL: https://pixelgust.com/v1
  baseurl_source: declared
  description: 'SoilGrids 2.0 by ISRIC - World Soil Information, CC BY 4.0. Usable without a key (20 calls a day). Attribution: https://pixelgust.com/docs#soil-attribution'
  name: PixelGust Soil API
  slug: pixelgust-com-soil-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/pixelgust-com/capabilities/pixelgust-com-capability-edges.yml
  title: PixelGust Business Capability Map
  type: CapabilityMap
  url: capabilities/pixelgust-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/pixelgust-com/agentic-access/pixelgust-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pixelgust-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pixelgust-com/plans/pixelgust-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixelgust-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pixelgust-com/rules/pixelgust-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pixelgust-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pixelgust-com/json-ld/pixelgust-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixelgust-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixelgust-com/vocabulary/pixelgust-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixelgust-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pixelgust-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pixelgust-com/data-model/pixelgust-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixelgust-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pixelgust-com/errors/pixelgust-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pixelgust-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pixelgust-com/conformance/pixelgust-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixelgust-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pixelgust-com/llms/pixelgust-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pixelgust-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pixelgust-com/mcp/pixelgust-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pixelgust-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pixelgust-com/well-known/pixelgust-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pixelgust-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pixelgust-com/hosts/pixelgust-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixelgust-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pixelgust.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pixelgust.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://pixelgust.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://pixelgust.com/docs
- group: auth
  href: https://artifacts.apis.io/pixelgust-com/authentication/pixelgust-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pixelgust-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pixelgust-com/security/pixelgust-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixelgust-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pixelgust.com/
created: '2026-11-21'
description: PixelGust provides real-time weather data, forecasts, and 10‑year historical climate information, along with terrain analysis, NDVI vegetation monitoring, and hazard assessments such as fire danger and flood risk. Users can access point lookups via a REST API or an MCP server for AI assistants, enabling integration of environmental intelligence into applications, dashboards, and AI workflows.
image: https://pixelgust.com/og-banner.png
json_schemas:
- name: V1PolygonRequest
  property_count: 4
  slug: pixelgust-com-v1-polygon-request
jsonld:
- class_count: 3
  name: Pixelgust Com Context
  property_count: 10
  slug: pixelgust-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at pixelgust.com.
  name: PixelGust MCP Server
  slug: pixelgust-com-mcp-yml
modified: '2026-11-21'
name: PixelGust
nav: Providers
network: true
overview: 'PixelGust publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Public API v1 API and Soil API. Tagged areas include Weather, Climate, Environmental Data, and MCP.


  The PixelGust catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PixelGust''s developer surface includes engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: PixelGust Plans Pricing
  plan_count: 4
  slug: pixelgust-com-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PixelGust API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 5
    warn: 3
  slug: pixelgust-com-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.11
  coverage:
    artifact_dirs: 25
    catalog_earned: 63.2
    catalog_earned_first_party: 12.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.3
    developer_ergonomics: 22.7
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PixelGust Authentication
  slug: pixelgust-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: PixelGust Domain Security
  slug: pixelgust-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pixelgust-com-get-weather-data
  slug: pixelgust-com-get-weather-data
  url: https://artifacts.apis.io/pixelgust-com/skills/pixelgust-com-get-weather-data.md
slug: pixelgust-com
tags:
- Weather
- Climate
- Environmental Data
- MCP
website: https://pixelgust.com/
---
