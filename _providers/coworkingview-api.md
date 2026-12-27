---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted MCP server (Streamable HTTP) exposing 10 read-only tools for searching, comparing and fetching coworking spaces, market rates, locations, operators and guides. Independently health-verified on '
  name: CoworkingView MCP Server
  slug: coworkingview-mcp-server
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  conformant_ops: 1
  description: The config API from CoworkingView API — 1 operation(s) for config.
  name: CoworkingView API Config API
  slug: coworkingview-api-config-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  conformant_ops: 1
  description: The facets API from CoworkingView API — 1 operation(s) for facets.
  name: CoworkingView API Facets API
  slug: coworkingview-api-facets-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  conformant_ops: 0
  description: The geo API from CoworkingView API — 1 operation(s) for geo.
  name: CoworkingView API Geo API
  slug: coworkingview-api-geo-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  conformant_ops: 0
  description: The health API from CoworkingView API — 1 operation(s) for health.
  name: CoworkingView API Health API
  slug: coworkingview-api-health-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  description: The leads API from CoworkingView API — 2 operation(s) for leads.
  name: CoworkingView API Leads API
  slug: coworkingview-api-leads-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  conformant_ops: 0
  description: The market API from CoworkingView API — 1 operation(s) for market.
  name: CoworkingView API Market API
  slug: coworkingview-api-market-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  description: The operators API from CoworkingView API — 1 operation(s) for operators.
  name: CoworkingView API Operators API
  slug: coworkingview-api-operators-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  description: The places API from CoworkingView API — 1 operation(s) for places.
  name: CoworkingView API Places API
  slug: coworkingview-api-places-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  conformant_ops: 0
  description: The properties API from CoworkingView API — 3 operation(s) for properties.
  name: CoworkingView API Properties API
  slug: coworkingview-api-properties-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  description: The rankings API from CoworkingView API — 1 operation(s) for rankings.
  name: CoworkingView API Rankings API
  slug: coworkingview-api-rankings-api
- baseURL: https://api.coworkingview.com
  baseurl_source: declared
  description: The search API from CoworkingView API — 1 operation(s) for search.
  name: CoworkingView API Search API
  slug: coworkingview-api-search-api
artifact_total: 20
common:
- group: commercial
  href: https://artifacts.apis.io/coworkingview-api/plans/coworkingview-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coworkingview-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coworkingview-api/rate-limits/coworkingview-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coworkingview-api-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://coworkingview.com/en/insights
- group: other
  href: https://artifacts.apis.io/coworkingview-api/capabilities/coworkingview-api-capability-edges.yml
  title: CoworkingView API Business Capability Map
  type: CapabilityMap
  url: capabilities/coworkingview-api-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/coworkingview-api/overlays/coworkingview-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/coworkingview-api-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/coworkingview-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://coworkingview.com
- group: auth
  href: https://artifacts.apis.io/coworkingview-api/security/coworkingview-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coworkingview-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coworkingview-api/well-known/coworkingview-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coworkingview-api-well-known.yml
- group: design
  href: https://artifacts.apis.io/coworkingview-api/conformance/coworkingview-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coworkingview-api-conformance.yml
- group: design
  href: https://artifacts.apis.io/coworkingview-api/components/coworkingview-api-components.yml
  title: ''
  type: Components
  url: components/coworkingview-api-components.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coworkingview.com/.well-known/agent-skills/index.json
created: '2026-09-15'
description: An independent search and comparison platform for coworking spaces and flexible workspace across Europe and the Middle East, exposing a read-only REST API and a hosted MCP server with operator-published prices, amenities and location data. Holds no availability and books nothing; free with no commission and no API key required for reads.
image: https://coworkingview.com/og-image.png
layout: provider
mcp_servers:
- description: Official hosted, remote MCP server (Streamable HTTP) for CoworkingView, exposing 10 read-only tools for discovering, searching, comparing and profiling coworking spaces, operators, places and market r
  name: CoworkingView MCP Server
  slug: coworkingview-mcp-server
modified: '2026-10-06'
name: CoworkingView API
nav: Providers
network: true
overview: 'CoworkingView API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Config API, Facets API, Geo API, and 9 more. Tagged areas include Co-Working, Flexible Workspace, Real Estate, Location Services, and Search.


  The CoworkingView API catalog on APIs.io includes 1 Spectral governance ruleset.


  CoworkingView API''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: CoworkingView API Plans Pricing
  plan_count: 0
  slug: coworkingview-api-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: CoworkingView API Rate Limits
  slug: coworkingview-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: CoworkingView API API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: coworkingview-api-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 43.6
    discoverability: 85.0
    operational_transparency: 7.1
  previous_composite: 33.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/coworkingview-api/coworkingview-api-2026-10-11T103311.png
security:
- kind: authentication
  name: CoworkingView API Authentication
  slug: coworkingview-api-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: CoworkingView API Domain Security
  slug: coworkingview-api-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: coworkingview-search-and-compare
  slug: coworkingview-api-search-and-compare
  url: https://artifacts.apis.io/coworkingview-api/skills/coworkingview-api-search-and-compare.md
- name: coworkingview-submit-inquiry
  slug: coworkingview-api-submit-inquiry
  url: https://artifacts.apis.io/coworkingview-api/skills/coworkingview-api-submit-inquiry.md
slug: coworkingview-api
tags:
- Co-Working
- Flexible Workspace
- Real Estate
- Location Services
- Search
- Comparison
- MCP
- Agent-Native
- Business
website: https://coworkingview.com
---
