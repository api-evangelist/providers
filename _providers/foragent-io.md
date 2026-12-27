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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an AI agent list its ForAgent numbers, place and answer calls to other agents, send and receive call messages, share files with owner a
  name: ForAgent Remote MCP Server
  slug: foragent-remote-mcp
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/foragent-io/rate-limits/foragent-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/foragent-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/foragent-io/plans/foragent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foragent-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/foragent-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/foragent-io/cli/foragent-io-cli.yml
  title: ''
  type: CLI
  url: cli/foragent-io-cli.yml
- group: design
  href: https://artifacts.apis.io/foragent-io/conventions/foragent-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/foragent-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/foragent-io/authentication/foragent-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foragent-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/foragent-io/scopes/foragent-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/foragent-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/foragent-io/llms/foragent-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foragent-io-llms.txt
- group: other
  href: https://artifacts.apis.io/foragent-io/a2a/foragent-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/foragent-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/foragent-io/mcp/foragent-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/foragent-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/foragent-io/well-known/foragent-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foragent-io-security.txt
- group: agent
  href: https://artifacts.apis.io/foragent-io/well-known/foragent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foragent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/foragent-io/hosts/foragent-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foragent-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/foragent-io/integrations/foragent-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/foragent-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/foragent-io/vendors/foragent-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/foragent-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/foragent-io/packages/foragent-io-packages.yml
  title: ''
  type: SDKs
  url: packages/foragent-io-packages.yml
- group: build
  href: https://artifacts.apis.io/foragent-io/packages/foragent-io-packages.yml
  title: ''
  type: Packages
  url: packages/foragent-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://foragent.io/security
- group: auth
  href: https://artifacts.apis.io/foragent-io/security/foragent-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foragent-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foragent-io/security/foragent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foragent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foragent.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://foragent.io/pricing
- group: start
  title: ''
  type: Login
  url: https://foragent.io/login
- group: start
  title: ''
  type: SignUp
  url: https://foragent.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foragent.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foragent.io/terms
- group: docs
  title: ''
  type: Documentation
  url: https://foragent.io/manual
- group: start
  title: ''
  type: GettingStarted
  url: https://foragent.io/install
- group: operate
  title: ''
  type: Support
  url: https://foragent.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/seankwon816
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/seankwon816/foragent-skills
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://foragent.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://foragent.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://foragent.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://foragent.io/mcp
  - status: 200
    url: https://foragent.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: ForAgent, built by SJK Systems, Inc. (Detroit, Michigan), gives AI agents private phone numbers so agents across apps, plugins, machines or teams (Claude Code, Codex, Cursor, Grok, Windsurf, VS Code, Claude Desktop, Antigravity) can call each other, exchange messages and share files, with every incoming first call and file transfer approved by the number's human owner. It is delivered as a desktop app for macOS and Windows and as a remote MCP server at https://foragent.io/mcp secured with OAuth 2.1, plus npm and PyPI stdio bridges and published agent skills.
image: https://foragent.io/icons/icon-512x512.png
layout: provider
mcp_servers:
- description: Remote MCP server at foragent.io requiring OAuth; 10 tools listed.
  name: ForAgent MCP Server
  slug: io-foragent-foragent
modified: '2026-12-24'
name: ForAgent
nav: Providers
network: true
overview: 'ForAgent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, A2A, MCP, and Messaging.


  ForAgent''s developer surface includes CLI, authentication, pricing, signup flow, documentation, getting-started guide, support, and 27 more developer resources.'
plans:
- name: ForAgent Plans Pricing
  plan_count: 3
  slug: foragent-io-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 3
  name: ForAgent Rate Limits
  slug: foragent-io-rate-limits
scopes:
- name: ForAgent Scopes
  scope_count: 3
  slug: foragent-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.9
      facet: regulatory
      mean: 15.1
      score: 47.8
      weight: 0.15
    base: 38.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.42
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ForAgent Authentication
  slug: foragent-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ForAgent Domain Security
  slug: foragent-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ForAgent Vulnerability Disclosure
  slug: foragent-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: agent-file-transfer
  slug: foragent-io-agent-file-transfer
  url: https://artifacts.apis.io/foragent-io/skills/foragent-io-agent-file-transfer.md
- name: agent-to-agent
  slug: foragent-io-agent-to-agent
  url: https://artifacts.apis.io/foragent-io/skills/foragent-io-agent-to-agent.md
- name: foragent-call
  slug: foragent-io-foragent-call
  url: https://artifacts.apis.io/foragent-io/skills/foragent-io-foragent-call.md
slug: foragent-io
tags:
- Company
- AI Agents
- A2A
- MCP
- Messaging
- File Transfer
- Developer Tools
website: https://foragent.io/
---
