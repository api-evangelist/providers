---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
- description: Open-source MCP server (gladekit-mcp, run locally over stdio via `uvx gladekit-mcp`) that connects MCP-compatible AI clients such as Claude Code, Cursor and Windsurf to the Unity and Godot editors thr
  name: GladeKit MCP Server
  slug: gladekit-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/glade/changelog/glade-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glade-changelog.yml
- group: design
  href: https://artifacts.apis.io/glade/conventions/glade-conventions.yml
  title: ''
  type: Conventions
  url: conventions/glade-conventions.yml
- group: auth
  href: https://artifacts.apis.io/glade/authentication/glade-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glade-authentication.yml
- group: design
  href: https://artifacts.apis.io/glade/lifecycle/glade-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/glade-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/glade/conformance/glade-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glade-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glade/mcp/glade-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/glade-mcp.yml
- group: other
  href: https://artifacts.apis.io/glade/hosts/glade-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glade-hosts.yml
- group: build
  href: https://artifacts.apis.io/glade/integrations/glade-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/glade-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/glade/vendors/glade-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glade-vendors.yml
- group: build
  href: https://artifacts.apis.io/glade/packages/glade-packages.yml
  title: ''
  type: SDKs
  url: packages/glade-packages.yml
- group: build
  href: https://artifacts.apis.io/glade/packages/glade-packages.yml
  title: ''
  type: Packages
  url: packages/glade-packages.yml
- group: auth
  href: https://artifacts.apis.io/glade/security/glade-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glade-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gladekit.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.gladekit.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.gladekit.com/docs/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Glade-tool
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gladekit.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gladekit.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.gladekit.com/about
- group: company
  title: ''
  type: Careers
  url: https://www.gladekit.com/careers
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/dk2mZ5Smuv
- group: other
  title: ''
  type: X
  url: https://x.com/GladeStudio
created: '2026-12-16'
description: GladeKit (from Glade, also known as Glade Studio, a Y Combinator-backed company) builds an AI assistant for game development that works inside the Unity and Godot editors. It reads a project's scripts, scenes and assets to write, refactor and debug gameplay code, run direct engine actions, import free commercial-safe asset packs and generate 3D models via a Meshy integration. GladeKit ships as a desktop app and as an open-source MCP server (glade-mcp) that connects Cursor, Claude and other MCP-compatible AI tools to Unity and Godot editors.
image: https://www.gladekit.com/Icon_GladeKit_Blue.png
layout: provider
mcp_servers:
- description: Open-source (MIT) MCP server that connects MCP clients (Claude Code, Cursor, Windsurf, Unity AI Gateway) to a running Unity (2021.3+) or Godot (4.3+) editor through a local editor bridge (Unity HTTP l
  name: GladeKit MCP Server
  slug: gladekit-mcp-server
modified: '2026-12-16'
name: GladeKit
nav: Providers
network: true
overview: 'GladeKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Game Development, Unity, and Godot.


  GladeKit''s developer surface includes changelog, authentication, documentation, getting-started guide, and 18 more developer resources.'
plans:
- name: GladeKit Plans Pricing
  plan_count: 0
  slug: glade-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: GladeKit Rate Limits
  slug: glade-rate-limits
score:
  band: emerging
  composite: 23.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    base: 22.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.95
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 9.3
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 56.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: GladeKit Authentication
  slug: glade-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: GladeKit Domain Security
  slug: glade-domain-security
  summary_line: TLSv1.3
slug: glade
tags:
- Company
- Artificial Intelligence
- Game Development
- Unity
- Godot
- MCP
- AI Agents
- Developer Tools
website: https://www.gladekit.com/
---
