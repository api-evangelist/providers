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
  score: 7.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/aipp-dev/llms/aipp-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aipp-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/aipp-dev/mcp/aipp-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aipp-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/aipp-dev/hosts/aipp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aipp-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/aipp-dev/security/aipp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aipp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aipp.dev/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://aipp.dev/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are served as HTML shells requiring JavaScript rendering, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://aipp.dev/docs.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AIPP provides infrastructure for digital actions, enabling developers to put a price on API calls, AI tasks, workflows, files, and digital services using Lightning and Base USDC payments. It offers pay-per-action mechanisms, smart tags, and a studio console for creating and managing paid digital experiences, supporting HTTP 402 challenges and L402 standards.
layout: provider
mcp_servers:
- description: Remote MCP server at aipp.dev.
  name: AIPP MCP Server
  slug: aipp-dev-mcp-yml
modified: '2026-11-01'
name: AIPP
nav: Providers
network: true
overview: AIPP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lightning, Base Usdc, Digital Actions, Developer Tools, and AI Agents.
random_paper: 30
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.83
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 6.3
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.8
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
screenshot: https://apis.io/screenshots/aipp-dev/aipp-dev-2026-12-08T092304.png
security:
- kind: domain-security
  name: AIPP Domain Security
  slug: aipp-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aipp-dev
tags:
- Lightning
- Base Usdc
- Digital Actions
- Developer Tools
- AI Agents
website: https://aipp.dev/
---
