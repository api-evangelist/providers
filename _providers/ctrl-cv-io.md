---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    mcp_server: verified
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server (streamable HTTP) that gives any connected AI app a personal clipboard: copy saves text exactly as written and returns a clip id, paste returns the most recent or '
  name: ctrl-cv MCP Server
  slug: ctrl-cv-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/ctrl-cv-io/rate-limits/ctrl-cv-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ctrl-cv-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ctrl-cv-io/plans/ctrl-cv-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ctrl-cv-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ctrl-cv-io/conventions/ctrl-cv-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ctrl-cv-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/ctrl-cv-io/authentication/ctrl-cv-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ctrl-cv-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ctrl-cv-io/scopes/ctrl-cv-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ctrl-cv-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ctrl-cv-io/conformance/ctrl-cv-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ctrl-cv-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ctrl-cv-io/mcp/ctrl-cv-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ctrl-cv-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ctrl-cv-io/well-known/ctrl-cv-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ctrl-cv-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ctrl-cv-io/hosts/ctrl-cv-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ctrl-cv-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ctrl-cv-io/integrations/ctrl-cv-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ctrl-cv-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ctrl-cv-io/vendors/ctrl-cv-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ctrl-cv-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ctrl-cv.io/
- group: auth
  href: https://artifacts.apis.io/ctrl-cv-io/security/ctrl-cv-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ctrl-cv-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ctrl-cv.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://ctrl-cv.io/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://ctrl-cv.io/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.ctrl-cv.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ctrl-cv.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ctrl-cv.io/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ctrl-cv.io/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://ctrl-cv.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://ctrl-cv.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.ctrl-cv.io/mcp
  - status: 200
    url: https://ctrl-cv.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'ctrl-cv is a personal clipboard for AI apps: you ask one AI assistant to copy text to ctrl-cv and ask another to paste it, on the same device or another, so a project brief or a hand-off can move word for word between Claude, ChatGPT, Gemini, Claude Code, Codex, Cursor and VS Code. It is delivered as a remote MCP server at app.ctrl-cv.io/mcp with copy, paste and list tools, secured by OAuth with Google sign-in, with a web clipboard for viewing and deleting clips, 30-day retention and a free trial before a paid subscription.'
image: https://ctrl-cv.io/og.png
layout: provider
mcp_servers:
- description: A personal clipboard for your AI apps. Copy text in one and paste it in another.
  name: ctrl-cv MCP Server
  slug: io-ctrl-cv-clipboard
modified: '2026-12-24'
name: ctrl-cv
nav: Providers
network: true
overview: 'ctrl-cv is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, Clipboard, AI Assistant, and Productivity.


  ctrl-cv''s developer surface includes authentication, documentation, getting-started guide, pricing, and 18 more developer resources.'
plans:
- name: ctrl-cv Plans Pricing
  plan_count: 3
  slug: ctrl-cv-io-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: ctrl-cv Rate Limits
  slug: ctrl-cv-io-rate-limits
scopes:
- name: ctrl-cv Scopes
  scope_count: 2
  slug: ctrl-cv-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.18
      facet: regulatory
      mean: 17.9
      score: 39.1
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ctrl-cv Authentication
  slug: ctrl-cv-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ctrl-cv Domain Security
  slug: ctrl-cv-io-domain-security
  summary_line: TLSv1.3
slug: ctrl-cv-io
tags:
- Company
- MCP
- Clipboard
- AI Assistant
- Productivity
- Context Sharing
- OAuth
website: https://ctrl-cv.io/
---
