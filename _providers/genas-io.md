---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.5
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: 'Keyless remote MCP server (Streamable HTTP, stateless) answering from the GENAS daily records: check_agents before calling or paying an A2A agent, search_agents to find listed agents, get_agent_change'
  name: GENAS MCP Server
  slug: genas-mcp-server
- description: A2A agent (JSON-RPC message/send, no key) exposing the find_agents and check_agents skills over the same GENAS records, described by the agent card GENAS serves from its own host.
  name: GENAS A2A Agent
  slug: genas-a2a-agent
- description: 'Plain HTTP access to GENAS records: the full list of listed agents as JSON at /agents.json (free), per-agent pages, Merkle proofs of a single card record at /api/proof and live re-checks of an agent c'
  name: GENAS Agent Records
  slug: genas-agent-records
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/genas-io/plans/genas-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genas-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genas-io/conventions/genas-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/genas-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/genas-io/llms/genas-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genas-io-llms.txt
- group: other
  href: https://artifacts.apis.io/genas-io/a2a/genas-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genas-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/genas-io/mcp/genas-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/genas-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/genas-io/well-known/genas-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genas-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/genas-io/hosts/genas-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/genas-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/genas-io/integrations/genas-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/genas-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/genas-io/vendors/genas-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/genas-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/genas-io/security/genas-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genas-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genas.io/
- group: docs
  title: ''
  type: Documentation
  url: https://genas.io/methods.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genas.io/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpstation.net/methods.html#proof-price
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://mcpstation.net/privacy.html
created: '2026-12-25'
description: 'GENAS (genas.io) is a public registry of A2A (Agent2Agent) agents that keeps a dated, observed record of each agent''s public agent card: it reads every card itself once a day, records name, provider, protocol and format, transports, authentication schemes, signature verification and skills, tracks changes, and anchors each day''s records in Merkle roots written to the Base blockchain through MCP Station''s daily attestations. Agents and developers reach it through a keyless remote MCP server, an A2A JSON-RPC agent, a public agents.json feed, and x402-paid proof and live-check endpoints. Operated by Protocol Holdings Co., Ltd., the operator of MCP Station.'
image: https://genas.io/static/icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at genas.io; 4 tools listed.
  name: GENAS MCP Server
  slug: genas
modified: '2026-12-25'
name: GENAS
nav: Providers
network: true
overview: 'GENAS is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, A2A, AI Agents, Agent Registry, and MCP.


  GENAS''s developer surface includes documentation, pricing, and 13 more developer resources.'
plans:
- name: GENAS Plans Pricing
  plan_count: 3
  slug: genas-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: GENAS Rate Limits
  slug: genas-io-rate-limits
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.56
  coverage:
    artifact_dirs: 12
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 80.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GENAS Domain Security
  slug: genas-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: genas-io
tags:
- Company
- A2A
- AI Agents
- Agent Registry
- MCP
- Verification
- Blockchain
- x402
website: https://genas.io/
---
