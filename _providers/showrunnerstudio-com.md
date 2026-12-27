---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
- description: Remote Model Context Protocol server for Showrunner, protected by OAuth 2.0 (authorization code with PKCE) and advertised by the RFC 9728 protected-resource document on www.showrunnerstudio.com. Its a
  name: Showrunner MCP
  slug: showrunner-mcp
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/showrunnerstudio-com/mcp/showrunnerstudio-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/showrunnerstudio-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/showrunnerstudio-com/authentication/showrunnerstudio-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/showrunnerstudio-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/showrunnerstudio-com/scopes/showrunnerstudio-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/showrunnerstudio-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/showrunnerstudio-com/conformance/showrunnerstudio-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/showrunnerstudio-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/showrunnerstudio-com/well-known/showrunnerstudio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/showrunnerstudio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/showrunnerstudio-com/hosts/showrunnerstudio-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/showrunnerstudio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/showrunnerstudio-com/vendors/showrunnerstudio-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/showrunnerstudio-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.showrunnerstudio.com/
- group: auth
  href: https://artifacts.apis.io/showrunnerstudio-com/security/showrunnerstudio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/showrunnerstudio-com-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://www.showrunnerstudio.com/signin
- group: operate
  title: ''
  type: Support
  url: https://www.showrunnerstudio.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.showrunnerstudio.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.showrunnerstudio.com/privacy
- group: company
  title: ''
  type: About
  url: https://www.showrunnerstudio.com/about
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/ymf4v2Gfa9
- group: other
  title: ''
  type: X
  url: https://twitter.com/fablesimulation
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.showrunnerstudio.com/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.showrunnerstudio.com/terms
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.showrunnerstudio.com/api/mcp
  - status: 200
    url: https://www.showrunnerstudio.com/
  reason: partner-login
  state: gated
created: '2026-12-23'
description: 'Showrunner is a generative-AI entertainment platform from Fable Studio (Fable, Inc.) where people watch AI-generated shows and movies and make their own: users build persistent story worlds, characters and canon, create and combine scenes, star in shows, and publish serialized episodes that fans can remix. Its only machine surface is the Showrunner MCP server, an OAuth 2.0 protected remote endpoint advertised through the site''s protected-resource metadata, with scopes to read shows and assets and to write and publish episodes and video clips.'
image: https://www.showrunnerstudio.com/images/og-showrunner-home-v4.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.showrunnerstudio.com requiring OAuth.
  name: Showrunner MCP
  slug: showrunner-mcp
modified: '2026-12-23'
name: Showrunner
nav: Providers
network: true
overview: 'Showrunner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Entertainment, Video, and Generative AI.


  Showrunner''s developer surface includes authentication, support, and 16 more developer resources.'
plans:
- name: Showrunner Plans Pricing
  plan_count: 0
  slug: showrunnerstudio-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Showrunner Rate Limits
  slug: showrunnerstudio-com-rate-limits
scopes:
- name: Showrunner Scopes
  scope_count: 5
  slug: showrunnerstudio-com-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 17.9
      score: 35.0
      weight: 0.15
    base: 17.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.38
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Showrunner Authentication
  slug: showrunnerstudio-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Showrunner Domain Security
  slug: showrunnerstudio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: showrunnerstudio-com
tags:
- Company
- Artificial Intelligence
- Entertainment
- Video
- Generative AI
- Storytelling
- MCP
website: https://www.showrunnerstudio.com/
---
