---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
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
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Authenticated, stateless Streamable HTTP Model Context Protocol server for PlayThru subscribers. Its read-only tools report plan coverage and remaining live refreshes, compare pregame cross-book Ameri
  name: PlayThru Remote MCP Server
  slug: playthru-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/playthru-io/rate-limits/playthru-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/playthru-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/playthru-io/plans/playthru-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/playthru-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/playthru-io/conventions/playthru-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playthru-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/playthru-io/authentication/playthru-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playthru-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/playthru-io/scopes/playthru-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/playthru-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/playthru-io/lifecycle/playthru-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playthru-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/playthru-io/llms/playthru-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playthru-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/playthru-io/mcp/playthru-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/playthru-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/playthru-io/well-known/playthru-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/playthru-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/playthru-io/hosts/playthru-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playthru-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/playthru-io/integrations/playthru-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/playthru-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/playthru-io/vendors/playthru-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playthru-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/playthru-io/security/playthru-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playthru-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playthru.io/
- group: docs
  title: ''
  type: Documentation
  url: https://playthru.io/learn
- group: start
  title: ''
  type: GettingStarted
  url: https://playthru.io/sign-in
- group: start
  title: ''
  type: Login
  url: https://playthru.io/sign-in
- group: commercial
  title: ''
  type: Pricing
  url: https://playthru.io/learn/alerts/custom-plan-vs-all-access-pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playthru.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playthru.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://playthru.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://playthru.io/mcp
  - status: 200
    url: https://playthru.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: PlayThru, operated by NSMBLIO LLC, is an email-first pregame sportsbook alert service for US adults 21+ that monitors full-game odds across the books and sports a subscriber selects and emails exact prices and integer-cent stakes for cash arbitrage, bonus bet conversion and profit boost conversion. Subscribers can also connect AI assistants to an authenticated, read-only remote MCP server at https://playthru.io/mcp (official MCP Registry io.playthru/playthru) using OAuth 2.1 with PKCE and Dynamic Client Registration or a personal bearer key, to compare cross-book prices in percentage terms, value bonus bets and boosts, and audit recent alerts.
image: https://playthru.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at playthru.io over streamable HTTP requiring OAuth; 3 tools listed.
  name: PlayThru Remote MCP Server
  slug: io-playthru-playthru
modified: '2026-12-25'
name: PlayThru
nav: Providers
network: true
overview: 'PlayThru is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports Betting, Odds, Arbitrage, and Alerts.


  PlayThru''s developer surface includes authentication, documentation, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: PlayThru Plans Pricing
  plan_count: 2
  slug: playthru-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: PlayThru Rate Limits
  slug: playthru-io-rate-limits
scopes:
- name: PlayThru Scopes
  scope_count: 2
  slug: playthru-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 28.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.51
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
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
  name: PlayThru Authentication
  slug: playthru-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PlayThru Domain Security
  slug: playthru-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playthru-io
tags:
- Company
- Sports Betting
- Odds
- Arbitrage
- Alerts
- MCP
- OAuth 2.1
website: https://playthru.io/
---
