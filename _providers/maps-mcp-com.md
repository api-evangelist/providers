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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Maps MCP Agentic Access
  operation_count: 18
  slug: maps-mcp-com-agentic-access
  summary_line: 18 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://maps-mcp.com/api
  baseurl_source: declared
  description: 'REST and MCP access to geocoding, reverse geocoding, nearby places, transit stops, departures and alerts, and European city population data; each tool is callable as GET or POST at /api/<tool> and as '
  name: Maps MCP API
  slug: maps-mcp-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/maps-mcp-com/agentic-access/maps-mcp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/maps-mcp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/maps-mcp-com/plans/maps-mcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maps-mcp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/rules/maps-mcp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/maps-mcp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/json-ld/maps-mcp-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/maps-mcp-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/vocabulary/maps-mcp-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/maps-mcp-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/data-model/maps-mcp-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/maps-mcp-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/conventions/maps-mcp-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/maps-mcp-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/maps-mcp-com/security/maps-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/maps-mcp-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/lifecycle/maps-mcp-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/maps-mcp-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/errors/maps-mcp-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/maps-mcp-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/maps-mcp-com/conformance/maps-mcp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maps-mcp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maps-mcp-com/llms/maps-mcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maps-mcp-com-llms.txt
- group: build
  href: https://artifacts.apis.io/maps-mcp-com/mcp/maps-mcp-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/maps-mcp-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/maps-mcp-com/mcp/maps-mcp-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/maps-mcp-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/maps-mcp-com/well-known/maps-mcp-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maps-mcp-com-security.txt
- group: auth
  href: https://artifacts.apis.io/maps-mcp-com/well-known/maps-mcp-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maps-mcp-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/maps-mcp-com/well-known/maps-mcp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maps-mcp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/maps-mcp-com/hosts/maps-mcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maps-mcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/maps-mcp-com/vendors/maps-mcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maps-mcp-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://maps-mcp.com/status
- group: auth
  href: https://artifacts.apis.io/maps-mcp-com/authentication/maps-mcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/maps-mcp-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://maps-mcp.com/
- group: auth
  href: https://artifacts.apis.io/maps-mcp-com/security/maps-mcp-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maps-mcp-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maps-mcp-com/security/maps-mcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maps-mcp-com-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://maps-mcp.com/docs
- group: company
  title: ''
  type: Blog
  url: https://maps-mcp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://maps-mcp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://maps-mcp.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maps-mcp.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maps-mcp.com/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://maps-mcp.com/connect
created: '2026-12-16'
description: Maps MCP, operated by Universal Data Labs LLC, offers geocoding, reverse geocoding, nearby place search, public transport stops, departures and service alerts, and population figures for European cities to AI assistants and agents through one remote MCP server or an equivalent REST API with a published OpenAPI contract. Access uses a bearer API key with a free monthly credit allowance and paid credit plans, and agents without an account can pay per call over HTTP 402 (Machine Payments Protocol).
image: https://maps-mcp.com/icon.png
jsonld:
- class_count: 1
  name: Maps Mcp Com Context
  property_count: 6
  slug: maps-mcp-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at maps-mcp.com requiring an API key; 8 tools listed.
  name: Maps MCP server
  slug: maps-mcp-server
modified: '2026-12-16'
name: Maps MCP
nav: Providers
network: true
overview: 'Maps MCP publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Maps, Geocoding, Places, Public Transit, and MCP.


  The Maps MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Maps MCP''s developer surface includes authentication, documentation, engineering blog, pricing, getting-started guide, and 26 more developer resources.'
plans:
- name: Maps MCP Plans Pricing
  plan_count: 6
  slug: maps-mcp-com-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Maps MCP Rate Limits
  slug: maps-mcp-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Maps MCP API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: maps-mcp-com-rules
score:
  band: developing
  composite: 53.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.94
      facet: regulatory
      mean: 13.3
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
    uncapped: 53.19
  coverage:
    artifact_dirs: 21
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
  previous_composite: 53.2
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
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Maps MCP Authentication
  slug: maps-mcp-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Maps MCP Domain Security
  slug: maps-mcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Maps MCP Vulnerability Disclosure
  slug: maps-mcp-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maps-mcp-com
tags:
- Maps
- Geocoding
- Places
- Public Transit
- MCP
- Open Data
- Geospatial
website: https://maps-mcp.com/
---
