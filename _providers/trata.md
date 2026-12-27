---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server for Trata's buy-side research transcript library. Tools cover listing the coverage universe, listing and semantically searching transcripts, searching within a sin
  name: Trata MCP
  slug: trata-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/trata/rate-limits/trata-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trata-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/trata/changelog/trata-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trata-changelog.yml
- group: auth
  href: https://artifacts.apis.io/trata/authentication/trata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trata-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trata/scopes/trata-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trata-scopes.yml
- group: agent
  href: https://artifacts.apis.io/trata/mcp/trata-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trata-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trata/well-known/trata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trata-well-known.yml
- group: other
  href: https://artifacts.apis.io/trata/hosts/trata-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trata-hosts.yml
- group: build
  href: https://artifacts.apis.io/trata/integrations/trata-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trata-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trata/vendors/trata-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trata-vendors.yml
- group: auth
  href: https://artifacts.apis.io/trata/security/trata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.trata.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.trata.com/mcp
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.trata.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.trata.com/support
- group: start
  title: ''
  type: Login
  url: https://www.trata.com/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.trata.com/blog/announcing-our-pre-seed-round
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.trata.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.trata.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trata-inc
- group: other
  title: ''
  type: X
  url: https://x.com/trytrata
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.trata.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://www.trytrata.com/mcp
  - status: null
    url: https://www.trata.com/mcp
  - status: 401
    url: https://api.trata.com/mcp
  - status: 401
    url: https://api.trytrata.com/mcp
  - status: 200
    url: https://www.trytrata.com/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Trata (Trata, Inc., San Francisco; Y Combinator-backed) hosts anonymous one-on-one conversations between buy-side hedge fund analysts and portfolio managers and publishes them as a searchable library of investment research transcripts covering public-market tickers. Its developer surface is the Trata MCP server, a remote OAuth-protected Model Context Protocol endpoint that lets AI assistants such as Claude and ChatGPT list the coverage universe, search and list transcripts, search within a transcript, manage a user's ticker coverage and request calls; access requires a Trata account.
image: https://www.trata.com/icon.svg
layout: provider
mcp_servers:
- description: Remote MCP server at api.trata.com requiring OAuth; 7 tools listed.
  name: Trata MCP Server
  slug: trata-mcp-yml
modified: '2026-12-24'
name: Trata
nav: Providers
network: true
overview: 'Trata is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment Research, Financial Services, Hedge Funds, and Expert Networks.


  Trata''s developer surface includes changelog, authentication, documentation, support, engineering blog, and 16 more developer resources.'
plans:
- name: Trata Plans Pricing
  plan_count: 0
  slug: trata-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Trata Rate Limits
  slug: trata-rate-limits
scopes:
- name: Trata Scopes
  scope_count: 1
  slug: trata-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 22.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.09
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 33.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Trata Authentication
  slug: trata-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trata Domain Security
  slug: trata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trata
tags:
- Company
- Investment Research
- Financial Services
- Hedge Funds
- Expert Networks
- Transcripts
- MCP
- Artificial Intelligence
website: https://www.trata.com/
---
