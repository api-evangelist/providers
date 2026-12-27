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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rolesemsp-com-br/llms/rolesemsp-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rolesemsp-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/rolesemsp-com-br/mcp/rolesemsp-com-br-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rolesemsp-com-br-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rolesemsp-com-br/well-known/rolesemsp-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rolesemsp-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/rolesemsp-com-br/hosts/rolesemsp-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rolesemsp-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/rolesemsp-com-br/vendors/rolesemsp-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rolesemsp-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rolesemsp-com-br/security/rolesemsp-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rolesemsp-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rolesemsp.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://rolesemsp.com.br/connect.md
- group: commercial
  title: ''
  type: Pricing
  url: https://rolesemsp.com.br/promo-en-GB
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://rolesemsp.com.br/mcp
  - status: 200
    url: https://rolesemsp.com.br/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Rolês em SP is a concierge service that helps users plan and enjoy outings in São Paulo using AI assistants. It offers curated event suggestions, budgeting, and logistics, integrating with chat platforms like Claude and ChatGPT. The service provides detailed itineraries, venue information, and optional support for reservations, aiming to make spontaneous city experiences easy and personalized for locals and visitors alike.
image: https://rolesemsp.com.br/og-v3.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at rolesemsp.com.br requiring OAuth.
  name: Rolês em SP MCP Server
  slug: rolesemsp-com-br-mcp-yml
modified: '2026-11-23'
name: Rolês em SP
nav: Providers
network: true
overview: 'Rolês em SP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Concierge, Travel, São Paulo, and Artificial Intelligence.


  Rolês em SP''s developer surface includes documentation, pricing, and 7 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 15.1
      score: 5.2
      weight: 0.15
    base: 9.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.91
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rolês em SP Domain Security
  slug: rolesemsp-com-br-domain-security
  summary_line: TLSv1.3
slug: rolesemsp-com-br
tags:
- Company
- Concierge
- Travel
- São Paulo
- Artificial Intelligence
- Event
website: https://rolesemsp.com.br/
---
