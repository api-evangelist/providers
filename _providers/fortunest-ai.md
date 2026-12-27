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
  - sandbox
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
- description: 'Hosted Model Context Protocol server (Streamable HTTP) that exposes the Fortunest assistant''s portfolio reads, market research, social reads, dashboard control and approval-gated write actions to MCP '
  name: Fortunest MCP Server
  slug: fortunest-mcp-server
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/fortunest-ai/rate-limits/fortunest-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fortunest-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fortunest-ai/plans/fortunest-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fortunest-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fortunest-ai/changelog/fortunest-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fortunest-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/fortunest-ai/conventions/fortunest-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fortunest-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/fortunest-ai/sandbox/fortunest-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fortunest-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fortunest-ai/security/fortunest-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/fortunest-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fortunest-ai/authentication/fortunest-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fortunest-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fortunest-ai/scopes/fortunest-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fortunest-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/fortunest-ai/lifecycle/fortunest-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fortunest-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fortunest-ai/conformance/fortunest-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fortunest-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fortunest-ai/llms/fortunest-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fortunest-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/fortunest-ai/well-known/fortunest-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fortunest-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/fortunest-ai/well-known/fortunest-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fortunest-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fortunest-ai/hosts/fortunest-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fortunest-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/fortunest-ai/integrations/fortunest-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fortunest-ai-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/fortunest-ai/security/fortunest-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fortunest-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fortunest-ai/security/fortunest-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fortunest-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fortunest.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://fortunest.ai/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://fortunest.ai/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://fortunest.ai/docs/changelog.html
- group: commercial
  title: ''
  type: Pricing
  url: https://fortunest.ai/#pricing
- group: start
  title: ''
  type: Login
  url: https://app.fortunest.ai/
- group: operate
  title: ''
  type: Support
  url: https://fortunest.ai/contact.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fortunest.ai/docs/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fortunest.ai/terms.html
- group: agent
  href: https://artifacts.apis.io/fortunest-ai/mcp/fortunest-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fortunest-ai-mcp.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://fortunest.ai/docs/privacy.html
- group: other
  title: ''
  type: DataResidency
  url: https://fortunest.ai/docs/privacy.html
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.fortunest.ai/mcp
  - status: 200
    url: https://fortunest.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Fortunest (formerly Portfolio Dash) is an AI portfolio tracker for private investors that combines broker CSV imports, read-only exchange API keys and manual assets into one dashboard with performance, allocation, risk, tax and backtesting analytics, available on the web, Windows and macOS. Its hosted Model Context Protocol server lets Claude, ChatGPT, Codex and other MCP agents read a user's real portfolio over OAuth 2.1, with every write or dashboard action waiting for approval in the app, and a free no-sign-in demo endpoint.
image: https://fortunest.ai/img/og-card.5588eeb35d77.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at app.fortunest.ai over streamable HTTP requiring OAuth; 95 tools listed.
  name: Fortunest MCP server
  slug: fortunest-mcp-server
- description: ''
  name: MCP demo endpoint (no authentication)
  slug: mcp-demo-endpoint-no-authentication
- description: ''
  name: MCP mini endpoint (on-device models)
  slug: mcp-mini-endpoint-on-device-models
modified: '2026-12-24'
name: Fortunest
nav: Providers
network: true
overview: 'Fortunest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Portfolio Tracking, Investing, Personal Finance, and Artificial Intelligence.


  Fortunest''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, pricing, support, and 22 more developer resources.'
plans:
- name: Fortunest Plans Pricing
  plan_count: 3
  slug: fortunest-ai-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 2
  name: Fortunest Rate Limits
  slug: fortunest-ai-rate-limits
scopes:
- name: Fortunest Scopes
  scope_count: 12
  slug: fortunest-ai-scopes
  summary_line: 12 scopes
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.38
      facet: regulatory
      mean: 15.1
      score: 44.3
      weight: 0.15
    base: 37.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 85.0
    operational_transparency: 42.9
  provenance:
    conformance: first-party
    mcp: first-party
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
  name: Fortunest Authentication
  slug: fortunest-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Fortunest Domain Security
  slug: fortunest-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Fortunest Vulnerability Disclosure
  slug: fortunest-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: fortunest-ai
tags:
- Company
- Portfolio Tracking
- Investing
- Personal Finance
- Artificial Intelligence
- MCP
- Cryptocurrency
- Fintech
website: https://fortunest.ai/
---
