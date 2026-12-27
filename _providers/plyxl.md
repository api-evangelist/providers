---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint on the Plyxl app, protected by OAuth 2.0 (authorization code with PKCE, dynamic client registration, scopes read and change) as advertised in its protected-resou
  name: Plyxl MCP Server
  slug: plyxl-mcp
artifact_total: 8
common:
- group: other
  title: ''
  type: Subprocessors
  url: https://plyxl.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://plyxl.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://plyxl.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://plyxl.com/terms
- group: commercial
  href: https://artifacts.apis.io/plyxl/plans/plyxl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plyxl-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://plyxl.com/privacy
- group: auth
  href: https://artifacts.apis.io/plyxl/security/plyxl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/plyxl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/plyxl/authentication/plyxl-authentication.yml
  title: ''
  type: Authentication
  url: authentication/plyxl-authentication.yml
- group: auth
  href: https://artifacts.apis.io/plyxl/scopes/plyxl-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/plyxl-scopes.yml
- group: agent
  href: https://artifacts.apis.io/plyxl/llms/plyxl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plyxl-llms.txt
- group: agent
  href: https://artifacts.apis.io/plyxl/well-known/plyxl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plyxl-well-known.yml
- group: other
  href: https://artifacts.apis.io/plyxl/hosts/plyxl-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plyxl-hosts.yml
- group: build
  href: https://artifacts.apis.io/plyxl/integrations/plyxl-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/plyxl-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/plyxl/vendors/plyxl-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plyxl-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plyxl/security/plyxl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plyxl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plyxl.com/
- group: company
  title: ''
  type: Blog
  url: https://plyxl.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://plyxl.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plyxl.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plyxl.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.plyxl.com/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://app.plyxl.com/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plyxl
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/plyxl
created: '2026-12-23'
description: Plyxl is a Y Combinator backed company (Plyxl, Inc., a Delaware corporation) that builds custom AI-native ERPs for manufacturers such as machine shops, metal fabricators, tool and die shops, injection molders, food plants, electronics assemblers and aerospace suppliers. It connects to a company's existing ERP, email, calendar and spreadsheets, maps how the company runs, and builds one system covering quotes, jobs, scheduling, inventory, purchasing, shipping and invoicing at yourcompany.plyxl.com, with no implementation fee and one monthly price. Its app exposes an OAuth-protected Model Context Protocol endpoint; no public REST API or developer documentation is published.
image: https://plyxl.com/opengraph-image.png?v=5
layout: provider
mcp_servers:
- description: 'Plyxl''s app hosts serve an OAuth 2.0 protected-resource document naming https://oapp.plyxl.com/api/mcp as the protected resource (resource_name "Plyxl"), with an authorization server on the same host '
  name: Plyxl MCP server
  slug: plyxl-mcp-server
modified: '2026-12-23'
name: Plyxl
nav: Providers
network: true
overview: 'Plyxl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Manufacturing, Artificial Intelligence, and MCP.


  Plyxl''s developer surface includes authentication, engineering blog, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Plyxl Plans Pricing
  plan_count: 3
  slug: plyxl-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Plyxl Rate Limits
  slug: plyxl-rate-limits
scopes:
- name: Plyxl Scopes
  scope_count: 2
  slug: plyxl-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 24.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Plyxl Authentication
  slug: plyxl-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Plyxl Domain Security
  slug: plyxl-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Plyxl Vulnerability Disclosure
  slug: plyxl-vulnerability-disclosure
  summary_line: contact published
slug: plyxl
tags:
- Company
- ERP
- Manufacturing
- Artificial Intelligence
- MCP
- Inventory
- Scheduling
website: https://plyxl.com/
---
