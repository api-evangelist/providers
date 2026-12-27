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
- description: Remote Model Context Protocol server (Streamable HTTP, OAuth 2.0 with PKCE and dynamic client registration) through which AI coding agents create applications, configure the Pipecore Git remote, analy
  name: Pipecore MCP Server
  slug: pipecore-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/pipecore-io/plans/pipecore-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pipecore-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/pipecore-io/authentication/pipecore-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pipecore-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pipecore-io/scopes/pipecore-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pipecore-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/pipecore-io/conformance/pipecore-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pipecore-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pipecore-io/llms/pipecore-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pipecore-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/pipecore-io/mcp/pipecore-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pipecore-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pipecore-io/well-known/pipecore-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pipecore-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/pipecore-io/hosts/pipecore-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pipecore-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pipecore-io/integrations/pipecore-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/pipecore-io-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/pipecore-io/security/pipecore-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pipecore-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pipecore.io/
- group: start
  title: ''
  type: Login
  url: https://app.pipecore.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.pipecore.io/login?entry=1
- group: commercial
  title: ''
  type: Pricing
  url: https://pipecore.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pipecore.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pipecore.io/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://pipecore.io/llms.txt
- group: other
  title: ''
  type: DataResidency
  url: https://app.pipecore.io/legal/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://app.pipecore.io/legal/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://pipecore.io/legal/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.pipecore.io/mcp
  - status: 200
    url: https://pipecore.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Pipecore is an agent-first platform-as-a-service for deploying and operating web applications, aimed at the Russian market with servers in Moscow and billing in roubles. AI coding agents such as Claude, Codex, Cursor and OpenCode connect to its remote MCP server over OAuth to create or import application source, push to Pipecore Git, deploy containerized apps, provision managed PostgreSQL, MySQL, MongoDB and Redis databases, set environment variables, read logs and publish changes to a live URL.
image: https://pipecore.io/landing/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.pipecore.io over streamable HTTP requiring OAuth; 6 tools listed.
  name: Pipecore MCP server
  slug: io-pipecore-platform
modified: '2026-12-25'
name: Pipecore
nav: Providers
network: true
overview: 'Pipecore is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Platform-as-a-Service, Deployment, Hosting, and MCP.


  Pipecore''s developer surface includes authentication, signup flow, pricing, documentation, and 16 more developer resources.'
plans:
- name: Pipecore Plans Pricing
  plan_count: 4
  slug: pipecore-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Pipecore Rate Limits
  slug: pipecore-io-rate-limits
scopes:
- name: Pipecore Scopes
  scope_count: 15
  slug: pipecore-io-scopes
  summary_line: 15 scopes
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 26.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.97
  coverage:
    artifact_dirs: 13
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Pipecore Authentication
  slug: pipecore-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pipecore Domain Security
  slug: pipecore-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pipecore-io
tags:
- Company
- Platform-as-a-Service
- Deployment
- Hosting
- MCP
- AI Agents
- Database
- DevOps
- Russia
website: https://pipecore.io/
---
