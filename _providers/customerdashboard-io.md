---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
- description: Remote Model Context Protocol server (Streamable HTTP with OAuth sign-in) through which an AI assistant can connect a data source, create dashboards and widgets, add customers, preview queries and pub
  name: CustomerDashboard MCP Server
  slug: customerdashboard-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/customerdashboard-io/plans/customerdashboard-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/customerdashboard-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/customerdashboard-io/conventions/customerdashboard-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/customerdashboard-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/customerdashboard-io/sandbox/customerdashboard-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/customerdashboard-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/customerdashboard-io/authentication/customerdashboard-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/customerdashboard-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/customerdashboard-io/scopes/customerdashboard-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/customerdashboard-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/customerdashboard-io/conformance/customerdashboard-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/customerdashboard-io-conformance.yml
- group: build
  href: https://artifacts.apis.io/customerdashboard-io/mcp/customerdashboard-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/customerdashboard-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/customerdashboard-io/mcp/customerdashboard-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/customerdashboard-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/customerdashboard-io/well-known/customerdashboard-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/customerdashboard-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/customerdashboard-io/hosts/customerdashboard-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/customerdashboard-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/customerdashboard-io/integrations/customerdashboard-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/customerdashboard-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/customerdashboard-io/vendors/customerdashboard-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/customerdashboard-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/customerdashboard-io/security/customerdashboard-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/customerdashboard-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://customerdashboard.io/
- group: docs
  title: ''
  type: Documentation
  url: https://app.customerdashboard.io/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.customerdashboard.io/docs/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://customerdashboard.io/blog/
- group: other
  title: ''
  type: UseCases
  url: https://customerdashboard.io/use-cases/
- group: start
  title: ''
  type: SignUp
  url: https://app.customerdashboard.io/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.customerdashboard.io/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.customerdashboard.io/legal/privacy/
- group: commercial
  title: ''
  type: DataProcessingAgreement
  url: https://app.customerdashboard.io/legal/dpa/
- group: commercial
  href: https://artifacts.apis.io/customerdashboard-io/terms/customerdashboard-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/customerdashboard-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/customerdashboard-io/privacy/customerdashboard-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/customerdashboard-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/customerdashboard-io/eligibility/customerdashboard-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/customerdashboard-io-eligibility.yml
created: '2026-11-04'
description: CustomerDashboard (customerdashboard.io) is a white-label, customer-facing analytics service operated by Boundlessly Oy, a company registered in Finland (Business ID 3657531-6). Teams connect a data source such as a database or spreadsheet, build one branded dashboard of charts and tables, and add client accounts so that each client automatically sees only their own data. It is aimed at client reporting for agencies and consultants, affiliate and reseller reporting, pilots and stakeholder reporting, and it exposes a remote Model Context Protocol (MCP) server at https://app.customerdashboard.io/mcp (OAuth sign-in) so AI assistants such as ChatGPT, Claude and Cursor can create dashboards, widgets and customers. Paid plans start at $29/month with a 14-day free trial.
image: https://customerdashboard.io/assets/images/customerdashboard-preview-image.jpeg
layout: provider
mcp_servers:
- description: Remote MCP server at app.customerdashboard.io over streamable HTTP requiring OAuth; 42 tools listed.
  name: CustomerDashboard MCP Server
  slug: customerdashboard
modified: '2026-11-04'
name: CustomerDashboard
nav: Providers
network: true
overview: 'CustomerDashboard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Dashboards, Customer-Facing Analytics, and Embedded Analytics.


  CustomerDashboard''s developer surface includes sandbox, authentication, documentation, getting-started guide, engineering blog, signup flow, and 19 more developer resources.'
plans:
- name: CustomerDashboard Plans Pricing
  plan_count: 5
  slug: customerdashboard-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: CustomerDashboard Rate Limits
  slug: customerdashboard-io-rate-limits
scopes:
- name: CustomerDashboard Scopes
  scope_count: 10
  slug: customerdashboard-io-scopes
  summary_line: 10 scopes
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 28.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.97
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.0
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
  name: CustomerDashboard Authentication
  slug: customerdashboard-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CustomerDashboard Domain Security
  slug: customerdashboard-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: customerdashboard-io
tags:
- Company
- Analytics
- Dashboards
- Customer-Facing Analytics
- Embedded Analytics
- Client Reporting
- White Label
- Multi-Tenant
- MCP
- Software-as-a-Service
website: https://customerdashboard.io/
---
