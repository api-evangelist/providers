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
    idempotency: documented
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: JSON REST API used by the JustRoadmap mobile apps and integrations to read and manage roadmaps, team workspaces, constellation (parent/child) roadmaps, cross-roadmap dependencies and the stakeholder v
  name: JustRoadmap API v1
  slug: justroadmap-api-v1
- description: Remote MCP server (Streamable HTTP) that lets AI assistants read and change JustRoadmap roadmaps; assistants sign in through OAuth 2.1, and the protected-resource document advertises the scopes roadma
  name: JustRoadmap MCP Server
  slug: justroadmap-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/justroadmap-io/rate-limits/justroadmap-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/justroadmap-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/justroadmap-io/plans/justroadmap-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/justroadmap-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/justroadmap-io/changelog/justroadmap-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/justroadmap-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/justroadmap-io/conventions/justroadmap-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/justroadmap-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/justroadmap-io/conventions/justroadmap-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/justroadmap-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/justroadmap-io/authentication/justroadmap-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/justroadmap-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/justroadmap-io/scopes/justroadmap-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/justroadmap-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/justroadmap-io/lifecycle/justroadmap-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/justroadmap-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/justroadmap-io/lifecycle/justroadmap-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/justroadmap-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/justroadmap-io/errors/justroadmap-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/justroadmap-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/justroadmap-io/conformance/justroadmap-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justroadmap-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/justroadmap-io/mcp/justroadmap-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/justroadmap-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/justroadmap-io/well-known/justroadmap-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justroadmap-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/justroadmap-io/hosts/justroadmap-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/justroadmap-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/justroadmap-io/security/justroadmap-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justroadmap-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.justroadmap.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.justroadmap.io/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.justroadmap.io/developers/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.justroadmap.io/help
- group: operate
  title: ''
  type: Support
  url: https://www.justroadmap.io/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://www.justroadmap.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.justroadmap.io/sign-in
- group: start
  title: ''
  type: Login
  url: https://www.justroadmap.io/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.justroadmap.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://www.justroadmap.io/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.justroadmap.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.justroadmap.io/privacy
- group: company
  title: ''
  type: About
  url: https://www.justroadmap.io/about
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/justroadmap/id6834851114
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=io.justroadmap.app
created: '2026-12-25'
description: JustRoadmap is a simple visual roadmap maker from Clifty Inc. that puts lanes, milestones and dependencies on one timeline viewable by week, month or year, with team workspaces, cross-roadmap dependencies, a Constellation stakeholder view, and iOS and Android apps. It exposes a remote MCP server at https://www.justroadmap.io/mcp that lets AI assistants read and change roadmaps, plus a JSON REST API v1 at https://www.justroadmap.io/api/v1 authenticated with a Clerk session bearer token; the API and MCP are available on every plan.
image: https://www.justroadmap.io/apple-icon.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server (Streamable HTTP) from JustRoadmap (Clifty Inc.) that lets AI assistants read roadmaps and make allowed changes: lanes, items, milestones, dates, progress, checklists, depen'
  name: JustRoadmap MCP Server
  slug: justroadmap-mcp-server
modified: '2026-12-25'
name: JustRoadmap
nav: Providers
network: true
overview: 'JustRoadmap is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Roadmaps, Product Management, Project Planning, and Timelines.


  JustRoadmap''s developer surface includes changelog, authentication, API reference, documentation, support, pricing, signup flow, and 23 more developer resources.'
plans:
- name: JustRoadmap Plans Pricing
  plan_count: 3
  slug: justroadmap-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 5
  name: JustRoadmap Rate Limits
  slug: justroadmap-io-rate-limits
scopes:
- name: JustRoadmap Scopes
  scope_count: 2
  slug: justroadmap-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 38.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.36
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
    discoverability: 68.3
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  name: JustRoadmap Authentication
  slug: justroadmap-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: JustRoadmap Domain Security
  slug: justroadmap-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: justroadmap-io
tags:
- Company
- Roadmaps
- Product Management
- Project Planning
- Timelines
- MCP
- Productivity
website: https://www.justroadmap.io/
---
