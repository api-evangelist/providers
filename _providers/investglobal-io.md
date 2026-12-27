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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only remote MCP connector exposing Invest Global country intelligence to AI assistants: list countries with investability scores, country profiles with World Bank indicators and as-of dates, coun'
  name: Invest Global MCP Server
  slug: invest-global-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/investglobal-io/rate-limits/investglobal-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/investglobal-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/investglobal-io/plans/investglobal-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/investglobal-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/investglobal-io/conventions/investglobal-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/investglobal-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/investglobal-io/security/investglobal-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/investglobal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/investglobal-io/authentication/investglobal-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/investglobal-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/investglobal-io/scopes/investglobal-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/investglobal-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/investglobal-io/conformance/investglobal-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/investglobal-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/investglobal-io/llms/investglobal-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/investglobal-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/investglobal-io/mcp/investglobal-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/investglobal-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/investglobal-io/well-known/investglobal-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/investglobal-io-security.txt
- group: agent
  href: https://artifacts.apis.io/investglobal-io/well-known/investglobal-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/investglobal-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/investglobal-io/hosts/investglobal-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/investglobal-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/investglobal-io/vendors/investglobal-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/investglobal-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/investglobal-io/security/investglobal-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/investglobal-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/investglobal-io/security/investglobal-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/investglobal-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://investglobal.io/
- group: docs
  title: ''
  type: Documentation
  url: https://investglobal.io/connector
- group: commercial
  title: ''
  type: Pricing
  url: https://investglobal.io/Pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://investglobal.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://investglobal.io/Terms
- group: start
  title: ''
  type: Login
  url: https://investglobal.io/account/
- group: operate
  title: ''
  type: HelpCenter
  url: https://investglobal.io/faq/
- group: start
  title: ''
  type: GettingStarted
  url: https://investglobal.io/guide/
- group: company
  title: ''
  type: About
  url: https://investglobal.io/about/
- group: other
  title: ''
  type: X
  url: https://x.com/investglobal_io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@InvestGlobal
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/investglobal.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://investglobal.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://investglobal.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://investglobal.io/mcp
  - status: 200
    url: https://investglobal.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Invest Global (investglobal.io) is a research platform for frontier and emerging market investors, operated from Cedar Rapids, Iowa. It publishes country profiles with World Bank macro and governance indicators, an investability score, sector exposure pages, a Terminal workspace, natural resources maps, property asking-price reports and investment migration (residency and citizenship) programs, each datapoint carrying a source and as-of date. Its programmatic surface is a read-only remote MCP connector for AI assistants, secured with OAuth, plus an open public-data MCP surface. Educational content, not investment advice.
image: https://investglobal.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at investglobal.io over streamable HTTP requiring OAuth; 5 tools listed.
  name: Invest Global MCP Server
  slug: io-investglobal-invest-global
modified: '2026-12-25'
name: Invest Global
nav: Providers
network: true
overview: 'Invest Global is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Emerging Markets, Country Data, and Research.


  Invest Global''s developer surface includes authentication, documentation, pricing, getting-started guide, YouTube channel, and 24 more developer resources.'
plans:
- name: Invest Global Plans Pricing
  plan_count: 3
  slug: investglobal-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 1
  name: Invest Global Rate Limits
  slug: investglobal-io-rate-limits
scopes:
- name: Invest Global Scopes
  scope_count: 1
  slug: investglobal-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 34.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.06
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
    developer_ergonomics: 37.2
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Invest Global Authentication
  slug: investglobal-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Invest Global Domain Security
  slug: investglobal-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Invest Global Vulnerability Disclosure
  slug: investglobal-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: investglobal-io
tags:
- Company
- Investing
- Emerging Markets
- Country Data
- Research
- Real Estate
- Investment Migration
- MCP
website: https://investglobal.io/
---
