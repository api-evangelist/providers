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
    agent_card: flavored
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
  score: 6.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Symbolic regression service API (MCP endpoint)
  name: Occam Fit API
  slug: occam-fit-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/occam-fit/llms/occam-fit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/occam-fit-llms.txt
- group: other
  href: https://artifacts.apis.io/occam-fit/a2a/occam-fit-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/occam-fit-a2a.yml
- group: agent
  href: https://artifacts.apis.io/occam-fit/mcp/occam-fit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/occam-fit-mcp.yml
- group: other
  href: https://artifacts.apis.io/occam-fit/hosts/occam-fit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/occam-fit-hosts.yml
- group: auth
  href: https://artifacts.apis.io/occam-fit/security/occam-fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/occam-fit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://occam.fit/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://occam.fit/policy
- group: commercial
  title: ''
  type: Pricing
  url: https://occam.fit/#pricing
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found despite MCP endpoint being reachable.
  evidence:
  - status: 406
    url: https://occam.fit/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Occam provides symbolic regression as a service, offering tools like SINDy and PySR to discover governing equations from data. It supports free tier usage with rate limits and paid tiers with per‑row pricing, accepting payments via USDC on Base or credit card. The platform aims to deliver the simplest equations consistent with user data, facilitating scientific and engineering analysis.
layout: provider
mcp_servers:
- description: Remote MCP server at occam.fit.
  name: Occam MCP Server
  slug: occam-fit-mcp-yml
modified: '2026-11-19'
name: Occam
nav: Providers
network: true
overview: 'Occam is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Machine Learning, Symbolic Regression, Data Analysis, MCP Server, and Open Source.


  Occam''s developer surface includes pricing and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Occam Domain Security
  slug: occam-fit-domain-security
  summary_line: TLSv1.3 · HSTS
slug: occam-fit
tags:
- Machine Learning
- Symbolic Regression
- Data Analysis
- MCP Server
- Open Source
website: https://occam.fit/
---
