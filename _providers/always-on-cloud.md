---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Authenticated remote Streamable HTTP MCP server for saving, searching and reading Markdown memory pages, briefings, session handoffs and inbox messages in an isolated workspace. Universal endpoint use
  name: AlwaysOn Memory MCP
  slug: alwayson-memory-mcp
- description: Public, read-only, zero-auth Streamable HTTP MCP server for searching and reading AlwaysOn Memory documentation, client setup guides and memory tool definitions.
  name: AlwaysOn Memory Docs MCP
  slug: alwayson-memory-docs-mcp
artifact_total: 10
common:
- group: build
  href: https://artifacts.apis.io/always-on-cloud/integrations/always-on-cloud-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/always-on-cloud-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/always-on-cloud/rate-limits/always-on-cloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/always-on-cloud-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/always-on-cloud/plans/always-on-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/always-on-cloud-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/always-on-cloud/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/always-on-cloud/cli/always-on-cloud-cli.yml
  title: ''
  type: CLI
  url: cli/always-on-cloud-cli.yml
- group: operate
  href: https://artifacts.apis.io/always-on-cloud/changelog/always-on-cloud-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/always-on-cloud-changelog.yml
- group: design
  href: https://artifacts.apis.io/always-on-cloud/conventions/always-on-cloud-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/always-on-cloud-conventions.yml
- group: design
  href: https://artifacts.apis.io/always-on-cloud/conventions/always-on-cloud-conventions.yml
  title: ''
  type: Conventions
  url: conventions/always-on-cloud-conventions.yml
- group: auth
  href: https://artifacts.apis.io/always-on-cloud/security/always-on-cloud-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/always-on-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/always-on-cloud/authentication/always-on-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/always-on-cloud-authentication.yml
- group: auth
  href: https://artifacts.apis.io/always-on-cloud/scopes/always-on-cloud-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/always-on-cloud-scopes.yml
- group: operate
  href: https://artifacts.apis.io/always-on-cloud/lifecycle/always-on-cloud-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/always-on-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/always-on-cloud/lifecycle/always-on-cloud-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/always-on-cloud-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/always-on-cloud/errors/always-on-cloud-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/always-on-cloud-error-codes.yml
- group: design
  href: https://artifacts.apis.io/always-on-cloud/conformance/always-on-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/always-on-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/always-on-cloud/llms/always-on-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/always-on-cloud-llms.txt
- group: agent
  href: https://artifacts.apis.io/always-on-cloud/mcp/always-on-cloud-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/always-on-cloud-mcp.yml
- group: auth
  href: https://artifacts.apis.io/always-on-cloud/well-known/always-on-cloud-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/always-on-cloud-security.txt
- group: agent
  href: https://artifacts.apis.io/always-on-cloud/well-known/always-on-cloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/always-on-cloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/always-on-cloud/hosts/always-on-cloud-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/always-on-cloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/always-on-cloud/vendors/always-on-cloud-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/always-on-cloud-vendors.yml
- group: build
  href: https://artifacts.apis.io/always-on-cloud/packages/always-on-cloud-packages.yml
  title: ''
  type: SDKs
  url: packages/always-on-cloud-packages.yml
- group: build
  href: https://artifacts.apis.io/always-on-cloud/packages/always-on-cloud-packages.yml
  title: ''
  type: Packages
  url: packages/always-on-cloud-packages.yml
- group: auth
  href: https://artifacts.apis.io/always-on-cloud/security/always-on-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/always-on-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/always-on-cloud/security/always-on-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/always-on-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://always-on.cloud/
- group: docs
  title: ''
  type: Documentation
  url: https://always-on.cloud/docs
- group: docs
  title: ''
  type: APIReference
  url: https://always-on.cloud/docs/reference/mcp-tools
- group: start
  title: ''
  type: GettingStarted
  url: https://always-on.cloud/docs/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://always-on.cloud/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://always-on.cloud/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://always-on.cloud/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://always-on.cloud/signup
- group: start
  title: ''
  type: Login
  url: https://always-on.cloud/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://always-on.cloud/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://always-on.cloud/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Manzela
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/Manzela/alwayson-memory-mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://always-on.cloud/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://always-on.cloud/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://always-on.cloud/subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://always-on.cloud/dpa
- group: other
  title: ''
  type: ExitAssistance
  url: https://always-on.cloud/docs/security/export-and-restore
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://always-on.cloud/mcp
  - status: 200
    url: https://always-on.cloud/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AlwaysOn Memory (AlwaysOn, Petah Tikva, Israel) is a hosted shared project memory service for AI coding agents and chat apps. It stores Markdown memory pages in isolated per-workspace SQLite Durable Objects on Cloudflare and exposes them over remote Streamable HTTP MCP with OAuth 2.1 (PKCE, Dynamic Client Registration) or workspace-scoped connection keys, so decisions, handoffs and inbox messages carry over when a developer switches between tools such as Claude Code, Cursor, Codex, ChatGPT and Grok. A public zero-auth Docs MCP server and llms.txt expose the documentation to agents.
image: https://always-on.cloud/og.png?v=b7391a4d
layout: provider
mcp_servers:
- description: Remote MCP server at always-on.cloud requiring OAuth.
  name: AlwaysOn Memory MCP servers
  slug: alwayson-memory-mcp-servers
modified: '2026-12-24'
name: AlwaysOn Memory
nav: Providers
network: true
overview: 'AlwaysOn Memory is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Memory, MCP, Developer Tools, and Knowledge Management.


  AlwaysOn Memory''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, pricing, and 36 more developer resources.'
plans:
- name: AlwaysOn Memory Plans Pricing
  plan_count: 4
  slug: always-on-cloud-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 16
  name: AlwaysOn Memory Rate Limits
  slug: always-on-cloud-rate-limits
scopes:
- name: AlwaysOn Memory Scopes
  scope_count: 5
  slug: always-on-cloud-scopes
  summary_line: 5 scopes
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 7.03
      facet: regulatory
      mean: 15.1
      score: 62.0
      weight: 0.15
    base: 44.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 69.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 62.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AlwaysOn Memory Authentication
  slug: always-on-cloud-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AlwaysOn Memory Domain Security
  slug: always-on-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: AlwaysOn Memory Vulnerability Disclosure
  slug: always-on-cloud-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: alwayson-memory
  slug: always-on-cloud-alwayson-memory-SKILL
  url: https://artifacts.apis.io/always-on-cloud/skills/always-on-cloud-alwayson-memory-SKILL.md
slug: always-on-cloud
tags:
- AI Agents
- Memory
- MCP
- Developer Tools
- Knowledge Management
- OAuth
- Collaboration
website: https://always-on.cloud/
---
