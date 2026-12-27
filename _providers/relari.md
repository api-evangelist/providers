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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server hosted on the Agent Contracts documentation site. It lets an agent search and read the public Agent Contracts documentation (a framework from Relari for defining, '
  name: Relari Agent Contracts Docs MCP
  slug: agent-contracts-docs-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/relari/llms/relari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/relari-llms.txt
- group: other
  href: https://artifacts.apis.io/relari/a2a/relari-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/relari-a2a.yml
- group: agent
  href: https://artifacts.apis.io/relari/mcp/relari-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/relari-mcp.yml
- group: agent
  href: https://artifacts.apis.io/relari/well-known/relari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/relari-well-known.yml
- group: other
  href: https://artifacts.apis.io/relari/hosts/relari-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/relari-hosts.yml
- group: other
  href: https://artifacts.apis.io/relari/vendors/relari-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/relari-vendors.yml
- group: build
  href: https://artifacts.apis.io/relari/packages/relari-packages.yml
  title: ''
  type: SDKs
  url: packages/relari-packages.yml
- group: build
  href: https://artifacts.apis.io/relari/packages/relari-packages.yml
  title: ''
  type: Packages
  url: packages/relari-packages.yml
- group: auth
  href: https://artifacts.apis.io/relari/security/relari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/relari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.relari.ai/
- group: company
  title: ''
  type: Blog
  url: https://blog.relari.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/relari-ai
- group: docs
  title: ''
  type: Documentation
  url: https://continuous-eval.docs.relari.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://agent-contracts.relari.ai/introduction
created: '2026-12-23'
description: 'Relari, Inc. is a Y Combinator-backed company that now builds robot dexterity from human biomechanics: a lightweight surface-EMG armband captures the muscle force signals behind natural human demonstrations so a force-aware foundation model can transfer them to robot manipulation. It began as an LLM-evaluation company and still publishes that work as open source -- the continuous-eval evaluation library, the Agent Contracts framework for verifying and certifying AI agents (whose docs site serves an anonymous remote MCP server), and Python packages on PyPI. The legacy Relari cloud API host no longer resolves.'
image: https://www.relari.ai/og-image.png
layout: provider
mcp_servers:
- description: Relari's Agent Contracts documentation site (agent-contracts.relari.ai, Mintlify-hosted) serves a remote MCP server at /mcp that searches and reads the public docs. It is a documentation-retrieval sur
  name: Agent Contracts documentation MCP server
  slug: agent-contracts
modified: '2026-12-23'
name: Relari
nav: Providers
network: true
overview: 'Relari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Physical AI, LLM Evaluation, and AI Agents.


  Relari''s developer surface includes engineering blog, documentation, and 12 more developer resources.'
plans:
- name: Relari Plans Pricing
  plan_count: 0
  slug: relari-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Relari Rate Limits
  slug: relari-rate-limits
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 4.8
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Relari Domain Security
  slug: relari-domain-security
  summary_line: TLSv1.3 · HSTS
slug: relari
tags:
- Company
- Robotics
- Physical AI
- LLM Evaluation
- AI Agents
- Open Source
- MCP
- Python
website: https://www.relari.ai/
---
