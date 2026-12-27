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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) for illimité boards: list and read boards, cards and trees, search cards by meaning, create and update cards, start and finish work with agent claims and han'
  name: illimité MCP Server
  slug: illimite-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/illimite-io/rate-limits/illimite-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/illimite-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/illimite-io/plans/illimite-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/illimite-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/illimite-io/conventions/illimite-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/illimite-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://illimite.io/security
- group: auth
  href: https://artifacts.apis.io/illimite-io/authentication/illimite-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/illimite-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/illimite-io/scopes/illimite-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/illimite-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/illimite-io/conformance/illimite-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/illimite-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/illimite-io/llms/illimite-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/illimite-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/illimite-io/mcp/illimite-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/illimite-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/illimite-io/well-known/illimite-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/illimite-io-security.txt
- group: agent
  href: https://artifacts.apis.io/illimite-io/well-known/illimite-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/illimite-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/illimite-io/hosts/illimite-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/illimite-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/illimite-io/integrations/illimite-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/illimite-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/illimite-io/security/illimite-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/illimite-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/illimite-io/security/illimite-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/illimite-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://illimite.io/
- group: docs
  title: ''
  type: Documentation
  url: https://illimite.io/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://illimite.io/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://illimite.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://illimite.io/help
- group: start
  title: ''
  type: SignUp
  url: https://illimite.io/signup
- group: start
  title: ''
  type: Login
  url: https://illimite.io/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://illimite.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://illimite.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://illimite.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://illimite.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://illimite.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://illimite.io/security
- group: operate
  title: ''
  type: IncidentNotification
  url: https://illimite.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://illimite.io/terms
created: '2026-12-25'
description: illimité is a kanban project board made, run and sold by Studio Illimité inc. in Québec, Canada, that grows from lists and cards into a searchable library of the decisions, context and files behind each task. It exposes a hosted remote MCP server at https://illimite.io/mcp, secured with OAuth 2.1 (PKCE, dynamic client registration) or bearer access keys, so Claude, Claude Code, Cursor, Codex and other MCP clients can read boards, claim and hand in cards, and log decisions. Data is hosted in Montreal, Canada.
image: https://illimite.io/icons/app-ie-180.png
layout: provider
mcp_servers:
- description: Remote MCP server at illimite.io requiring OAuth; 15 tools listed.
  name: illimité MCP server
  slug: illimite
modified: '2026-12-25'
name: illimité
nav: Providers
network: true
overview: 'illimité is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Kanban, Task Management, and MCP.


  illimité''s developer surface includes authentication, documentation, getting-started guide, pricing, support, signup flow, and 24 more developer resources.'
plans:
- name: illimité Plans Pricing
  plan_count: 4
  slug: illimite-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: illimité Rate Limits
  slug: illimite-io-rate-limits
scopes:
- name: illimité Scopes
  scope_count: 3
  slug: illimite-io-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.7
      facet: regulatory
      mean: 15.1
      score: 59.8
      weight: 0.15
    base: 35.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.12
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 38.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 59.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: illimité Authentication
  slug: illimite-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: illimité Domain Security
  slug: illimite-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: illimité Vulnerability Disclosure
  slug: illimite-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: illimite-io
tags:
- Company
- Project Management
- Kanban
- Task Management
- MCP
- AI Agents
- Productivity
- Collaboration
website: https://illimite.io/
---
