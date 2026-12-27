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
    idempotency: documented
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
  score: 28.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Projexion's hosted remote MCP server (streamable HTTP). Tools read dashboards, widgets and tables, run stored calculations, search the knowledgebase, query and mutate workspace data through GraphQL, a
  name: Projexion MCP Server
  slug: projexion-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/projexion-io/plans/projexion-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/projexion-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/projexion-io/conventions/projexion-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/projexion-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/projexion-io/conventions/projexion-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/projexion-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.projexion.io/compliance
- group: auth
  href: https://artifacts.apis.io/projexion-io/authentication/projexion-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/projexion-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/projexion-io/scopes/projexion-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/projexion-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/projexion-io/lifecycle/projexion-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/projexion-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/projexion-io/llms/projexion-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/projexion-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/projexion-io/mcp/projexion-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/projexion-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/projexion-io/well-known/projexion-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/projexion-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/projexion-io/hosts/projexion-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/projexion-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/projexion-io/integrations/projexion-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/projexion-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/projexion-io/vendors/projexion-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/projexion-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://www.projexion.io/status/
- group: auth
  title: ''
  type: Security
  url: https://www.projexion.io/security/
- group: auth
  href: https://artifacts.apis.io/projexion-io/security/projexion-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/projexion-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/projexion-io/security/projexion-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/projexion-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://projexion.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.projexion.io/mcp-docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.projexion.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.projexion.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.projexion.io/terms/
- group: start
  title: ''
  type: Login
  url: https://app.projexion.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.projexion.io/signup
- group: operate
  title: ''
  type: Support
  url: https://www.projexion.io/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PROJEXION
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/projexion-io/
- group: operate
  title: ''
  type: FAQ
  url: https://www.projexion.io/faq/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.projexion.io/privacy/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://api.projexion.io/api/mcp
  - status: 200
    url: https://www.projexion.io/mcp
  - status: 403
    url: https://projexion.io/mcp
  - status: 200
    url: https://projexion.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Projexion, Inc. runs a construction analytics platform and managed BI service for general contractors, owners and design-builders. It connects Procore, Sage 300 CRE, Foundation, CMiC, Primavera P6 and other construction systems, reconciles the data nightly, and delivers dashboards, a construction KPI library, the Argus morning risk briefing and the IRIS AI assistant. Its hosted remote MCP server at api.projexion.io lets Claude, ChatGPT, Cursor and other MCP clients read dashboards, run stored calculations and build reports under the signed-in user's OAuth-scoped permissions.
image: https://avatars.githubusercontent.com/u/105116220?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at api.projexion.io over streamable HTTP requiring OAuth; 29 tools listed.
  name: Projexion MCP Server
  slug: projexion-mcp
modified: '2026-12-25'
name: Projexion
nav: Providers
network: true
overview: 'Projexion is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Analytics, Business Intelligence, and MCP.


  Projexion''s developer surface includes authentication, documentation, pricing, signup flow, support, FAQ, and 23 more developer resources.'
plans:
- name: Projexion Plans Pricing
  plan_count: 10
  slug: projexion-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Projexion Rate Limits
  slug: projexion-io-rate-limits
scopes:
- name: Projexion Scopes
  scope_count: 2
  slug: projexion-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.83
      facet: regulatory
      mean: 15.1
      score: 40.6
      weight: 0.15
    base: 31.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Projexion Authentication
  slug: projexion-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Projexion Domain Security
  slug: projexion-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Projexion Trust Center
  slug: projexion-io-trust-center
  summary_line: SOC 2
slug: projexion-io
tags:
- Company
- Construction
- Analytics
- Business Intelligence
- MCP
- Dashboards
- KPIs
- Procore
website: https://projexion.io/
---
