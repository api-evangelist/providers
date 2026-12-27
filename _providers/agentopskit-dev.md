---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted streamable-HTTP MCP server exposing the lint_constitution tool, which checks the markdown of a CLAUDE.md-style agent constitution file against operational-guardrail patterns and returns PASS/FA
  name: Constitution Lint MCP Server
  slug: constitution-lint-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/agentopskit-dev/plans/agentopskit-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentopskit-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentopskit-dev/conventions/agentopskit-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentopskit-dev-conventions.yml
- group: agent
  href: https://artifacts.apis.io/agentopskit-dev/mcp/agentopskit-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentopskit-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentopskit-dev/hosts/agentopskit-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentopskit-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentopskit-dev/vendors/agentopskit-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentopskit-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentopskit-dev/packages/agentopskit-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/agentopskit-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/agentopskit-dev/packages/agentopskit-dev-packages.yml
  title: ''
  type: Packages
  url: packages/agentopskit-dev-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentopskit.dev/
- group: auth
  href: https://artifacts.apis.io/agentopskit-dev/security/agentopskit-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentopskit-dev-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://joeyycli.github.io/agent-ops-kit-guide/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joeyycli
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/joeyycli/constitution-lint-action
- group: company
  title: ''
  type: Blog
  url: https://joeyycli.github.io/agent-ops-kit-guide/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://joeyverse570.gumroad.com/l/tuccv
created: '2026-12-24'
description: Agent Ops Kit (agentopskit.dev) is a small independent project, credited in its MIT license to Agent Ops Kit (joeyycli), that publishes tooling and guides for running Claude Code and other LLM agent CLIs as scheduled, unattended processes. Its machine surface is constitution-lint, a heuristic linter for CLAUDE.md-style agent constitution files exposed as a hosted streamable-HTTP MCP server at www.agentopskit.dev/mcp, a GitHub Action, a pre-commit hook and a Claude Code plugin; a paid starter kit is sold on Gumroad. The agentopskit.dev homepage itself is a JavaScript visit counter with a public chat box.
image: https://www.agentopskit.dev/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.agentopskit.dev over streamable HTTP; 1 tool listed.
  name: Agent Ops Kit MCP Server
  slug: constitution-lint
modified: '2026-12-24'
name: Agent Ops Kit
nav: Providers
network: true
overview: 'Agent Ops Kit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, Linting, and Developer Tools.


  Agent Ops Kit''s developer surface includes documentation, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Agent Ops Kit Plans Pricing
  plan_count: 1
  slug: agentopskit-dev-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Agent Ops Kit Rate Limits
  slug: agentopskit-dev-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 16.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.17
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Agent Ops Kit Domain Security
  slug: agentopskit-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agentopskit-dev
tags:
- Company
- AI Agents
- MCP
- Linting
- Developer Tools
- Claude Code
- Agent Operations
website: https://www.agentopskit.dev/
---
