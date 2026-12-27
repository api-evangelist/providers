---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
  band_gated_from: agent-native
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
    event_surface_described: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Resource-oriented REST API (v1.0) for Runrun.it work and project management: tasks, projects, boards, clients, teams, users, comments, documents, evaluations, and time-worked reporting. JSON, ISO 8601'
  name: Runrun.it API
  slug: runrunit-api
artifact_total: 7
asyncapis:
- description: ''
  name: Nova Lima Webhooks
  slug: nova-lima-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://runrun.it
- group: start
  title: ''
  type: DeveloperPortal
  url: https://runrun.it/api/documentation
- group: docs
  title: ''
  type: Documentation
  url: https://runrun.it/api/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://runrun.it/api/documentation
- group: operate
  title: ''
  type: Support
  url: https://help.runrun.it/english
- group: company
  title: ''
  type: Blog
  url: https://blog.runrun.it/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Runrunit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://runrun.it/en-US/privacy
- group: auth
  href: https://artifacts.apis.io/nova-lima/authentication/nova-lima-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nova-lima-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nova-lima/scopes/nova-lima-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nova-lima-scopes.yml
- group: design
  href: https://artifacts.apis.io/nova-lima/conventions/nova-lima-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nova-lima-conventions.yml
- group: operate
  href: https://artifacts.apis.io/nova-lima/rate-limits/nova-lima-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nova-lima-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/nova-lima/asyncapi/nova-lima-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nova-lima-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/nova-lima/mcp/nova-lima-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nova-lima-mcp.yml
- group: build
  href: https://artifacts.apis.io/nova-lima/packages/nova-lima-packages.yml
  title: ''
  type: Packages
  url: packages/nova-lima-packages.yml
- group: design
  href: https://artifacts.apis.io/nova-lima/lifecycle/nova-lima-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nova-lima-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nova-lima/conformance/nova-lima-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nova-lima-conformance.yml
- group: design
  href: https://artifacts.apis.io/nova-lima/errors/nova-lima-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nova-lima-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/nova-lima/well-known/nova-lima-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nova-lima-well-known.yml
- group: design
  href: https://artifacts.apis.io/nova-lima/data-model/nova-lima-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nova-lima-data-model.yml
- group: agent
  href: https://artifacts.apis.io/nova-lima/llms/nova-lima-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nova-lima-llms.txt
- group: auth
  href: https://artifacts.apis.io/nova-lima/security/nova-lima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nova-lima-domain-security.yml
- group: other
  href: https://artifacts.apis.io/nova-lima/privacy/nova-lima-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nova-lima-privacy-policy.yml
created: '2026-07-17'
description: Runrun.it (headquartered in Nova Lima, Brazil, and backed by 500 Global) is process and project management software that automates work requests and organizes a team's tasks, projects, clients, time tracking, and documents in a single place. Its public REST API (v1.0) exposes tasks, projects, boards and board stages, clients, teams, users, comments, documents, evaluations, templates, and time-worked reporting, authenticated with App-Key and User-Token request headers on paid plans. The platform also publishes an OAuth 2.0/2.1 authorization server (authorization code + PKCE), a hosted OAuth-protected MCP server at /mcp, and a webhook event system covering roughly 35 task, project, client, team, and comment events.
image: https://runrun.it/static/images/logo_1200X630.png
layout: provider
mcp_servers:
- description: Remote MCP server at runrun.it over HTTP.
  name: Nova Lima MCP Server
  slug: runrun-it
modified: '2026-07-20'
name: Nova Lima
nav: Providers
network: true
overview: 'Nova Lima is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Task Management, Work Management, and Productivity.


  The Nova Lima catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Nova Lima''s developer surface includes documentation, API reference, support, engineering blog, authentication, and 18 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 1
  name: Nova Lima Rate Limits
  slug: nova-lima-rate-limits
scopes:
- name: Nova Lima Scopes
  scope_count: 1
  slug: nova-lima-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 33.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.01
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 35.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nova-lima/nova-lima-2026-08-07T185626.png
security:
- kind: authentication
  name: Nova Lima Authentication
  slug: nova-lima-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Nova Lima Domain Security
  slug: nova-lima-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nova-lima
tags:
- Company
- Project Management
- Task Management
- Work Management
- Productivity
- Time Tracking
- Team Collaboration
- Software-as-a-Service
- Brazil
website: https://runrun.it
---
