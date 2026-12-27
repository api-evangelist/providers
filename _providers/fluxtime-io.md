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
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FluxTime's official MCP (Model Context Protocol) server, which lets Claude and Claude Code read a user's goals, projects, tasks, schedule, reminders, journal time and categories from the FluxTime clou
  name: FluxTime MCP
  slug: fluxtime-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/fluxtime-io/rate-limits/fluxtime-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluxtime-io-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/fluxtime-io/rate-limits/fluxtime-io-flux-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fluxtime-io-flux-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fluxtime-io/plans/fluxtime-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fluxtime-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fluxtime-io/changelog/fluxtime-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/fluxtime-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/fluxtime-io/conventions/fluxtime-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fluxtime-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/fluxtime-io/sandbox/fluxtime-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/fluxtime-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/fluxtime-io/authentication/fluxtime-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fluxtime-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fluxtime-io/scopes/fluxtime-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fluxtime-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/fluxtime-io/lifecycle/fluxtime-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/fluxtime-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fluxtime-io/lifecycle/fluxtime-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fluxtime-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/fluxtime-io/conformance/fluxtime-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fluxtime-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fluxtime-io/llms/fluxtime-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fluxtime-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/fluxtime-io/mcp/fluxtime-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fluxtime-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fluxtime-io/well-known/fluxtime-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fluxtime-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/fluxtime-io/hosts/fluxtime-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fluxtime-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/fluxtime-io/integrations/fluxtime-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/fluxtime-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/fluxtime-io/vendors/fluxtime-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fluxtime-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/fluxtime-io/packages/fluxtime-io-packages.yml
  title: ''
  type: SDKs
  url: packages/fluxtime-io-packages.yml
- group: build
  href: https://artifacts.apis.io/fluxtime-io/packages/fluxtime-io-packages.yml
  title: ''
  type: Packages
  url: packages/fluxtime-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/fluxtime-io/security/fluxtime-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fluxtime-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fluxtime.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fluxtime.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.fluxtime.io/docs/start-guide/
- group: company
  title: ''
  type: Blog
  url: https://www.fluxtime.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fluxtime.io/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.fluxtime.io/app/?signup
- group: start
  title: ''
  type: Login
  url: https://www.fluxtime.io/app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fluxtime.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fluxtime.io/terms/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.fluxtime.io/faq/
created: '2026-12-25'
description: FluxTime is an Apple-ecosystem daily planner and time-blocking app from Ningyu Ding that combines interstitial journaling, unified tasks, events and reminders, goal planning, time tracking and energy-aware AI scheduling (TimeGPT / UCEVI) across iPhone, iPad, Mac and Apple Watch, with optional cloud sync, Google Calendar integration, and a Pro tier that adds auto-scheduling and a Claude / MCP integration.
image: https://www.fluxtime.io/images/og-fluxtime.png?v=3
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fluxtime.io over HTTP requiring OAuth.
  name: FluxTime MCP Server
  slug: fluxtime
modified: '2026-12-25'
name: FluxTime
nav: Providers
network: true
overview: 'FluxTime is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Daily Planner, Time Blocking, and Time Tracking.


  FluxTime''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: FluxTime Plans Pricing
  plan_count: 3
  slug: fluxtime-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: FluxTime Flux Ai Rate Limits
  slug: fluxtime-io-flux-ai-rate-limits
- limit_count: 2
  name: FluxTime Rate Limits
  slug: fluxtime-io-rate-limits
scopes:
- name: FluxTime Scopes
  scope_count: 2
  slug: fluxtime-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 37.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.25
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 40.5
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
  name: FluxTime Authentication
  slug: fluxtime-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FluxTime Domain Security
  slug: fluxtime-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fluxtime-io
tags:
- Company
- Productivity
- Daily Planner
- Time Blocking
- Time Tracking
- Journaling
- Goals
- AI Planner
- Calendar
- Apple
- MCP
website: https://fluxtime.io/
---
