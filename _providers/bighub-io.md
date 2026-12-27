---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    mcp_registry_listing: listed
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Decision API for AI agent actions: evaluate a proposed action, receive a structured recommendation, report the outcome, and manage cases, precedents, calibration, simulations, operating constraints, a'
  name: BIGHUB API
  slug: bighub-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/bighub-io/plans/bighub-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bighub-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/bighub-io/authentication/bighub-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bighub-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/bighub-io/mcp/bighub-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bighub-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/bighub-io/hosts/bighub-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/bighub-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/bighub-io/packages/bighub-io-packages.yml
  title: ''
  type: SDKs
  url: packages/bighub-io-packages.yml
- group: build
  href: https://artifacts.apis.io/bighub-io/packages/bighub-io-packages.yml
  title: ''
  type: Packages
  url: packages/bighub-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/bighub-io/security/bighub-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bighub-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bighub.io/
coverage:
  checked: '2026-12-24'
  detail: bighub.io (the Website and the documented API base api.bighub.io) returns NXDOMAIN from the .io authoritative servers and github.com/bighub-io/bighub is 404, leaving only npm/PyPI releases last published March and May 2026.
  evidence:
  - status: NXDOMAIN
    url: dns:bighub.io
  - status: no response (NXDOMAIN)
    url: https://bighub.io/
  - status: no response (NXDOMAIN)
    url: https://api.bighub.io/
  - status: 404
    url: https://api.github.com/repos/bighub-io/bighub
  - status: 200
    url: https://registry.npmjs.org/@bighub%2fbighub-mcp
  reason: defunct
  state: none
created: '2026-12-24'
description: 'BIGHUB published a decision layer for autonomous AI agents: an API (default base https://api.bighub.io) that evaluates a proposed agent or IT action, returns a structured recommendation (proceed, pause for review, ask for more context), records outcomes and learns from them, with operating constraints, approvals and a kill switch. It shipped a stdio MCP server (@bighub/bighub-mcp on npm, listed in the official MCP registry as io.bighub/mcp) and Python SDKs (bighub, bighub-openai). As of 2026-12-24 the bighub.io domain no longer resolves (NXDOMAIN) and its GitHub repository is gone.'
layout: provider
mcp_servers:
- description: Decision learning for AI agent actions. Evaluate, score, decide, and learn from outcomes.
  name: BIGHUB MCP Server
  slug: io-bighub-mcp
modified: '2026-12-24'
name: BIGHUB
nav: Providers
network: true
overview: 'BIGHUB is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Governance, Decision Intelligence, and MCP.


  BIGHUB''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: BIGHUB Plans Pricing
  plan_count: 1
  slug: bighub-io-plans-pricing
random_paper: 6
score:
  band: emerging
  composite: 12.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 61.7
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BIGHUB Authentication
  slug: bighub-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BIGHUB Domain Security
  slug: bighub-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bighub-io
tags:
- Company
- AI Agents
- Agent Governance
- Decision Intelligence
- MCP
- SDK
website: https://bighub.io/
---
