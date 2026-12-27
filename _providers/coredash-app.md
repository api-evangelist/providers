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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 28.9
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: 'Per-project JSON-RPC 2.0 API at POST /api/mcp that follows the Model Context Protocol (tools/call) and returns real-user Core Web Vitals data through the get_metrics, get_timeseries and get_histogram '
  name: CoreDash Data API (JSON-RPC / MCP)
  slug: coredash-data-api
- description: REST project CRUD for agency accounts (GET/POST /api/agency/projects, GET/PATCH/DELETE /api/agency/projects/:id) plus cross-account data pulls through the JSON-RPC endpoint, authenticated with a maste
  name: CoreDash Agency API
  slug: coredash-agency-api
- description: JSON REST API for uptime monitors and checks (GET/POST /api/uptime/monitors, GET/PATCH/DELETE /api/uptime/monitors/:id), also exposed as MCP tools (list_uptime_monitors, get_uptime_monitor); Bearer pr
  name: CoreDash Uptime API
  slug: coredash-uptime-api
- description: Deployment endpoints for CI/CD pipelines, POST /api/project/releases/ingest to record a release tag and POST /api/project/releases/check to gate a deploy on Core Web Vitals, authenticated with a Beare
  name: CoreDash Releases API (CI/CD)
  slug: coredash-releases-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/coredash-app/rate-limits/coredash-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coredash-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/coredash-app/plans/coredash-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coredash-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/coredash-app/conventions/coredash-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coredash-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coredash-app/authentication/coredash-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coredash-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coredash-app/scopes/coredash-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coredash-app-scopes.yml
- group: design
  href: https://artifacts.apis.io/coredash-app/lifecycle/coredash-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/coredash-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/coredash-app/errors/coredash-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/coredash-app-error-codes.yml
- group: design
  href: https://artifacts.apis.io/coredash-app/errors/coredash-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/coredash-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/coredash-app/conformance/coredash-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coredash-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/coredash-app/mcp/coredash-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coredash-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coredash-app/well-known/coredash-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coredash-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/coredash-app/hosts/coredash-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coredash-app-hosts.yml
- group: build
  href: https://artifacts.apis.io/coredash-app/integrations/coredash-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coredash-app-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coredash-app/vendors/coredash-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coredash-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/coredash-app/packages/coredash-app-packages.yml
  title: ''
  type: SDKs
  url: packages/coredash-app-packages.yml
- group: build
  href: https://artifacts.apis.io/coredash-app/packages/coredash-app-packages.yml
  title: ''
  type: Packages
  url: packages/coredash-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/coredash-app/security/coredash-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coredash-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coredash.app/
- group: docs
  title: ''
  type: APIReference
  url: https://www.coredash.app/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.coredash.app/core-web-vitals-mcp-server
- group: other
  title: ''
  type: Features
  url: https://www.coredash.app/features
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coredash.app/pricing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.coredash.app/pricing/agency
- group: start
  title: ''
  type: SignUp
  url: https://coredash.app/signup
- group: start
  title: ''
  type: Login
  url: https://app.coredash.app/
- group: operate
  title: ''
  type: Support
  url: https://www.coredash.app/contact
- group: company
  title: ''
  type: About
  url: https://www.coredash.app/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.coredash.app/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coredash.app/privacy
- group: commercial
  href: https://artifacts.apis.io/coredash-app/terms/coredash-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/coredash-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/coredash-app/privacy/coredash-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coredash-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/coredash-app/eligibility/coredash-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/coredash-app-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/coredash-app/data-license/coredash-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/coredash-app-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://coredash.app/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.coredash.app/.well-known/agent-skills/index.json
created: '2026-11-04'
description: CoreDash (Core/Dash) is a real-user monitoring (RUM) platform for Google's Core Web Vitals, built by performance consultant Arjen Karel and operated from Bergen op Zoom, Netherlands (KvK 27307732). It collects LCP, INP, CLS and other field metrics from real visitors with real-time attribution and segmentation across 25 filter dimensions, and exposes that data through a JSON-RPC API that follows the Model Context Protocol, a hosted MCP server for AI agents such as Claude, Cursor and Windsurf, the CWV Superpowers AI diagnosis agent, and a WordPress plugin, with standard and agency pricing plans.
image: https://www.coredash.app/static/img/cd/coredashlogo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at app.coredash.app over streamable HTTP requiring OAuth; 6 tools listed.
  name: CoreDash MCP Server
  slug: coredash
modified: '2026-11-04'
name: CoreDash
nav: Providers
network: true
overview: 'CoreDash is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Core Web Vitals, Real User Monitoring, Web Performance, and Observability.


  CoreDash''s developer surface includes authentication, API reference, documentation, pricing, signup flow, support, and 29 more developer resources.'
plans:
- name: CoreDash Plans Pricing
  plan_count: 4
  slug: coredash-app-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: CoreDash Rate Limits
  slug: coredash-app-rate-limits
scopes:
- name: CoreDash Scopes
  scope_count: 1
  slug: coredash-app-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 37.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.23
  coverage:
    artifact_dirs: 21
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 45.8
    discoverability: 73.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoreDash Authentication
  slug: coredash-app-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: CoreDash Domain Security
  slug: coredash-app-domain-security
  summary_line: TLSv1.3
slug: coredash-app
tags:
- Company
- Core Web Vitals
- Real User Monitoring
- Web Performance
- Observability
- MCP
- JSON-RPC
- AI Agents
website: https://www.coredash.app/
---
