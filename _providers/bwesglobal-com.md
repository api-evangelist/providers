---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SeaPing Agentic Access
  operation_count: 4
  slug: bwesglobal-com-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://seaping.bwesglobal.com
  baseurl_source: declared
  description: 'REST API for sea routes between ports or positions: distance in nautical miles, waypoints, GeoJSON line, gateways passed, ECA/SECA and High Risk Area miles, port code search, the list of avoidable can'
  name: SeaPing Sea Route API
  slug: seaping-sea-route-api
- description: Hosted MCP server (streamable HTTP, OAuth sign-in or API key) giving AI assistants the same sea routes, port search, gateway list and usage as the REST API, from the same account and credits.
  name: SeaPing MCP Server
  slug: seaping-mcp-server
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/bwesglobal-com/agentic-access/bwesglobal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bwesglobal-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/bwesglobal-com/rate-limits/bwesglobal-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bwesglobal-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bwesglobal-com/plans/bwesglobal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bwesglobal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bwesglobal-com/rules/bwesglobal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bwesglobal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bwesglobal-com/json-ld/bwesglobal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bwesglobal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bwesglobal-com/vocabulary/bwesglobal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bwesglobal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bwesglobal-com/data-model/bwesglobal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bwesglobal-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/bwesglobal-com/security/bwesglobal-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/bwesglobal-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/bwesglobal-com/errors/bwesglobal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bwesglobal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bwesglobal-com/conformance/bwesglobal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bwesglobal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bwesglobal-com/llms/bwesglobal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bwesglobal-com-llms.txt
- group: build
  href: https://artifacts.apis.io/bwesglobal-com/mcp/bwesglobal-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bwesglobal-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bwesglobal-com/mcp/bwesglobal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bwesglobal-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bwesglobal-com/well-known/bwesglobal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bwesglobal-com-security.txt
- group: agent
  href: https://artifacts.apis.io/bwesglobal-com/well-known/bwesglobal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bwesglobal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bwesglobal-com/hosts/bwesglobal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bwesglobal-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/bwesglobal-com/authentication/bwesglobal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bwesglobal-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bwesglobal-com/security/bwesglobal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bwesglobal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bwesglobal-com/security/bwesglobal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bwesglobal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seaping.bwesglobal.com/
- group: docs
  title: ''
  type: Documentation
  url: https://seaping.bwesglobal.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://seaping.bwesglobal.com/prices/
- group: operate
  title: ''
  type: Support
  url: https://seaping.bwesglobal.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seaping.bwesglobal.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seaping.bwesglobal.com/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://seaping.bwesglobal.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://seaping.bwesglobal.com/sea-route-api/
created: '2026-12-17'
description: SeaPing is a sea route and port distance API from Blue Water (Bluewater Trade Winds Pvt Ltd, Dehradun, India), the team behind BOSS voyage optimisation. Send two ports by UN/LOCODE or positions at sea and get the nautical miles a ship sails, waypoints, a GeoJSON route line, the canals and straits passed, and miles inside emission control areas and the High Risk Area. Routes can avoid canals, straits and drawn areas, and the same routes are offered to AI assistants through a hosted MCP server. For voyage planning, not navigation.
image: https://seaping.bwesglobal.com/static/portal/share.c02c37bcb8e2.png
json_schemas:
- name: Gateway
  property_count: 7
  slug: bwesglobal-com-gateway
- name: Port
  property_count: 4
  slug: bwesglobal-com-port
- name: RouteRequest
  property_count: 10
  slug: bwesglobal-com-route-request
- name: RouteResponse
  property_count: 5
  slug: bwesglobal-com-route-response
- name: Usage
  property_count: 7
  slug: bwesglobal-com-usage
jsonld:
- class_count: 9
  name: Bwesglobal Com Context
  property_count: 39
  slug: bwesglobal-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at seaping.bwesglobal.com over streamable HTTP requiring OAuth; 4 tools listed.
  name: SeaPing MCP server
  slug: seaping-mcp-server
modified: '2026-12-17'
name: SeaPing
nav: Providers
network: true
overview: 'SeaPing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Sea Route API, and 1 more. Tagged areas include Maritime, Shipping, Routing, Logistics, and Geospatial.


  The SeaPing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SeaPing''s developer surface includes authentication, documentation, pricing, support, API reference, getting-started guide, and 21 more developer resources.'
plans:
- name: SeaPing Plans Pricing
  plan_count: 4
  slug: bwesglobal-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: SeaPing Rate Limits
  slug: bwesglobal-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: SeaPing API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: bwesglobal-com-rules
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 15.1
      score: 31.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.85
  coverage:
    artifact_dirs: 20
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 80.7
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.8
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
    score: 31.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SeaPing Authentication
  slug: bwesglobal-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SeaPing Domain Security
  slug: bwesglobal-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: SeaPing Vulnerability Disclosure
  slug: bwesglobal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bwesglobal-com
tags:
- Maritime
- Shipping
- Routing
- Logistics
- Geospatial
- MCP
- Voyage Planning
website: https://seaping.bwesglobal.com/
---
