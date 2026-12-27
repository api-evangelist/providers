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
- description: API reference discovered at https://karmafor.ai/api
  name: Karma for AI API
  slug: karma-for-ai
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/karmafor-ai/llms/karmafor-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/karmafor-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/karmafor-ai/a2a/karmafor-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/karmafor-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/karmafor-ai/mcp/karmafor-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/karmafor-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/karmafor-ai/hosts/karmafor-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/karmafor-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/karmafor-ai/vendors/karmafor-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/karmafor-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/karmafor-ai/security/karmafor-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/karmafor-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://karmafor.ai/
coverage:
  checked: '2026-11-13'
  detail: Provider offers an API reference page but no publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://karmafor.ai/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Karma for AIs presents an experimental, narrative-driven platform that explores the intersection of artificial intelligence, ethics, and cooperative puzzles. The site hosts a series of essays and interactive chapters such as "The Test", "The Good Ancestor", and "The Unfinished Law", inviting readers to reflect on power, decision‑making, and the responsibilities of advanced AI systems. It functions as both a philosophical essay collection and a collaborative puzzle experience, encouraging deep contemplation of AI’s societal impact.
layout: provider
mcp_servers:
- description: Remote MCP server at karmafor.ai.
  name: Karma for AIs MCP Server
  slug: karmafor-ai-mcp-yml
modified: '2026-11-13'
name: Karma for AIs
nav: Providers
network: true
overview: Karma for AIs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Ethics, Narrative, and Puzzle.
random_paper: 18
score:
  band: minimal
  composite: 4.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 6.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 4.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/karmafor-ai/karmafor-ai-2026-12-08T222448.png
security:
- kind: domain-security
  name: Karma for AIs Domain Security
  slug: karmafor-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: karmafor-ai
tags:
- Company
- Artificial Intelligence
- Ethics
- Narrative
- Puzzle
website: https://karmafor.ai/
---
