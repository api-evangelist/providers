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
    mcp_registry_listing: na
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for Monjiro. AI tools connect over streamable HTTP with OAuth sign-in or a Bearer MCP token to list and read projects and pages, search, read the AI chat question '
  name: Monjiro MCP Server
  slug: monjiro-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/monjiro-io/rate-limits/monjiro-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/monjiro-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/monjiro-io/plans/monjiro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/monjiro-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/monjiro-io/changelog/monjiro-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/monjiro-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/monjiro-io/conventions/monjiro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/monjiro-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/monjiro-io/authentication/monjiro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monjiro-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monjiro-io/scopes/monjiro-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/monjiro-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monjiro.io/
- group: design
  href: https://artifacts.apis.io/monjiro-io/lifecycle/monjiro-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/monjiro-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/monjiro-io/llms/monjiro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monjiro-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/monjiro-io/well-known/monjiro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/monjiro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/monjiro-io/hosts/monjiro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monjiro-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/monjiro-io/integrations/monjiro-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/monjiro-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/monjiro-io/vendors/monjiro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monjiro-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/monjiro-io/security/monjiro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monjiro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monjiro.io/
- group: docs
  title: ''
  type: Documentation
  url: https://monjiro.io/en/srbgasbyaipd
- group: start
  title: ''
  type: GettingStarted
  url: https://monjiro.io/en/lqzusrmrwhrp
- group: commercial
  title: ''
  type: Pricing
  url: https://monjiro.io/en/prcusjjecwww
- group: company
  title: ''
  type: Blog
  url: https://monjiro.io/en/vrgsmzuhuuww
- group: operate
  title: ''
  type: Roadmap
  url: https://monjiro.io/en/ennbjlbzygpx
- group: operate
  title: ''
  type: ChangeLog
  url: https://monjiro.io/en/hmqudxyjgfzr
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monjiro.io/en/stcpnemtyklr
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monjiro.io/en/snwjdthapcol
- group: start
  title: ''
  type: SignUp
  url: https://app.monjiro.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.monjiro.io/signin
- group: operate
  title: ''
  type: Support
  url: https://monjiro.io/en/btxaitdxxkjp
- group: other
  title: ''
  type: DataResidency
  url: https://monjiro.io/en/nokaqwmrblqc
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://monjiro.io/en/snwjdthapcol
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.monjiro.io/mcp
  - status: 401
    url: https://app.monjiro.io/mcp
  - status: 401
    url: https://blog.monjiro.io/mcp
  - status: 401
    url: https://docs.monjiro.io/mcp
  - status: 200
    url: https://monjiro.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Monjiro (問次郎) is a documentation hosting service from kairo Inc. (Tokyo) for publishing product manuals, help centers and API documentation, with an AI chat that answers readers' questions from the published content. It supports custom domains, access restrictions, multilingual publishing, PDF export, per-site llms.txt, BYOK with Anthropic, OpenAI or Google keys, and a remote MCP server that lets AI tools such as Claude Code and Codex read and edit documentation over OAuth.
image: https://app.monjiro.io/assets/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at app.monjiro.io over streamable HTTP requiring OAuth.
  name: Monjiro MCP Server
  slug: io-monjiro-monjiro
modified: '2026-12-25'
name: Monjiro
nav: Providers
network: true
overview: 'Monjiro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Documentation, Knowledge Base, AI Chat, and MCP.


  Monjiro''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 21 more developer resources.'
plans:
- name: Monjiro Plans Pricing
  plan_count: 9
  slug: monjiro-io-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 2
  name: Monjiro Rate Limits
  slug: monjiro-io-rate-limits
scopes:
- name: Monjiro Scopes
  scope_count: 2
  slug: monjiro-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 34.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.73
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 52.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Monjiro Authentication
  slug: monjiro-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Monjiro Domain Security
  slug: monjiro-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: monjiro-io
tags:
- Company
- Documentation
- Knowledge Base
- AI Chat
- MCP
- Help Center
- Developer Portal
- Japan
website: https://monjiro.io/
---
