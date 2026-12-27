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
- description: Remote MCP server that lets an AI assistant design social media posts and carousels in a brand kit, write a caption shaped for each network, and save them as drafts or schedule and publish them to the
  name: Spreadcast MCP Server
  slug: spreadcast-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/spreadcast-app/rate-limits/spreadcast-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spreadcast-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spreadcast-app/plans/spreadcast-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spreadcast-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spreadcast-app/conventions/spreadcast-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spreadcast-app-conventions.yml
- group: start
  href: https://artifacts.apis.io/spreadcast-app/sandbox/spreadcast-app-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/spreadcast-app-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/spreadcast-app/authentication/spreadcast-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spreadcast-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/spreadcast-app/scopes/spreadcast-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/spreadcast-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/spreadcast-app/lifecycle/spreadcast-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spreadcast-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spreadcast-app/conformance/spreadcast-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spreadcast-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spreadcast-app/llms/spreadcast-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spreadcast-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/spreadcast-app/mcp/spreadcast-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spreadcast-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spreadcast-app/well-known/spreadcast-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spreadcast-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/spreadcast-app/hosts/spreadcast-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spreadcast-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/spreadcast-app/integrations/spreadcast-app-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spreadcast-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spreadcast-app/vendors/spreadcast-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spreadcast-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spreadcast-app/security/spreadcast-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spreadcast-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spreadcast.app
- group: docs
  title: ''
  type: Documentation
  url: https://spreadcast.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://spreadcast.app/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://spreadcast.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://spreadcast.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://spreadcast.app/signup?mode=schedule
- group: start
  title: ''
  type: Login
  url: https://spreadcast.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spreadcast.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spreadcast.app/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://spreadcast.app/api/mcp
  - status: 200
    url: https://spreadcast.app
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Spreadcast is a social media scheduler and automation tool. Users connect their social accounts once, then schedule photos, videos and text to each network from a single calendar, with a caption shaped for each network. A brand kit built from a website, App Store or Google Play listing lets Spreadcast design posts, carousels and captions in that brand's colors, fonts and logo. For mobile apps it checks store listings each day and turns new versions and rating milestones into posts, with an optional weekly plan that keeps the feed going between releases. A remote MCP server lets AI assistants such as Claude and ChatGPT ask for posts and have them designed, scheduled and published through the same account.
image: https://spreadcast.app/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server that lets an AI assistant design social media posts and carousels in a brand kit, write a caption shaped for each network, save them as drafts, and schedule or publish them to the ne
  name: Spreadcast
  slug: spreadcast
modified: '2026-12-24'
name: Spreadcast
nav: Providers
network: true
overview: 'Spreadcast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Scheduling, Content Creation, Marketing, and Automation.


  Spreadcast''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 17 more developer resources.'
plans:
- name: Spreadcast Plans Pricing
  plan_count: 5
  slug: spreadcast-app-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 6
  name: Spreadcast Rate Limits
  slug: spreadcast-app-rate-limits
scopes:
- name: Spreadcast Scopes
  scope_count: 3
  slug: spreadcast-app-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 36.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 34.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spreadcast Authentication
  slug: spreadcast-app-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Spreadcast Domain Security
  slug: spreadcast-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spreadcast-app
tags:
- Social Media
- Scheduling
- Content Creation
- Marketing
- Automation
- MCP
- App Marketing
website: https://spreadcast.app
---
