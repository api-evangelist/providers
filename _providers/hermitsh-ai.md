---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Remote MCP server with one tool, ask, that puts several questions to the person as one tap-to-answer card in the Claude chat with the agent's recommendation marked on each. No sign-in. Also offered to
  name: Answers Are In MCP
  slug: answers-are-in-mcp
- description: 'Remote MCP server with one tool, show_board, that shows a project status board as a card in the chat: what needs the person first, then what is being worked on, waiting, queued, running on its own and'
  name: Bridge MCP
  slug: bridge-mcp
- description: 'Remote MCP server for a task list that Claude keeps: Claude reads the list, applies a run of changes all-or-none, shows the list as a card, searches tasks and can undo its last change. OAuth with a pa'
  name: SHrimp MCP
  slug: shrimp-mcp
- description: 'Remote MCP server for Mese, a story lived a chapter a day aboard a generation ship: Claude begins the day, writes the chapter and saves it, and Mese keeps the ship, its people, the dice and every chap'
  name: Mese MCP
  slug: mese-mcp
- description: Remote MCP server for a fifth edition (5e) tabletop campaign where each player's Claude is the Game Master; Quest rolls every die on its own server and keeps character sheets, the map and the story. O
  name: Hermit Quest MCP
  slug: hermit-quest-mcp
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/mcp/hermitsh-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hermitsh-ai-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/hermitsh-ai/plans/hermitsh-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hermitsh-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hermitsh-ai/conventions/hermitsh-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hermitsh-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hermitsh-ai/authentication/hermitsh-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hermitsh-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hermitsh-ai/scopes/hermitsh-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/hermitsh-ai-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://hermitsh.ai/terms
- group: design
  href: https://artifacts.apis.io/hermitsh-ai/lifecycle/hermitsh-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/hermitsh-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/hermitsh-ai/conformance/hermitsh-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hermitsh-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/llms/hermitsh-ai-shrimp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitsh-ai-shrimp-llms.txt
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/llms/hermitsh-ai-quest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitsh-ai-quest-llms.txt
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/llms/hermitsh-ai-mese-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitsh-ai-mese-llms.txt
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/llms/hermitsh-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitsh-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/llms/hermitsh-ai-bridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitsh-ai-bridge-llms.txt
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/llms/hermitsh-ai-answers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hermitsh-ai-answers-llms.txt
- group: auth
  href: https://artifacts.apis.io/hermitsh-ai/well-known/hermitsh-ai-shrimp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hermitsh-ai-shrimp-security.txt
- group: agent
  href: https://artifacts.apis.io/hermitsh-ai/well-known/hermitsh-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hermitsh-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/hermitsh-ai/hosts/hermitsh-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hermitsh-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/hermitsh-ai/integrations/hermitsh-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hermitsh-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hermitsh-ai/vendors/hermitsh-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hermitsh-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/hermitsh-ai/packages/hermitsh-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/hermitsh-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/hermitsh-ai/packages/hermitsh-ai-packages.yml
  title: ''
  type: Packages
  url: packages/hermitsh-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/hermitsh-ai/security/hermitsh-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hermitsh-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hermitsh.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://hermitsh.ai/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://hermitsh.ai/guides/add-an-app-to-claude
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hermitsh-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hermitsh.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hermitsh.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://hermitsh.ai/terms
- group: operate
  title: ''
  type: Support
  url: mailto:support@hermitsh.ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://hermitsh.ai/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://hermitsh.ai/terms
created: '2026-12-24'
description: hermitsh (Woods LLC) makes small apps where the user's own Claude is the brain, delivered as remote MCP connectors over streamable HTTP. Answers Are In puts an agent's open questions for a person on one tap-to-answer card with Claude's picks marked; Bridge shows a project status board as a card in the chat; SHrimp is a task list Claude keeps; Mese is a daily serialized story; Hermit Quest is a fifth-edition tabletop campaign with Claude as Game Master and server-side dice. Answers Are In and Bridge need no sign-in and are open source (MIT); SHrimp, Mese and Hermit Quest use per-app OAuth 2.0. All apps are free and in beta.
image: https://hermitsh.ai/og-five-2.png
layout: provider
mcp_servers:
- description: Remote MCP server at answers.hermitsh.ai over streamable HTTP; 25 tools listed.
  name: hermitsh MCP servers
  slug: answers-are-in
- description: ''
  name: hermitsh MCP Server
  slug: mcp
- description: ''
  name: hermitsh MCP Server
  slug: mcp-2
- description: ''
  name: hermitsh MCP Server
  slug: mcp-3
- description: ''
  name: hermitsh MCP Server
  slug: mcp-4
modified: '2026-12-24'
name: hermitsh
nav: Providers
network: true
overview: 'hermitsh is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Claude, AI Agents, and Productivity.


  hermitsh''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 28 more developer resources.'
plans:
- name: hermitsh Plans Pricing
  plan_count: 1
  slug: hermitsh-ai-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: hermitsh Rate Limits
  slug: hermitsh-ai-rate-limits
scopes:
- name: hermitsh Scopes
  scope_count: 3
  slug: hermitsh-ai-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.38
      facet: regulatory
      mean: 15.1
      score: 44.3
      weight: 0.15
    base: 32.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.0
    catalog_earned_first_party: 8.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 90.0
    operational_transparency: 21.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: hermitsh Authentication
  slug: hermitsh-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: hermitsh Domain Security
  slug: hermitsh-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: board
  slug: hermitsh-ai-board
  url: https://artifacts.apis.io/hermitsh-ai/skills/hermitsh-ai-board.md
- name: survey
  slug: hermitsh-ai-survey
  url: https://artifacts.apis.io/hermitsh-ai/skills/hermitsh-ai-survey.md
slug: hermitsh-ai
tags:
- Company
- MCP
- Claude
- AI Agents
- Productivity
- Games
- Task Management
- Surveys
website: https://hermitsh.ai/
---
