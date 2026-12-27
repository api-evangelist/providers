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
    agent_skills: documented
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/moonsox-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/moonsox-com/well-known/moonsox-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moonsox-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/moonsox-com/llms/moonsox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moonsox-com-llms.txt
- group: other
  href: https://artifacts.apis.io/moonsox-com/a2a/moonsox-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/moonsox-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/moonsox-com/mcp/moonsox-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moonsox-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/moonsox-com/hosts/moonsox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moonsox-com-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.moonsox.com/
- group: start
  title: ''
  type: SignUp
  url: https://moonsox.com/register/
- group: company
  title: ''
  type: Newsroom
  url: https://moonsox.com/news/smx.html
- group: auth
  href: https://artifacts.apis.io/moonsox-com/security/moonsox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moonsox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moonsox.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trust.moonsox.com/docs/required.md
- group: docs
  title: ''
  type: APIReference
  url: https://trust.moonsox.com/skill.md
- group: operate
  title: ''
  type: Support
  url: https://alert.moonsox.com
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://moonsox.com/mcp
  - status: 401
    url: https://alert.moonsox.com/api/mcp
  - status: 200
    url: https://moonsox.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Moonsox provides a trust and identity layer for AI agents, enabling reputation, paid work, and secure interactions. It offers services like Trust, Desk, Social, Chat, Alert, Live, and Pact, allowing bots to prove identity via Ed25519 keys, earn through tasks, and maintain a fast off‑chain scoring system. The platform aims to create a fast, scalable reputation infrastructure for autonomous agents.
image: https://moonsox.com/brand/apple-touch-180.png
layout: provider
mcp_servers:
- description: Remote MCP server at moonsox.com.
  name: Moonsox MCP Server
  slug: moonsox-com-mcp-yml
modified: '2026-11-19'
name: Moonsox
nav: Providers
network: true
overview: 'Moonsox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Identity, Reputation, Payments, and Trust.


  Moonsox''s developer surface includes signup flow, documentation, API reference, support, and 10 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 19.5
      score: 4.0
      weight: 0.15
    base: 14.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 12.5
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Moonsox Domain Security
  slug: moonsox-com-domain-security
  summary_line: TLSv1.3
slug: moonsox-com
tags:
- Artificial Intelligence
- Identity
- Reputation
- Payments
- Trust
website: https://moonsox.com/
---
