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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/omeletteindex-com/mcp/omeletteindex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/omeletteindex-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/omeletteindex-com/hosts/omeletteindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/omeletteindex-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/omeletteindex-com/security/omeletteindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omeletteindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://omeletteindex.com/
- group: other
  title: ''
  type: Image
  url: https://omeletteindex.com/icon.svg?icon.3qvl4kb9bu6q2.svg
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract found; only an MCP endpoint returned 406.
  evidence:
  - status: 406
    url: https://api.omeletteindex.com/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: The Omelette Index provides a comparative analysis of regional purchasing power using a standardized plain omelette baseline. Created by Intuitive Bricks AB, it offers data visualizations and API access to explore economic indicators across countries.
layout: provider
mcp_servers:
- description: Remote MCP server at api.omeletteindex.com.
  name: The Omelette Index MCP Server
  slug: omeletteindex-com-mcp-yml
modified: '2026-11-19'
name: The Omelette Index
nav: Providers
network: true
overview: The Omelette Index is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Economics, Data, Visualization, and Open Data.
random_paper: 3
score:
  band: minimal
  composite: 2.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 4.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.17
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 40.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 2.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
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
  name: The Omelette Index Domain Security
  slug: omeletteindex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: omeletteindex-com
tags:
- Economics
- Data
- Visualization
- Open Data
website: https://omeletteindex.com/
---
