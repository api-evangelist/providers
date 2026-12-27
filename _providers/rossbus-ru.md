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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rossbus-ru/llms/rossbus-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rossbus-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/rossbus-ru/mcp/rossbus-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rossbus-ru-mcp.yml
- group: other
  href: https://artifacts.apis.io/rossbus-ru/hosts/rossbus-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rossbus-ru-hosts.yml
- group: auth
  href: https://artifacts.apis.io/rossbus-ru/security/rossbus-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rossbus-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rossbus.ru/
coverage:
  checked: '2026-11-23'
  detail: The provider's website returns a JavaScript shell with no machine-readable documentation.
  evidence:
  - status: 200
    url: https://rossbus.ru/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: Rossbus is a Russian online platform that aggregates bus schedules, routes, and ticket pricing across the entire country. It provides users with up-to-date timetables, distance calculations, and fare comparisons from multiple partner operators, while clearly indicating that ticket purchases must be completed on partner sites. The service continuously updates data weekly and covers thousands of cities and routes, aiming to simplify intercity travel planning for Russian passengers.
image: https://rossbus.ru/og/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at rossbus.ru.
  name: Rossbus MCP Server
  slug: rossbus-ru-mcp-yml
modified: '2026-11-23'
name: Rossbus
nav: Providers
network: true
overview: Rossbus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Travel, Russia, Bus Schedules, and Aggregator.
random_paper: 21
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.9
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
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 3.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rossbus Domain Security
  slug: rossbus-ru-domain-security
  summary_line: TLSv1.3 · HSTS
slug: rossbus-ru
tags:
- Transportation
- Travel
- Russia
- Bus Schedules
- Aggregator
website: https://rossbus.ru/
---
