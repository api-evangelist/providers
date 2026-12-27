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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LegitFit's Model Context Protocol server — a JSON-RPC 2.0 endpoint that exposes LegitFit resources to AI agents. Protected by OAuth 2.1 (authorization_code with PKCE S256) and gated by the mcp:read an
  name: LegitFit MCP Server
  slug: legitfit-mcp
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://legitfit.com/
- group: agent
  href: https://artifacts.apis.io/legitfit/mcp/legitfit-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/legitfit-mcp.yml
- group: agent
  href: https://artifacts.apis.io/legitfit/well-known/legitfit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/legitfit-well-known.yml
- group: auth
  href: https://artifacts.apis.io/legitfit/authentication/legitfit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/legitfit-authentication.yml
- group: auth
  href: https://artifacts.apis.io/legitfit/scopes/legitfit-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/legitfit-scopes.yml
- group: design
  href: https://artifacts.apis.io/legitfit/conventions/legitfit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/legitfit-conventions.yml
- group: design
  href: https://artifacts.apis.io/legitfit/errors/legitfit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/legitfit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/legitfit/conformance/legitfit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/legitfit-conformance.yml
- group: operate
  href: https://artifacts.apis.io/legitfit/rate-limits/legitfit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/legitfit-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/legitfit/security/legitfit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/legitfit-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/legitfit/llms/legitfit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/legitfit-llms.txt
- group: build
  href: https://artifacts.apis.io/legitfit/integrations/_index.yml
  title: ''
  type: Integrations
  url: integrations/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://support.legitfit.com/business
- group: company
  title: ''
  type: Blog
  url: https://legitfit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://legitfit.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://legitfit.com/sign-up-free
- group: start
  title: ''
  type: Login
  url: https://legitfit.com/authenticate/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legitfit.com/terms
- group: commercial
  href: https://artifacts.apis.io/legitfit/terms/legitfit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/legitfit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/legitfit/eligibility/legitfit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/legitfit-eligibility.yml
created: '2026-07-17'
description: LegitFit is an Irish gym, studio and fitness-business management platform based in Cork, serving gyms, yoga and pilates studios, CrossFit boxes, leisure centres, personal trainers and multi-location operators. The product covers class and appointment scheduling with drag-and-drop timetables and waiting lists, membership and package management with auto-renewals, integrated online and offline payments built on Stripe, client and staff management, payroll and performance tracking, exercise programming, automated communications and lead nurture, a branded member app, and an AI assistant ("Lia") for revenue forecasting and programming. LegitFit publishes no public developer portal or OpenAPI description, but it does operate an OAuth 2.1-protected Model Context Protocol (MCP) server at https://legitfit.com/api/mcp, discoverable through RFC 8414 authorization-server and RFC 9728 protected-resource metadata, with mcp:read and mcp:write scopes.
image: https://cdn.prod.website-files.com/604d0cad0c813222fc3c19be/62cc3c109568ace3f67540e5_favicon32x32.png
layout: provider
mcp_servers:
- description: Remote MCP server at legitfit.com over HTTP.
  name: LegitFit MCP Server
  slug: legitfit
modified: '2026-07-19'
name: LegitFit
nav: Providers
network: true
overview: 'LegitFit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Gym Management, Studio Management, and Scheduling.


  LegitFit''s developer surface includes authentication, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
random_paper: 16
rate_limits:
- limit_count: 1
  name: LegitFit Rate Limits
  slug: legitfit-rate-limits
scopes:
- name: LegitFit Scopes
  scope_count: 2
  slug: legitfit-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 19.5
      score: 25.0
      weight: 0.15
    base: 22.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.5
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - ireland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 23.5
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/legitfit/legitfit-2026-07-25T224838.png
security:
- kind: authentication
  name: LegitFit Authentication
  slug: legitfit-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: LegitFit Domain Security
  slug: legitfit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: legitfit
tags:
- Company
- Fitness
- Gym Management
- Studio Management
- Scheduling
- Membership
- Payments
- Software-as-a-Service
- MCP
- Ireland
website: https://legitfit.com/
---
