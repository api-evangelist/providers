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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets AI coding agents search revenue-verified iOS apps, list UI flow families, search screens by pattern and retrieve real screenshots. Requires a Pro subscrip
  name: mobileappdesign MCP Server
  slug: mobileappdesign-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/mobileappdesign-io/mcp/mobileappdesign-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mobileappdesign-io-mcp.yml
- group: operate
  href: https://artifacts.apis.io/mobileappdesign-io/rate-limits/mobileappdesign-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mobileappdesign-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mobileappdesign-io/plans/mobileappdesign-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mobileappdesign-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mobileappdesign-io/authentication/mobileappdesign-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mobileappdesign-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mobileappdesign-io/scopes/mobileappdesign-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mobileappdesign-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/mobileappdesign-io/llms/mobileappdesign-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mobileappdesign-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mobileappdesign-io/well-known/mobileappdesign-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mobileappdesign-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mobileappdesign-io/hosts/mobileappdesign-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mobileappdesign-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mobileappdesign-io/vendors/mobileappdesign-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mobileappdesign-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mobileappdesign-io/security/mobileappdesign-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mobileappdesign-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mobileappdesign.io/
- group: company
  title: ''
  type: Blog
  url: https://www.mobileappdesign.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mobileappdesign.io/plans
- group: start
  title: ''
  type: Login
  url: https://www.mobileappdesign.io/login
- group: start
  title: ''
  type: SignUp
  url: https://www.mobileappdesign.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mobileappdesign.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mobileappdesign.io/terms
- group: operate
  title: ''
  type: Support
  url: https://www.mobileappdesign.io/support
- group: docs
  title: ''
  type: Documentation
  url: https://www.mobileappdesign.io/mcp
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.mobileappdesign.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.mobileappdesign.io/api/mcp
  - status: 200
    url: https://mobileappdesign.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: mobileappdesign is a reference library of real iOS app screens and recorded user flows from revenue-verified App Store apps, showing estimated monthly revenue and installs beside each app's onboarding, paywall, authentication, permission and core product flows. Pro subscribers can connect coding agents such as Claude Code, Cursor, Codex, Claude.ai and ChatGPT to the library through a remote MCP server authenticated with an API key or OAuth sign-in.
image: https://www.mobileappdesign.io/opengraph-image?339f378144b359e3
layout: provider
mcp_servers:
- description: Search 170,000+ real iOS app screens by flow, and view the screenshots while you design.
  name: mobileappdesign MCP Server
  slug: io-mobileappdesign-mobileappdesign
modified: '2026-12-25'
name: mobileappdesign
nav: Providers
network: true
overview: 'mobileappdesign is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Mobile App, iOS, and UI Patterns.


  mobileappdesign''s developer surface includes authentication, engineering blog, pricing, signup flow, support, documentation, and 14 more developer resources.'
plans:
- name: mobileappdesign Plans Pricing
  plan_count: 2
  slug: mobileappdesign-io-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 2
  name: mobileappdesign Rate Limits
  slug: mobileappdesign-io-rate-limits
scopes:
- name: mobileappdesign Scopes
  scope_count: 6
  slug: mobileappdesign-io-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 26.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.14
  coverage:
    artifact_dirs: 12
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: mobileappdesign Authentication
  slug: mobileappdesign-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: mobileappdesign Domain Security
  slug: mobileappdesign-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mobileappdesign-io
tags:
- Company
- Design
- Mobile App
- iOS
- UI Patterns
- MCP
- Design Inspiration
website: https://www.mobileappdesign.io/
---
