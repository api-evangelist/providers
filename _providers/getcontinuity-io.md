---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Local stdio Model Context Protocol server (npm @continuity/mcp, alias continuity-mcp) that gives AI coding assistants tools to log, search and recall project decisions, maintain session notes and inst
  name: Continuity MCP Server
  slug: continuity-mcp-server
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/getcontinuity-io/conformance/getcontinuity-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getcontinuity-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/getcontinuity-io/plans/getcontinuity-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getcontinuity-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getcontinuity-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/getcontinuity-io/cli/getcontinuity-io-cli.yml
  title: ''
  type: CLI
  url: cli/getcontinuity-io-cli.yml
- group: agent
  href: https://artifacts.apis.io/getcontinuity-io/mcp/getcontinuity-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getcontinuity-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/getcontinuity-io/hosts/getcontinuity-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getcontinuity-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getcontinuity-io/integrations/getcontinuity-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getcontinuity-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getcontinuity-io/vendors/getcontinuity-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getcontinuity-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/getcontinuity-io/packages/getcontinuity-io-packages.yml
  title: ''
  type: SDKs
  url: packages/getcontinuity-io-packages.yml
- group: build
  href: https://artifacts.apis.io/getcontinuity-io/packages/getcontinuity-io-packages.yml
  title: ''
  type: Packages
  url: packages/getcontinuity-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/getcontinuity-io/security/getcontinuity-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getcontinuity-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getcontinuity.io/
- group: docs
  title: ''
  type: Documentation
  url: https://getcontinuity.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://getcontinuity.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getcontinuity.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getcontinuity.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Thiagoscode
- group: start
  title: ''
  type: GettingStarted
  url: https://getcontinuity.io/how-it-works
- group: learn
  title: ''
  type: Tutorials
  url: https://getcontinuity.io/tutorials
- group: company
  title: ''
  type: Twitter
  url: https://x.com/hackerware1337
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getcontinuity.io/privacy
created: '2026-12-25'
description: 'Continuity, by Hackerware, is decision memory for AI coding assistants: it keeps a git-owned record of architectural decisions in a repository''s .continuity/ folder and injects a session handoff at the start of every AI session, so Claude Code, Cursor, GitHub Copilot and Gemini read the same project context. It ships as a VS Code / Cursor extension, the @continuity/cli terminal tool and a local stdio MCP server (@continuity/mcp, registered as io.getcontinuity/continuity) exposing decision logging, search, governance and code-intelligence tools. It has no hosted public HTTP API; license validation runs against Hackerware''s own license server.'
image: https://app.hackerware.com/continuity-ai-memory-vscode-extension-og.png
layout: provider
mcp_servers:
- description: 'Continuity ships a LOCAL stdio MCP server only: the MCP Registry entry io.getcontinuity/continuity (v1.0.1, published 2026-12-19) lists the npm package continuity-mcp with transport stdio and runtimeH'
  name: Continuity MCP Server
  slug: io-getcontinuity-continuity
modified: '2026-12-25'
name: Continuity
nav: Providers
network: true
overview: 'Continuity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Coding Assistants, Developer Tools, MCP, and Agent Memory.


  Continuity''s developer surface includes CLI, documentation, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: Continuity Plans Pricing
  plan_count: 4
  slug: getcontinuity-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Continuity Rate Limits
  slug: getcontinuity-io-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 27.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 56.7
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Continuity Domain Security
  slug: getcontinuity-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: continuity
  slug: getcontinuity-io-continuity-mcp-plugin
  url: https://artifacts.apis.io/getcontinuity-io/skills/getcontinuity-io-continuity-mcp-plugin.md
- name: continuity
  slug: getcontinuity-io-continuity
  url: https://artifacts.apis.io/getcontinuity-io/skills/getcontinuity-io-continuity.md
slug: getcontinuity-io
tags:
- Company
- AI Coding Assistants
- Developer Tools
- MCP
- Agent Memory
- Architecture Decision Records
- VS Code Extensions
- CLI
website: https://getcontinuity.io/
---
