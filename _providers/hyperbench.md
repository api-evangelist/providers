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
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/hyperbench/mcp/hyperbench-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hyperbench-mcp.yml
- group: other
  href: https://artifacts.apis.io/hyperbench/hosts/hyperbench-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hyperbench-hosts.yml
- group: build
  href: https://artifacts.apis.io/hyperbench/integrations/hyperbench-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hyperbench-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hyperbench/vendors/hyperbench-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hyperbench-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hyperbench/security/hyperbench-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hyperbench-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hyperbench.ai/
- group: company
  title: ''
  type: Blog
  url: https://hyperbench.ai/blog/
- group: other
  title: ''
  type: Leadership
  url: https://hyperbench.ai/team/
- group: start
  title: ''
  type: Login
  url: https://app.hyperbench.ai/
- group: operate
  title: ''
  type: Contact
  url: https://hyperbench.ai/chat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hyperbench
- group: other
  title: ''
  type: X
  url: https://x.com/hyperbenchai
created: '2026-12-16'
description: 'Hyperbench (YC F26) builds AI agents for hardware and software systems development: agents that understand a system, trace issues across code and hardware, work across repositories, reproduce failures on a real test bench, delegate fixes, and verify changes by retesting on real hardware before draft pull requests are reviewed. It runs locally on the customer''s own infrastructure and bench hardware with shared team context, and is currently in private beta. Founded by Justin Leong (ex-Anduril) and Ivan Ge (ex-OpenAI). No public API documentation is published.'
image: https://hyperbench.ai/brand/hyperbench-social.png
layout: provider
mcp_servers:
- description: Hyperbench Workspace is an open-source (MIT) local package that exposes a project's repositories, documents (PDFs), system diagram and SSH test benches to the user's own AI agent through an MCP server
  name: Hyperbench MCP Server
  slug: hyperbench-mcp-server
modified: '2026-12-16'
name: Hyperbench
nav: Providers
network: true
overview: 'Hyperbench is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Hardware-in-the-Loop, Embedded Systems, and Developer Tools.


  Hyperbench''s developer surface includes engineering blog and 11 more developer resources.'
plans:
- name: Hyperbench Plans Pricing
  plan_count: 0
  slug: hyperbench-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Hyperbench Rate Limits
  slug: hyperbench-rate-limits
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 7.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.74
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hyperbench Domain Security
  slug: hyperbench-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hyperbench
tags:
- Company
- AI Agents
- Hardware-in-the-Loop
- Embedded Systems
- Developer Tools
- Testing
- Y Combinator
website: https://hyperbench.ai/
---
