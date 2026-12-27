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
    idempotency: derived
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
  score: 24.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (streamable HTTP) for Gizmo Analytics workspaces. Tools cover fleet summaries, growth and anomaly detection, traffic change explanations, realtime visitors, conversion reports
  name: Gizmo Analytics MCP Server
  slug: gizmo-analytics-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/gizmoanalytics-io/rate-limits/gizmoanalytics-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gizmoanalytics-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gizmoanalytics-io/plans/gizmoanalytics-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gizmoanalytics-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gizmoanalytics-io/conventions/gizmoanalytics-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/gizmoanalytics-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/gizmoanalytics-io/conventions/gizmoanalytics-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gizmoanalytics-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gizmoanalytics-io/authentication/gizmoanalytics-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gizmoanalytics-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gizmoanalytics-io/scopes/gizmoanalytics-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/gizmoanalytics-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/gizmoanalytics-io/lifecycle/gizmoanalytics-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gizmoanalytics-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gizmoanalytics-io/conformance/gizmoanalytics-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gizmoanalytics-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gizmoanalytics-io/mcp/gizmoanalytics-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gizmoanalytics-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gizmoanalytics-io/well-known/gizmoanalytics-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gizmoanalytics-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gizmoanalytics-io/hosts/gizmoanalytics-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/gizmoanalytics-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/gizmoanalytics-io/integrations/gizmoanalytics-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/gizmoanalytics-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gizmoanalytics-io/vendors/gizmoanalytics-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/gizmoanalytics-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/gizmoanalytics-io/packages/gizmoanalytics-io-packages.yml
  title: ''
  type: SDKs
  url: packages/gizmoanalytics-io-packages.yml
- group: build
  href: https://artifacts.apis.io/gizmoanalytics-io/packages/gizmoanalytics-io-packages.yml
  title: ''
  type: Packages
  url: packages/gizmoanalytics-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://gizmoanalytics.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gizmoanalytics.io/en/mcp-analytics
- group: commercial
  title: ''
  type: Pricing
  url: https://gizmoanalytics.io/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://gizmoanalytics.io/en/login
- group: start
  title: ''
  type: Login
  url: https://gizmoanalytics.io/en/login
- group: operate
  title: ''
  type: Support
  url: https://gizmoanalytics.io/en/contact
- group: company
  title: ''
  type: About
  url: https://gizmoanalytics.io/en/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gizmoanalytics.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gizmoanalytics.io/en/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://gizmoanalytics.io/en/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://gizmoanalytics.io/en/privacy
- group: auth
  href: https://artifacts.apis.io/gizmoanalytics-io/security/gizmoanalytics-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gizmoanalytics-io-domain-security.yml
created: '2026-12-25'
description: Gizmo Analytics (Gizmo Analytics, LLC, built by Chestnut Automation) is a privacy-first, cookieless web analytics service positioned as a Google Analytics alternative for indie operators who run fleets of small sites. A 5KB tracking script auto-provisions sites from their first event, and a hosted Model Context Protocol server at gizmoanalytics.io/mcp, included on every plan including Free, lets Claude, Cursor, Codex and other MCP clients install tracking, verify installs, create goals and funnels, tag sites, attribute revenue from Stripe, Lemon Squeezy, Polar or RevenueCat, and query traffic, using OAuth 2.1 or an admin API key.
image: https://gizmoanalytics.io/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at gizmoanalytics.io over streamable HTTP requiring OAuth; 37 tools listed.
  name: Gizmo Analytics MCP Server
  slug: gizmoanalytics
modified: '2026-12-25'
name: Gizmo Analytics
nav: Providers
network: true
overview: 'Gizmo Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Web Analytics, Privacy, and Cookieless.


  Gizmo Analytics'' developer surface includes authentication, documentation, pricing, signup flow, support, and 22 more developer resources.'
plans:
- name: Gizmo Analytics Plans Pricing
  plan_count: 5
  slug: gizmoanalytics-io-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Gizmo Analytics Rate Limits
  slug: gizmoanalytics-io-rate-limits
scopes:
- name: Gizmo Analytics Scopes
  scope_count: 2
  slug: gizmoanalytics-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 15.1
      score: 36.5
      weight: 0.15
    base: 31.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.8
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gizmo Analytics Authentication
  slug: gizmoanalytics-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Gizmo Analytics Domain Security
  slug: gizmoanalytics-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gizmoanalytics-io
tags:
- Company
- Analytics
- Web Analytics
- Privacy
- Cookieless
- MCP
- AI Agents
- Google Analytics Alternative
website: https://gizmoanalytics.io/
---
