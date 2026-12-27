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
    markdown_negotiation: true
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
  score: 31.6
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Remote MCP server (Streamable HTTP) giving authorized AI assistants historical and on-demand realtime GA4 reports, field discovery and compatibility checks, report usage, and saved Howzi KPI dashboard
  name: Howzi MCP Server for Google Analytics 4
  slug: howzi-mcp-ga4
- description: Remote MCP server (Streamable HTTP) giving authorized AI assistants Search Analytics reports and saved Search Console dashboards for authorized properties. Requires OAuth 2.0 authorization code with P
  name: Howzi MCP Server for Google Search Console
  slug: howzi-mcp-gsc
- description: Remote MCP server (Streamable HTTP) giving authorized AI assistants bounded historical advertiser reports, field discovery and saved Google Ads dashboards. Requires OAuth 2.0 authorization code with P
  name: Howzi MCP Server for Google Ads
  slug: howzi-mcp-gads
- description: Remote MCP server (Streamable HTTP) giving authorized AI assistants asynchronous bounded Meta Ads reporting jobs, field discovery and saved Meta Ads dashboards. Requires OAuth 2.0 authorization code w
  name: Howzi MCP Server for Meta Ads
  slug: howzi-mcp-mads
- description: Remote MCP server (Streamable HTTP) giving authorized AI assistants one connection across every data source the user authorizes. Requires OAuth 2.0 authorization code with PKCE and the mcp.read scope;
  name: Howzi MCP Server for All services
  slug: howzi-mcp-all
artifact_total: 11
common:
- group: operate
  href: https://artifacts.apis.io/howzi-ai/rate-limits/howzi-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/howzi-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/howzi-ai/plans/howzi-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/howzi-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/howzi-ai/conventions/howzi-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/howzi-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/howzi-ai/conventions/howzi-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/howzi-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/howzi-ai/authentication/howzi-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/howzi-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/howzi-ai/scopes/howzi-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/howzi-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/howzi-ai/errors/howzi-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/howzi-ai-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/howzi-ai/mcp/howzi-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/howzi-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/howzi-ai/well-known/howzi-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/howzi-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/howzi-ai/hosts/howzi-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/howzi-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/howzi-ai/integrations/howzi-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/howzi-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/howzi-ai/vendors/howzi-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/howzi-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/howzi-ai/security/howzi-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/howzi-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://howzi.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://howzi.ai/developers/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://howzi.ai/developers/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://howzi.ai/get-started
- group: start
  title: ''
  type: Login
  url: https://app.howzi.ai
- group: commercial
  title: ''
  type: Pricing
  url: https://howzi.ai/pro
- group: operate
  title: ''
  type: Support
  url: https://howzi.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://howzi.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://howzi.ai/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://howzi.ai/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://howzi.ai/privacy
created: '2026-12-24'
description: Howzi is an analytics companion operated by Velyoo AG (Chur, Switzerland) that lets people ask questions about their marketing data in ChatGPT, Claude, Microsoft Copilot, Meta Muse or the Howzi Web App. It publishes remote Model Context Protocol servers for Google Analytics 4, Google Search Console, Google Ads and Meta Ads, plus an All-services endpoint, secured with OAuth 2.0 authorization code and PKCE. Access to the underlying data sources is read-only; the only documented write is saving Howzi dashboard preferences. Free, Pro and Team plans set a shared daily report-retrieval allowance.
image: https://howzi.ai/assets/brand/howzi-logo-vector.svg
layout: provider
mcp_servers:
- description: Howzi (operated by Velyoo AG) publishes remote MCP servers over Streamable HTTP for Google Analytics 4, Google Search Console, Google Ads, Meta Ads and an All-services endpoint. Every endpoint require
  name: Howzi MCP servers
  slug: howzi-mcp-servers
modified: '2026-12-24'
name: Howzi
nav: Providers
network: true
overview: 'Howzi is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Analytics, Google Analytics, MCP, and Advertising.


  Howzi''s developer surface includes authentication, documentation, getting-started guide, pricing, support, and 19 more developer resources.'
plans:
- name: Howzi Plans Pricing
  plan_count: 3
  slug: howzi-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Howzi Rate Limits
  slug: howzi-ai-rate-limits
scopes:
- name: Howzi Scopes
  scope_count: 1
  slug: howzi-ai-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 17.9
      score: 31.9
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.79
  coverage:
    artifact_dirs: 14
    catalog_earned: 64.0
    catalog_earned_first_party: 24.0
    catalog_gap: 51.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 73.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Howzi Authentication
  slug: howzi-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Howzi Domain Security
  slug: howzi-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: howzi-ai
tags:
- Company
- Marketing Analytics
- Google Analytics
- MCP
- Advertising
- SEO
- AI Assistant
- Dashboards
website: https://howzi.ai/
---
