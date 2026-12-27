---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing DeFi yield data and forecasts as documented on the MCP page.
  name: DeFi Garden API
  slug: defi-garden-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/defi-garden/llms/defi-garden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/defi-garden-llms.txt
- group: agent
  href: https://artifacts.apis.io/defi-garden/mcp/defi-garden-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/defi-garden-mcp.yml
- group: agent
  href: https://artifacts.apis.io/defi-garden/well-known/defi-garden-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/defi-garden-well-known.yml
- group: other
  href: https://artifacts.apis.io/defi-garden/hosts/defi-garden-hosts.yml
  title: ''
  type: Hosts
  url: hosts/defi-garden-hosts.yml
- group: other
  href: https://artifacts.apis.io/defi-garden/vendors/defi-garden-vendors.yml
  title: ''
  type: Vendors
  url: vendors/defi-garden-vendors.yml
- group: auth
  href: https://artifacts.apis.io/defi-garden/security/defi-garden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/defi-garden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://defi.garden/
- group: docs
  title: ''
  type: Documentation
  url: https://www.defi.garden/
- group: docs
  title: ''
  type: APIReference
  url: https://www.defi.garden/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://www.defi.garden/plan.html
- group: other
  title: ''
  type: Methodology
  url: https://www.defi.garden/methodology
- group: other
  title: ''
  type: ForecastAccuracy
  url: https://www.defi.garden/forecast-accuracy
- group: other
  title: ''
  type: PoolsDirectory
  url: https://www.defi.garden/pools
- group: other
  title: ''
  type: Protocols
  url: https://www.defi.garden/protocols
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://defi.garden/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.defi.garden/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-05'
  detail: Provider only offers markdown documentation on the MCP page with no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://www.defi.garden/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-05'
description: DeFi Garden provides live, curated DeFi yield data and forecasts across 30+ blockchain protocols. It aggregates pool information from DefiLlama, scoring yields by risk stability and projecting 14‑day APY outlooks. The platform offers a planner tool for goal‑based saving, educational resources, and a virtual yield‑funded card. All data is publicly accessible without authentication, aiming to help users compare and manage DeFi investments responsibly.
image: https://www.defi.garden/og-yield-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.defi.garden.
  name: DeFi Garden MCP Server
  slug: defi-garden-mcp-yml
modified: '2026-11-05'
name: DeFi Garden
nav: Providers
network: true
overview: 'DeFi Garden is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include DeFi, Crypto Data, Token Yields, and Chain Yields.


  DeFi Garden''s developer surface includes documentation, API reference, getting-started guide, and 13 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DeFi Garden Domain Security
  slug: defi-garden-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: defi-garden
tags:
- DeFi
- Crypto Data
- Token Yields
- Chain Yields
website: https://defi.garden/
---
