---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets each team member's AI join a Coop project with a personal join code and then read and edit project files, run commands in the project b
  name: Coop MCP Server
  slug: coop-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/coopwork-ai/plans/coopwork-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coopwork-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/coopwork-ai/changelog/coopwork-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coopwork-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/coopwork-ai/conventions/coopwork-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coopwork-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coopwork-ai/authentication/coopwork-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coopwork-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/coopwork-ai/lifecycle/coopwork-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coopwork-ai-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/coopwork-ai/llms/coopwork-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coopwork-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/coopwork-ai/mcp/coopwork-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coopwork-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/coopwork-ai/hosts/coopwork-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coopwork-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/coopwork-ai/integrations/coopwork-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coopwork-ai-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/coopwork-ai/packages/coopwork-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/coopwork-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/coopwork-ai/packages/coopwork-ai-packages.yml
  title: ''
  type: Packages
  url: packages/coopwork-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/coopwork-ai/security/coopwork-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coopwork-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coopwork.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://coopwork.ai/en/teams/developers
- group: docs
  title: ''
  type: Documentation
  url: https://coopwork.ai/en/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://coopwork.ai/en/connect
- group: company
  title: ''
  type: Blog
  url: https://coopwork.ai/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/coopwork-ai
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/coopwork-ai/coop
- group: commercial
  title: ''
  type: Pricing
  url: https://coopwork.ai/en/
- group: start
  title: ''
  type: SignUp
  url: https://coopwork.ai/entrar
- group: start
  title: ''
  type: Login
  url: https://coopwork.ai/entrar
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coopwork.ai/en/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coopwork.ai/en/legal
- group: build
  title: ''
  type: Integrations
  url: https://coopwork.ai/en/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://coopwork.ai/en/legal
- group: other
  title: ''
  type: DataResidency
  url: https://coopwork.ai/en/legal
created: '2026-12-24'
description: 'Coop (coopwork.ai) is a shared workspace for teams that work with AI, operated by Lola La Galga SL (Malaga, Spain) as a 1h1app product. Several people, each with their own Claude, ChatGPT, Claude Code, Cursor, Codex, Gemini CLI or other MCP client, work on the same software project through one remote MCP connector at https://coopwork.ai/mcp: shared files, an isolated Linux box for commands, git versions signed per person, a task board, team notes, file reservations, a team channel and a live office that shows what each AI is doing. Coop never calls an AI model itself, so there are no API keys or token costs. The server is also open source (AGPL-3.0) and self-hostable from GitHub and GHCR.'
image: https://coopwork.ai/static/og/en.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at coopwork.ai over streamable HTTP; 27 tools listed.
  name: Coop MCP server
  slug: coop
modified: '2026-12-24'
name: Coop
nav: Providers
network: true
overview: 'Coop is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Collaboration, and Developer Tools.


  Coop''s developer surface includes changelog, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Coop Plans Pricing
  plan_count: 3
  slug: coopwork-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Coop Rate Limits
  slug: coopwork-ai-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coop Authentication
  slug: coopwork-ai-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Coop Domain Security
  slug: coopwork-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coopwork-ai
tags:
- Company
- MCP
- AI Agents
- Collaboration
- Developer Tools
- Virtual Office
- Open Source
website: https://coopwork.ai/
---
