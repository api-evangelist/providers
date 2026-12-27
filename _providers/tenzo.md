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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Public REST API for accessing restaurant analytics data — locations, areas, sales, and forecast data — secured with OAuth 2.0 Bearer tokens. Partners integrate via the Authorization Code flow to pull '
  name: Tenzo API
  slug: tenzo-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://www.gotenzo.com/resources/insights-tenzo/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.gotenzo.com/feed/
- group: company
  title: ''
  type: Website
  url: https://gotenzo.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.gotenzo.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.gotenzo.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://support.gotenzo.com/developers/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.gotenzo.com/developers/auth-flow/
- group: auth
  title: ''
  type: Authentication
  url: https://support.gotenzo.com/developers/auth-flow/
- group: agent
  href: https://artifacts.apis.io/tenzo/mcp/tenzo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tenzo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/tenzo/scopes/tenzo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tenzo-scopes.yml
- group: design
  href: https://artifacts.apis.io/tenzo/conventions/tenzo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tenzo-conventions.yml
- group: design
  href: https://artifacts.apis.io/tenzo/lifecycle/tenzo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tenzo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/tenzo/changelog/tenzo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tenzo-changelog.yml
- group: design
  href: https://artifacts.apis.io/tenzo/conformance/tenzo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tenzo-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.gotenzo.com/gdpr/
- group: auth
  href: https://artifacts.apis.io/tenzo/security/tenzo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenzo-domain-security.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gotenzo.com
- group: agent
  href: https://artifacts.apis.io/tenzo/llms/tenzo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenzo-llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.gotenzo.com/resources/insights/technology/
- group: operate
  title: ''
  type: Support
  url: https://support.gotenzo.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gotenzo.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/tenzo/privacy/tenzo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenzo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tenzo/compliance/tenzo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tenzo-compliance.yml
created: '2026-07-17'
description: Tenzo is a restaurant analytics and business-intelligence platform that unifies data from point-of-sale, labor scheduling, inventory, reviews, and reservation systems into a single reporting layer. It aggregates across 90+ integrated platforms and layers AI, demand forecasting, and automated reporting on top so multi-site restaurant operators can manage staffing, food and labor cost, and revenue. Tenzo exposes a public REST API (api.gotenzo.com/public/v1), an OAuth 2.0 Authorization Code (PKCE) partner integration for per-customer access, and a hosted Model Context Protocol (MCP) server for connecting AI assistants directly to restaurant data.
image: https://support.gotenzo.com/wp-content/uploads/2026/05/TenzoLogo_RGB_orange.svg
layout: provider
mcp_servers:
- description: The Tenzo MCP server gives AI assistants read-only access to restaurant analytics, reviews, and manager logs through natural language. Users authorize with their Tenzo account via OAuth on first conne
  name: Tenzo MCP Server
  slug: tenzo
modified: '2026-10-06'
name: Tenzo
nav: Providers
network: true
overview: 'Tenzo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Analytics, Business Intelligence, and Reporting.


  Tenzo''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, support, and 16 more developer resources.'
random_paper: 0
scopes:
- name: Tenzo Scopes
  scope_count: 4
  slug: tenzo-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 33.3
  previous_composite: 30.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenzo/tenzo-2026-09-02T163116.png
security:
- kind: authentication
  name: Tenzo Authentication
  slug: tenzo-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Tenzo Domain Security
  slug: tenzo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tenzo
tags:
- Company
- Restaurant
- Analytics
- Business Intelligence
- Reporting
- Forecasting
- Hospitality
- Point-of-Sale
- Data Aggregation
- MCP
- Artificial Intelligence
website: https://gotenzo.com/
---
