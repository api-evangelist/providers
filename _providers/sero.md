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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server for the Sero customer implementation platform, advertised through Sero''s own OAuth protected-resource metadata on app.sero.so. Access requires an OAuth 2.0 bearer '
  name: Sero MCP Server
  slug: sero-mcp-server
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/sero/authentication/sero-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sero-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sero/scopes/sero-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sero-scopes.yml
- group: auth
  href: https://artifacts.apis.io/sero/security/sero-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sero-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/sero/well-known/sero-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sero-well-known.yml
- group: other
  href: https://artifacts.apis.io/sero/hosts/sero-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sero-hosts.yml
- group: build
  href: https://artifacts.apis.io/sero/integrations/sero-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sero-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sero/vendors/sero-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sero-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sero/security/sero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sero-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sero.so
- group: start
  title: ''
  type: Login
  url: https://app.sero.so/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sero.so/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sero.so/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sero-so
- group: company
  title: ''
  type: Twitter
  url: https://x.com/sero_dot_so
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sero-so/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sero.so/privacy-policy
created: '2026-12-23'
description: Sero is an intelligent customer implementation platform for onboarding, implementation and professional services teams. It turns CRM requirements into adaptive implementation templates, gives customers a portal for next steps, and uses AI agents for risk escalation, customer follow-up, CSAT, staffing, capacity forecasting and calendar-based time entry. Sero is operated by Taktile Technologies Inc. (doing business as Sero) and is backed by Y Combinator. It publishes no public developer REST API or API documentation; its app advertises an OAuth-protected remote MCP server.
image: https://www.sero.so/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.sero.so requiring OAuth.
  name: Sero MCP server
  slug: sero-mcp-server
modified: '2026-12-23'
name: Sero
nav: Providers
network: true
overview: 'Sero is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Customer Onboarding, Implementation, Professional Services, and Project Management.


  Sero''s developer surface includes authentication and 15 more developer resources.'
plans:
- name: Sero Plans Pricing
  plan_count: 0
  slug: sero-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Sero Rate Limits
  slug: sero-rate-limits
scopes:
- name: Sero Scopes
  scope_count: 4
  slug: sero-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    base: 16.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.88
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sero Authentication
  slug: sero-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sero Domain Security
  slug: sero-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Sero Trust Center
  slug: sero-trust-center
  summary_line: trust center published
slug: sero
tags:
- Company
- Customer Onboarding
- Implementation
- Professional Services
- Project Management
- Artificial Intelligence
- Customer Success
website: https://www.sero.so
---
