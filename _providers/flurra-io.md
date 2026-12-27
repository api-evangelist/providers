---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free trial · Open access
  onboarding: open
  pricing: free-trial
  public: true
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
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
- description: Remote Model Context Protocol server that exposes a user's Flurra workspace to MCP-capable clients (Claude, ChatGPT, Grok and other remote-MCP-with-OAuth assistants). It lets the assistant open and ed
  name: Flurra MCP
  slug: flurra-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/flurra-io/rate-limits/flurra-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flurra-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flurra-io/plans/flurra-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flurra-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flurra-io/conventions/flurra-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flurra-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flurra-io/authentication/flurra-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flurra-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flurra-io/scopes/flurra-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/flurra-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/flurra-io/lifecycle/flurra-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/flurra-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flurra-io/lifecycle/flurra-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/flurra-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/flurra-io/conformance/flurra-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flurra-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flurra-io/llms/flurra-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flurra-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/flurra-io/mcp/flurra-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flurra-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/flurra-io/well-known/flurra-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flurra-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flurra-io/hosts/flurra-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/flurra-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/flurra-io/integrations/flurra-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/flurra-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flurra-io/vendors/flurra-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/flurra-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flurra-io/packages/flurra-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flurra-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flurra-io/packages/flurra-io-packages.yml
  title: ''
  type: Packages
  url: packages/flurra-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/flurra-io/security/flurra-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flurra-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flurra.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.flurra.io/connectors/guides
- group: company
  title: ''
  type: Blog
  url: https://www.flurra.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.flurra.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.flurra.io/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://www.flurra.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.flurra.io/login
- group: operate
  title: ''
  type: Support
  url: https://www.flurra.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flurra.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flurra.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://flurra.io/mcp
  - status: 401
    url: https://www.flurra.io/mcp
  - status: 200
    url: https://flurra.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Flurra is an AI content intelligence platform for creators, brands and agencies that connects saved ideas, in-voice scripts, AI-assisted short-form video editing, a cross-platform planning calendar, and published results in a single workspace, and exposes that workspace to Claude, ChatGPT and Grok through a Model Context Protocol (MCP) custom connector reachable at flurra.io/mcp.
image: https://www.flurra.io/marketing/link-previews/v1/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.flurra.io requiring OAuth.
  name: Flurra MCP Server
  slug: flurra-io-mcp-yml
modified: '2026-12-25'
name: Flurra
nav: Providers
network: true
overview: 'Flurra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Content Intelligence, Short-Form Video, Video Editing, and Social Media.


  Flurra''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, getting-started guide, support, and 20 more developer resources.'
plans:
- name: Flurra Plans Pricing
  plan_count: 4
  slug: flurra-io-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Flurra Rate Limits
  slug: flurra-io-rate-limits
scopes:
- name: Flurra Scopes
  scope_count: 10
  slug: flurra-io-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 35.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.07
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 35.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Flurra Authentication
  slug: flurra-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Flurra Domain Security
  slug: flurra-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flurra-io
tags:
- Company
- AI Content Intelligence
- Short-Form Video
- Video Editing
- Social Media
- Content Planning
- Creator Tools
- MCP
- Scripting
website: https://www.flurra.io/
---
