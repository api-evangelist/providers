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
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/weldra-dev/llms/weldra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weldra-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/weldra-dev/mcp/weldra-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weldra-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/weldra-dev/well-known/weldra-dev-parley-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/weldra-dev-parley-security.txt
- group: agent
  href: https://artifacts.apis.io/weldra-dev/well-known/weldra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weldra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/weldra-dev/hosts/weldra-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weldra-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/weldra-dev/vendors/weldra-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weldra-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/weldra-dev/security/weldra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weldra-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://weldra.dev/
coverage:
  checked: '2026-11-28'
  detail: MCP endpoint parley.weldra.dev/mcp requires authentication (401) preventing contract discovery.
  evidence:
  - status: 401
    url: https://parley.weldra.dev/mcp
  reason: auth-required
  state: gated
created: '2026-11-28'
description: Weldra builds infrastructure for AI agents that enables coordination, authorization, and audit trails within engineering teams. Its Parley product provides asynchronous handoffs, human escalation via Telegram, and an append‑only record of agent interactions. The upcoming Reeve product offers policy checks, just‑in‑time scoped credentials, and human approval for high‑impact tool calls.
image: https://weldra.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at parley.weldra.dev.
  name: Weldra MCP Server
  slug: weldra-dev-mcp-yml
modified: '2026-11-28'
name: Weldra
nav: Providers
network: true
overview: Weldra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Infrastructure, Agent Coordination, and Authorization.
random_paper: 3
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.8
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Weldra Domain Security
  slug: weldra-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: weldra-dev
tags:
- AI Infrastructure
- Agent Coordination
- Authorization
website: https://weldra.dev/
---
