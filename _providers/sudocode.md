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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: full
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
  score: 12.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/sudocode/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/sudocode/cli/sudocode-cli.yml
  title: ''
  type: CLI
  url: cli/sudocode-cli.yml
- group: agent
  href: https://artifacts.apis.io/sudocode/mcp/sudocode-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sudocode-mcp.yml
- group: other
  href: https://artifacts.apis.io/sudocode/hosts/sudocode-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sudocode-hosts.yml
- group: build
  href: https://artifacts.apis.io/sudocode/integrations/sudocode-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sudocode-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sudocode/vendors/sudocode-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sudocode-vendors.yml
- group: build
  href: https://artifacts.apis.io/sudocode/packages/sudocode-packages.yml
  title: ''
  type: SDKs
  url: packages/sudocode-packages.yml
- group: build
  href: https://artifacts.apis.io/sudocode/packages/sudocode-packages.yml
  title: ''
  type: Packages
  url: packages/sudocode-packages.yml
- group: auth
  href: https://artifacts.apis.io/sudocode/security/sudocode-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sudocode-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sudocode.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sudocode-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/sudocode-ai/sudocode
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/sudocode-ai/sudocode#quick-start
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/T3kR4EzQ6V
- group: other
  title: ''
  type: X
  url: https://x.com/sudocode_ai
created: '2026-12-23'
description: sudocode is an open-source (Apache-2.0), Y Combinator-backed, lightweight context management and agent orchestration tool for coding agents that lives in your git repository. It captures user intent as durable specs and agent work as issues (Markdown + YAML for humans, JSONL + SQLite for machines), links them in a dependency graph, and exposes them to agents through a CLI (sudocode/sdc), a local stdio MCP server (sudocode-mcp), a local web server, a Claude Code plugin and an agent skill. It has no hosted API; integrations sync with Beads, GitHub Spec-Kit, OpenSpec and GitHub. The site footer names the entity "sudocode AI".
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 29 tools listed.
  name: sudocode MCP Server
  slug: sudocode
modified: '2026-12-24'
name: sudocode
nav: Providers
network: true
overview: 'sudocode is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Coding Agents, Developer Tools, and Open Source.


  sudocode''s developer surface includes CLI, getting-started guide, support, and 12 more developer resources.'
plans:
- name: sudocode Plans Pricing
  plan_count: 0
  slug: sudocode-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: sudocode Rate Limits
  slug: sudocode-rate-limits
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 13.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 45.0
    operational_transparency: 4.8
  provenance:
    mcp: first-party
    skills: first-party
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
  name: sudocode Domain Security
  slug: sudocode-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: sudocode
  slug: sudocode-sudocode
  url: https://artifacts.apis.io/sudocode/skills/sudocode-sudocode.md
slug: sudocode
tags:
- Company
- AI Agents
- Coding Agents
- Developer Tools
- Open Source
- MCP
- CLI
- Spec-Driven Development
- Context Management
website: https://www.sudocode.ai
---
