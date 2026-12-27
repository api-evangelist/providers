---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server (streamable HTTP) that lets coding agents list, read, create and change Plotix designs: tabs, boxes, lines, notes and stories, Mermaid import and export, review links and verdicts, t'
  name: Plotix MCP Server
  slug: plotix-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/plotix-io/rate-limits/plotix-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/plotix-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/plotix-io/plans/plotix-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plotix-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plotix-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/plotix-io/conventions/plotix-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/plotix-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/plotix-io/authentication/plotix-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plotix-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plotix-io/scopes/plotix-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plotix-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/plotix-io/llms/plotix-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plotix-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/plotix-io/mcp/plotix-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plotix-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plotix-io/well-known/plotix-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plotix-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/plotix-io/hosts/plotix-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plotix-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/plotix-io/integrations/plotix-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plotix-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plotix-io/vendors/plotix-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plotix-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plotix-io/security/plotix-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plotix-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plotix.io/
- group: docs
  title: ''
  type: Documentation
  url: https://plotix.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://plotix.io/claude-code-cursor-architecture-diagrams
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plotix-io
- group: commercial
  title: ''
  type: Pricing
  url: https://plotix.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://plotix.io/login
- group: start
  title: ''
  type: Login
  url: https://plotix.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plotix.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plotix.io/privacy
- group: company
  title: ''
  type: About
  url: https://plotix.io/about
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@plotix_io
- group: other
  title: ''
  type: X
  url: https://x.com/plotix_io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plotix.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://plotix.io/mcp
  - status: 200
    url: https://plotix.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Plotix is an AI architecture diagram tool for engineering teams, made by Verentic LLC. Its agent draws architecture, sequence, ER, C4, UML, flow and network diagrams from a GitHub repo or a sentence; teams edit them live, review them like code and play them back as stories. Coding agents such as Claude Code, Cursor and Codex draw into the same designs through a hosted remote MCP server at plotix.io/mcp, authenticated by OAuth sign-in or a workspace agent key.
image: https://plotix.io/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at plotix.io over streamable HTTP requiring OAuth; 34 tools listed.
  name: Plotix MCP Server
  slug: io-plotix-mcp
modified: '2026-12-25'
name: Plotix
nav: Providers
network: true
overview: 'Plotix is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Diagramming, Architecture Diagrams, MCP, and AI Agents.


  Plotix''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, YouTube channel, and 20 more developer resources.'
plans:
- name: Plotix Plans Pricing
  plan_count: 4
  slug: plotix-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 3
  name: Plotix Rate Limits
  slug: plotix-io-rate-limits
scopes:
- name: Plotix Scopes
  scope_count: 2
  slug: plotix-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 32.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.2
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plotix Authentication
  slug: plotix-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Plotix Domain Security
  slug: plotix-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: plotix-architecture-diagram
  slug: plotix-io-architecture-diagram
  url: https://artifacts.apis.io/plotix-io/skills/plotix-io-architecture-diagram.md
slug: plotix-io
tags:
- Company
- Diagramming
- Architecture Diagrams
- MCP
- AI Agents
- Developer Tools
- Software Architecture
- Mermaid
website: https://plotix.io/
---
