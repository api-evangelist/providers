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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Token-authenticated REST API for navigating project folders, collections and datasets, querying dataset rows with limit/offset pagination, appending rows to collections through update sets, and listin
  name: Redbird REST API
  slug: redbird-rest-api
- description: Remote Model Context Protocol server (streamable HTTP, OAuth 2.1 with dynamic client registration) that lets AI assistants list and connect the user's third-party sources, request data with the user's
  name: Redbird MCP Server
  slug: redbird-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/redbird/rate-limits/redbird-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redbird-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redbird/plans/redbird-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redbird-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redbird/conventions/redbird-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redbird-conventions.yml
- group: auth
  href: https://artifacts.apis.io/redbird/authentication/redbird-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redbird-authentication.yml
- group: auth
  href: https://artifacts.apis.io/redbird/scopes/redbird-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/redbird-scopes.yml
- group: design
  href: https://artifacts.apis.io/redbird/errors/redbird-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/redbird-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/redbird/llms/redbird-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redbird-llms.txt
- group: agent
  href: https://artifacts.apis.io/redbird/mcp/redbird-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/redbird-mcp.yml
- group: agent
  href: https://artifacts.apis.io/redbird/well-known/redbird-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redbird-well-known.yml
- group: other
  href: https://artifacts.apis.io/redbird/hosts/redbird-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/redbird-hosts.yml
- group: build
  href: https://artifacts.apis.io/redbird/integrations/redbird-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/redbird-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/redbird/vendors/redbird-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/redbird-vendors.yml
- group: build
  href: https://artifacts.apis.io/redbird/packages/redbird-packages.yml
  title: ''
  type: Packages
  url: packages/redbird-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.redbird.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redbird.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.redbird.io/docs/get-started-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redbird.io/get-started/
- group: start
  title: ''
  type: SignUp
  url: https://www.redbird.io/get-started/
- group: start
  title: ''
  type: Login
  url: https://app.redbird.io/login/?next=/
- group: company
  title: ''
  type: Blog
  url: https://www.redbird.io/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.redbird.io/press/
- group: operate
  title: ''
  type: Contact
  url: https://www.redbird.io/contact/
- group: company
  title: ''
  type: About
  url: https://www.redbird.io/about/
- group: build
  title: ''
  type: Integrations
  url: https://www.redbird.io/integrations/
- group: build
  title: ''
  type: SDKs
  url: https://www.redbird.io/product/sdk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redbird.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redbird.io/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/redbird-io
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@redbird-ai
- group: auth
  href: https://artifacts.apis.io/redbird/security/redbird-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redbird-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.redbird.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.redbird.io/privacy/
created: '2026-12-23'
description: Redbird (Redbird AI) is a Y Combinator-backed AI-powered workflow automation platform for business teams. It connects data sources and third-party tools, runs AI agents for data collection, preparation, analysis, reporting and business actions, and delivers dashboards, sheets and presentations through a conversational interface. Developers reach it through a token-authenticated REST API on app.redbird.io for project folders, collections, datasets and workflow runs, a Python Agent SDK, and a remote OAuth-protected MCP server at mcp.redbird.io that lets Claude, ChatGPT and other assistants query connected sources and published workflows.
image: https://www.redbird.io/assets/og-image.gif?v=2
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.redbird.io over streamable HTTP requiring OAuth; 20 tools listed.
  name: Redbird MCP Server
  slug: redbird-mcp
modified: '2026-12-23'
name: Redbird
nav: Providers
network: true
overview: 'Redbird is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workflow Automation, Analytics, and Data Integration.


  Redbird''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, engineering blog, YouTube channel, and 25 more developer resources.'
plans:
- name: Redbird Plans Pricing
  plan_count: 3
  slug: redbird-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Redbird Rate Limits
  slug: redbird-rate-limits
scopes:
- name: Redbird Scopes
  scope_count: 1
  slug: redbird-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 30.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.05
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 76.7
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Redbird Authentication
  slug: redbird-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Redbird Domain Security
  slug: redbird-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redbird
tags:
- Company
- Artificial Intelligence
- Workflow Automation
- Analytics
- Data Integration
- Reporting
- MCP
- AI Agents
website: https://www.redbird.io/
---
