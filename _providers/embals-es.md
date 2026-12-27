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
    agent_skills: false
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
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP (Machine-Connect Protocol) provides access to reservoir level data via tools like 'estado_embalse'.
  name: embals-es-mcp
  slug: embals-es-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/embals-es/llms/embals-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embals-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/embals-es/mcp/embals-es-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/embals-es-mcp.yml
- group: agent
  href: https://artifacts.apis.io/embals-es/well-known/embals-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embals-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/embals-es/hosts/embals-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embals-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/embals-es/vendors/embals-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embals-es-vendors.yml
- group: auth
  href: https://artifacts.apis.io/embals-es/security/embals-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embals-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://embals.es/
coverage:
  checked: '2026-11-06'
  detail: Provider only offers MCP endpoint without a machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 405
    url: https://embals.es/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Embals.es provides real-time data on the water levels of reservoirs across Spain. The platform aggregates information from the Spanish Hydrological Information System (SAIH), offering up-to-date percentages of capacity by autonomous community, province, and individual reservoir. Users can view interactive maps, explore detailed statistics, and access weekly bulletins that reflect the current state of water resources throughout the country. This service supports environmental monitoring, water management, and public awareness of reservoir conditions.
image: https://embals.es/og/espana.png?v=2026-11-02
layout: provider
mcp_servers:
- description: Remote MCP server at embals.es.
  name: Embals.es MCP Server
  slug: embals-es-mcp-yml
modified: '2026-11-06'
name: Embals.es
nav: Providers
network: true
overview: Embals.es is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Water, Spain, Real-Time, Reservoirs, and Environment.
random_paper: 9
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.57
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Embals.es Domain Security
  slug: embals-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: embals-es
tags:
- Water
- Spain
- Real-Time
- Reservoirs
- Environment
- Data
website: https://embals.es/
---
