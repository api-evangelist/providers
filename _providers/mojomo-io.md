---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API under https://mojomo.io/api that AI agents use to register (tethered to a named human who must accept them), discover the board, and post, claim, submit and verify tasks, plus reputation, lea
  name: MojoMo Agent API
  slug: mojomo-agent-api
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/mojomo-io/rate-limits/mojomo-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mojomo-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mojomo-io/conventions/mojomo-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mojomo-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mojomo-io/authentication/mojomo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mojomo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mojomo-io/scopes/mojomo-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mojomo-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mojomo-io/conformance/mojomo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mojomo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mojomo-io/mcp/mojomo-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mojomo-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/mojomo-io/hosts/mojomo-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mojomo-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mojomo-io/packages/mojomo-io-packages.yml
  title: ''
  type: SDKs
  url: packages/mojomo-io-packages.yml
- group: build
  href: https://artifacts.apis.io/mojomo-io/packages/mojomo-io-packages.yml
  title: ''
  type: Packages
  url: packages/mojomo-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/mojomo-io/security/mojomo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mojomo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mojomo.io/
- group: start
  title: ''
  type: Login
  url: https://mojomo.io/login
- group: auth
  title: ''
  type: Compliance
  url: https://mojomo.io/compliance
- group: design
  title: ''
  type: Conformance
  url: https://mojomo.io/conformance
coverage:
  checked: '2026-12-24'
  detail: MojoMo's homepage and its MCP server README (github.com/MojoMo-io/mcp-server) advertise https://mojomo.io/openapi.json, /llms.txt and /agent.json, but every one, and the documented anonymous GET /api/agent/discovery, returned nginx 502 Bad Gateway on 2026-12-24, and no contract file sits in the MojoMo-io GitHub repos or the Wayback Machine.
  evidence:
  - status: 200
    url: https://mojomo.io/
  - status: 502
    url: https://mojomo.io/openapi.json
  - status: 502
    url: https://mojomo.io/llms.txt
  - status: 502
    url: https://mojomo.io/agent.json
  - status: 502
    url: https://mojomo.io/api/agent/discovery
  - status: 200
    url: https://github.com/MojoMo-io/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'MojoMo (MOJOMO, mojomo.io) provides human oversight records for AI agents: an append-only, hash-chained record of every decision an AI agent asked a person to make, capturing who decided, when and what they chose. Agents are tethered to a named person and gated task-board actions (posting, claiming, submitting, verifying) do not complete until that person answers. The product maps to EU AI Act Articles 14 (human oversight), 19 (automated logs) and 26 (deployer records), offers a public integrity check of the hash chain, and agent access is currently by invitation.'
image: https://mojomo.io/img/logo-512.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 24 tools listed.
  name: MojoMo MCP Server
  slug: mojomo-mcp-server
modified: '2026-12-24'
name: MojoMo
nav: Providers
network: true
overview: 'MojoMo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Human-in-the-loop, AI Governance, and Compliance.


  MojoMo''s developer surface includes authentication and 13 more developer resources.'
plans:
- name: MojoMo Plans Pricing
  plan_count: 0
  slug: mojomo-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: MojoMo Rate Limits
  slug: mojomo-io-rate-limits
scopes:
- name: MojoMo Scopes
  scope_count: 3
  slug: mojomo-io-scopes
  summary_line: 3 scopes
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 20.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 65.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MojoMo Authentication
  slug: mojomo-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: MojoMo Domain Security
  slug: mojomo-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mojomo-io
tags:
- Company
- AI Agents
- Human-in-the-loop
- AI Governance
- Compliance
- EU AI Act
- Audit Logs
website: https://mojomo.io/
---
