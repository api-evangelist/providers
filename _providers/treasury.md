---
access_model:
  confidence: medium
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://treasury.app/
- group: start
  title: ''
  type: Login
  url: https://treasury.app/login
- group: agent
  href: https://artifacts.apis.io/treasury/mcp/treasury-mcp.yml
  title: Treasury MCP Server
  type: MCPServer
  url: mcp/treasury-mcp.yml
- group: agent
  href: https://artifacts.apis.io/treasury/well-known/treasury-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/treasury-well-known.yml
- group: auth
  href: https://artifacts.apis.io/treasury/authentication/treasury-authentication.yml
  title: ''
  type: Authentication
  url: authentication/treasury-authentication.yml
- group: auth
  href: https://artifacts.apis.io/treasury/scopes/treasury-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/treasury-scopes.yml
- group: auth
  href: https://artifacts.apis.io/treasury/security/treasury-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/treasury-domain-security.yml
created: '2026-07-17'
description: 'Treasury (treasury.app) is a consumer investing and personal-finance education platform that bills itself as "the first investing platform built for learning as a community" and a "non-judgmental investing community." It pairs creator-led learning communities (workshops, coaching, and discussion forums), commission-free brokerage investing accounts with fractional and recurring investments, and self-guided courses on investing, personal finance, and retirement. Backed by Bloomberg Beta and other investors, Treasury has introduced tens of thousands of new investors to the market. It has no traditional public REST/OpenAPI developer platform, but it does expose an agent-native surface: a hosted Model Context Protocol (MCP) server at treasury.app/mcp guarded by an OAuth 2.1 authorization server (authorization code + PKCE, dynamic client registration, scope mcp:connect).'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/treasury.png
layout: provider
mcp_servers:
- description: Remote MCP server at treasury.app over HTTP.
  name: Treasury MCP Server
  slug: treasury
modified: '2026-07-21'
name: Treasury
nav: Providers
network: true
overview: 'Treasury is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Personal Finance, Fintech, and Brokerage.


  Treasury''s developer surface includes authentication and 6 more developer resources.'
random_paper: 15
scopes:
- name: Treasury Scopes
  scope_count: 1
  slug: treasury-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 18.4
      score: 15.9
      weight: 0.15
    base: 9.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.24
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 51.7
    operational_transparency: 0.0
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/treasury/treasury-2026-09-02T164153.png
security:
- kind: authentication
  name: Treasury Authentication
  slug: treasury-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Treasury Domain Security
  slug: treasury-domain-security
  summary_line: TLSv1.3 · DMARC
slug: treasury
tags:
- Company
- Investing
- Personal Finance
- Fintech
- Brokerage
- Financial Education
- MCP
- Agents
website: https://treasury.app/
---
