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
    agent_skills: false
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for AoTwin. An assistant signs in with OAuth (read or write scope), acts as the person in one workspace, and can read tickets, the inbox, projects, people and repo
  name: AoTwin MCP Server
  slug: aotwin-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/aotwin-io/rate-limits/aotwin-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aotwin-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aotwin-io/plans/aotwin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aotwin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aotwin-io/conventions/aotwin-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aotwin-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aotwin-io/security/aotwin-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aotwin-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aotwin-io/authentication/aotwin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aotwin-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aotwin-io/scopes/aotwin-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/aotwin-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/aotwin-io/conformance/aotwin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aotwin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aotwin-io/llms/aotwin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aotwin-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aotwin-io/mcp/aotwin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aotwin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aotwin-io/well-known/aotwin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aotwin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aotwin-io/hosts/aotwin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aotwin-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/aotwin-io/integrations/aotwin-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/aotwin-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aotwin-io/vendors/aotwin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aotwin-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://aotwin.io/security
- group: auth
  href: https://artifacts.apis.io/aotwin-io/security/aotwin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aotwin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aotwin.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aotwin.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://aotwin.io/docs/start-guide/
- group: commercial
  title: ''
  type: Pricing
  url: https://aotwin.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aotwin.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aotwin.io/terms/
- group: start
  title: ''
  type: SignUp
  url: https://app.aotwin.io/start?plan=free
- group: start
  title: ''
  type: Login
  url: https://app.aotwin.io/sign-in
- group: company
  title: ''
  type: About
  url: https://aotwin.io/about/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aotwin.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://aotwin.io/security/
- group: other
  title: ''
  type: DataResidency
  url: https://aotwin.io/security/
- group: other
  title: ''
  type: NoticeAndAction
  url: https://aotwin.io/docs/mcp.md
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.aotwin.io/mcp
  - status: 200
    url: https://aotwin.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: AoTwin, a product of Aous Labs LLC (Wyoming, USA), is an AI agent that takes tickets assigned to it in Jira or Linear, reads the team's code and opens a pull request that passed the repository's checks for an engineer to approve, or hands the ticket back with what is missing. It also files Slack customer reports as tickets and exposes a remote MCP server at app.aotwin.io/mcp, secured with OAuth, so assistants such as Claude, Cursor and VS Code can file, find, comment on, assign and close tickets.
image: https://aotwin.io/og-20261103.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.aotwin.io over streamable HTTP requiring OAuth; 32 tools listed.
  name: AoTwin MCP server
  slug: aotwin-mcp-server
modified: '2026-12-24'
name: AoTwin
nav: Providers
network: true
overview: 'AoTwin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Coding Agents, Issue Tracking, Jira, and Linear.


  AoTwin''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 23 more developer resources.'
plans:
- name: AoTwin Plans Pricing
  plan_count: 5
  slug: aotwin-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: AoTwin Rate Limits
  slug: aotwin-io-rate-limits
scopes:
- name: AoTwin Scopes
  scope_count: 2
  slug: aotwin-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.99
      facet: regulatory
      mean: 15.1
      score: 55.0
      weight: 0.15
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 55.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AoTwin Authentication
  slug: aotwin-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AoTwin Domain Security
  slug: aotwin-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: AoTwin Vulnerability Disclosure
  slug: aotwin-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: AoTwin Trust Center
  slug: aotwin-io-trust-center
  summary_line: trust center published
slug: aotwin-io
tags:
- AI Agents
- Coding Agents
- Issue Tracking
- Jira
- Linear
- MCP
- Product Management
- Pull Requests
website: https://aotwin.io/
---
