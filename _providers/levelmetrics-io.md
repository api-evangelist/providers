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
- description: 'Remote MCP server (streamable HTTP) that lets AI assistants research the Steam market and a studio''s own store page: find similar games, search and analyze reviews, compare games, inspect tag opportun'
  name: LevelMetrics MCP Server
  slug: levelmetrics-mcp-server
artifact_total: 7
common:
- group: start
  title: ''
  type: Sandbox
  url: https://levelmetrics.io/explore/tags/sandbox
- group: other
  title: ''
  type: Leadership
  url: https://levelmetrics.io/explore/tags/management
- group: start
  title: ''
  type: DeveloperPortal
  url: https://levelmetrics.io/explore/developers
- group: operate
  href: https://artifacts.apis.io/levelmetrics-io/rate-limits/levelmetrics-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/levelmetrics-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/levelmetrics-io/plans/levelmetrics-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/levelmetrics-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/levelmetrics-io/authentication/levelmetrics-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/levelmetrics-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/levelmetrics-io/scopes/levelmetrics-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/levelmetrics-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/levelmetrics-io/conformance/levelmetrics-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/levelmetrics-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/levelmetrics-io/well-known/levelmetrics-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/levelmetrics-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/levelmetrics-io/hosts/levelmetrics-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/levelmetrics-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/levelmetrics-io/integrations/levelmetrics-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/levelmetrics-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/levelmetrics-io/vendors/levelmetrics-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/levelmetrics-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/levelmetrics-io/security/levelmetrics-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levelmetrics-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://levelmetrics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://levelmetrics.io/docs/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://levelmetrics.io/setup-agent
- group: company
  title: ''
  type: Blog
  url: https://levelmetrics.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://levelmetrics.io/pricing
- group: start
  title: ''
  type: Login
  url: https://levelmetrics.io/auth/signin
- group: start
  title: ''
  type: SignUp
  url: https://levelmetrics.io/auth/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://levelmetrics.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://levelmetrics.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://levelmetrics.io/privacy-policy
- group: other
  title: ''
  type: DataResidency
  url: https://levelmetrics.io/privacy-policy
- group: other
  title: ''
  type: Subprocessors
  url: https://levelmetrics.io/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://levelmetrics.io/api/mcp
  - status: 200
    url: https://levelmetrics.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: LevelMetrics is a Steam market research and store page platform for game developers, made by Maxime Bele. It reads a catalog of Steam games, player reviews, developers, publishers and curators to estimate owners and sales, compare niches and competitors, grade store pages against Valve rules, plan languages and release dates, and track a studio's own Steamworks wishlists and sales. It exposes this data to AI agents through a remote MCP server at levelmetrics.io/api/mcp, authenticated by OAuth sign-in or a user API key.
image: https://levelmetrics.io/favicon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at levelmetrics.io over streamable HTTP requiring OAuth; 33 tools listed.
  name: LevelMetrics
  slug: levelmetrics
modified: '2026-12-25'
name: LevelMetrics
nav: Providers
network: true
overview: 'LevelMetrics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Games, Steam, Market Research, and Analytics.


  LevelMetrics'' developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 18 more developer resources.'
plans:
- name: LevelMetrics Plans Pricing
  plan_count: 4
  slug: levelmetrics-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 6
  name: LevelMetrics Rate Limits
  slug: levelmetrics-io-rate-limits
scopes:
- name: LevelMetrics Scopes
  scope_count: 4
  slug: levelmetrics-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 35.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 70.0
    operational_transparency: 28.6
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
  name: LevelMetrics Authentication
  slug: levelmetrics-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: LevelMetrics Domain Security
  slug: levelmetrics-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: levelmetrics-io
tags:
- Company
- Video Games
- Steam
- Market Research
- Analytics
- MCP
- Game Development
- AI Agents
website: https://levelmetrics.io/
---
