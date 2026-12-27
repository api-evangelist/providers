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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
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
    rate_limit_signal: false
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
- description: Local-only Model Context Protocol server started with npx -y vibe-kanban@latest --mcp over stdio. Its tools manage local workspaces, coding-agent sessions and repository scripts, and, when Vibe Kanban
  name: Vibe Kanban MCP Server
  slug: vibe-kanban-mcp-server
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/vibe-kanban/llms/vibe-kanban-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vibe-kanban-llms.txt
- group: commercial
  href: https://artifacts.apis.io/vibe-kanban/plans/vibe-kanban-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vibe-kanban-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/vibe-kanban/cli/vibe-kanban-cli.yml
  title: ''
  type: CLI
  url: cli/vibe-kanban-cli.yml
- group: operate
  href: https://artifacts.apis.io/vibe-kanban/changelog/vibe-kanban-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vibe-kanban-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://vibekanban.com/blog/shutdown
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vibekanban.com/
- group: design
  href: https://artifacts.apis.io/vibe-kanban/lifecycle/vibe-kanban-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vibe-kanban-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/vibe-kanban/mcp/vibe-kanban-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vibe-kanban-mcp.yml
- group: other
  href: https://artifacts.apis.io/vibe-kanban/hosts/vibe-kanban-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vibe-kanban-hosts.yml
- group: build
  href: https://artifacts.apis.io/vibe-kanban/integrations/vibe-kanban-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vibe-kanban-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vibe-kanban/vendors/vibe-kanban-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vibe-kanban-vendors.yml
- group: build
  href: https://artifacts.apis.io/vibe-kanban/packages/vibe-kanban-packages.yml
  title: ''
  type: SDKs
  url: packages/vibe-kanban-packages.yml
- group: build
  href: https://artifacts.apis.io/vibe-kanban/packages/vibe-kanban-packages.yml
  title: ''
  type: Packages
  url: packages/vibe-kanban-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://vibekanban.com/security
- group: auth
  href: https://artifacts.apis.io/vibe-kanban/security/vibe-kanban-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vibe-kanban-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vibe-kanban/security/vibe-kanban-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vibe-kanban-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vibekanban.com
- group: docs
  title: ''
  type: Documentation
  url: https://vibekanban.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://vibekanban.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://vibekanban.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BloopAI
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/BloopAI/vibe-kanban
- group: commercial
  title: ''
  type: Pricing
  url: https://vibekanban.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vibekanban.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vibekanban.com/terms
- group: operate
  title: ''
  type: Support
  url: https://vibekanban.com/docs/troubleshooting
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/AC4nwVtJM3
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vibekanban/
- group: other
  title: ''
  type: X
  url: https://x.com/vibekanban
- group: other
  title: ''
  type: ExitAssistance
  url: https://vibekanban.com/blog/shutdown
created: '2026-12-24'
description: Vibe Kanban is an open-source (Apache-2.0) kanban and workspace tool from Bloop AI Limited for planning, running and reviewing the work of AI coding agents such as Claude Code, OpenAI Codex, GitHub Copilot, Gemini CLI, Amp, Cursor and OpenCode. It runs locally via npx vibe-kanban, creating git worktrees per workspace, and exposes a local stdio MCP server for managing workspaces, sessions, repositories and (with a self-hosted Vibe Kanban Cloud server) organisations, projects and issues. Bloop announced in April 2026 that the company is shutting down and the hosted cloud is being retired; the project continues as open source and community maintained.
image: https://vibekanban.com/images/cta-product-desktop.webp
layout: provider
mcp_servers:
- description: Local (stdio) MCP server; 33 tools listed.
  name: Vibe Kanban MCP Server
  slug: vibe-kanban
modified: '2026-12-24'
name: Vibe Kanban
nav: Providers
network: true
overview: 'Vibe Kanban is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Coding Agents, Developer Tools, Kanban, and MCP.


  Vibe Kanban''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, pricing, support, and 23 more developer resources.'
plans:
- name: Vibe Kanban Plans Pricing
  plan_count: 3
  slug: vibe-kanban-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 31.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.96
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 63.3
    operational_transparency: 50.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vibe Kanban Domain Security
  slug: vibe-kanban-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Vibe Kanban Vulnerability Disclosure
  slug: vibe-kanban-vulnerability-disclosure
  summary_line: contact published
slug: vibe-kanban
tags:
- Company
- AI Coding Agents
- Developer Tools
- Kanban
- MCP
- Open Source
- Project Management
- Version Control
website: https://vibekanban.com
---
