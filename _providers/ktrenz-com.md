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
    agent_card: conformant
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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API providing K‑pop metrics and cultural data.
  name: KTRENZ API
  slug: api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ktrenz-com/llms/ktrenz-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ktrenz-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ktrenz-com/a2a/ktrenz-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ktrenz-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ktrenz-com/mcp/ktrenz-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ktrenz-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/ktrenz-com/hosts/ktrenz-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ktrenz-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ktrenz-com/vendors/ktrenz-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ktrenz-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ktrenz-com/security/ktrenz-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ktrenz-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ktrenz.com/
coverage:
  checked: '2026-11-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://ktrenz.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-14'
description: KTRENZ is an English‑first K‑pop data platform that measures and publishes first‑party metrics on the Korean wave, including AI‑citation reach per release, 7‑day artist velocity, and event storylines. It offers a free public API and MCP server for developers to access this cultural data.
layout: provider
mcp_servers:
- description: Remote MCP server at ktrenz.com.
  name: KTRENZ MCP Server
  slug: ktrenz-com-mcp-yml
modified: '2026-11-14'
name: KTRENZ
nav: Providers
network: true
overview: KTRENZ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include K-pop, Data, Culture, and Music.
random_paper: 34
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.6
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
screenshot: https://apis.io/screenshots/ktrenz-com/ktrenz-com-2026-12-08T223523.png
security:
- kind: domain-security
  name: KTRENZ Domain Security
  slug: ktrenz-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ktrenz-com
tags:
- K-pop
- Data
- Culture
- Music
website: https://ktrenz.com/
---
