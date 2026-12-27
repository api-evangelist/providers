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
    consent_identity: signal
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
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote Model Context Protocol server operated by Sava Trust Company and advertised in its OAuth protected-resource metadata. It is protected by OAuth 2.0 (authorization code with PKCE, dynamic client '
  name: Sava Trust Company MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/sava-trust-company/authentication/sava-trust-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sava-trust-company-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sava-trust-company/scopes/sava-trust-company-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sava-trust-company-scopes.yml
- group: design
  href: https://artifacts.apis.io/sava-trust-company/conformance/sava-trust-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sava-trust-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sava-trust-company/mcp/sava-trust-company-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sava-trust-company-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sava-trust-company/llms/sava-trust-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sava-trust-company-llms.txt
- group: agent
  href: https://artifacts.apis.io/sava-trust-company/well-known/sava-trust-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sava-trust-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/sava-trust-company/hosts/sava-trust-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sava-trust-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/sava-trust-company/vendors/sava-trust-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sava-trust-company-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.savatrustcompany.com/
- group: auth
  href: https://artifacts.apis.io/sava-trust-company/security/sava-trust-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sava-trust-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.savatrustcompany.com
- group: company
  title: ''
  type: Blog
  url: https://savatrustcompany.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://savatrustcompany.com/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://savatrustcompany.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://savatrustcompany.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.savatrustcompany.com/login
- group: operate
  title: ''
  type: Contact
  url: https://savatrustcompany.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/savatrust/
- group: other
  title: ''
  type: X
  url: https://x.com/savatrust
created: '2026-12-23'
description: Sava Trust Company is a Nevada-chartered trust company, supervised by the Nevada Financial Institutions Division, that acts as trustee and directed trustee for startup founders, early employees and fund investors, and for the attorneys, advisors and accountants who serve them. It administers QSBS stacking, dynasty, SLAT, IDGT, CRUT and purpose trusts for a flat annual fee per trust, holds assets with independent custodians, and gives families and their advisers a shared platform showing each administration step. Backed by Y Combinator.
image: http://localhost:7900/og
layout: provider
mcp_servers:
- description: Remote MCP server at api.savatrustcompany.com requiring OAuth.
  name: Sava Trust Company MCP server
  slug: sava-trust-company-mcp-server
modified: '2026-12-23'
name: Sava Trust Company
nav: Providers
network: true
overview: 'Sava Trust Company is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trust, Fiduciary Services, Estate Planning, and Wealth Management.


  Sava Trust Company''s developer surface includes authentication, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Sava Trust Company Plans Pricing
  plan_count: 0
  slug: sava-trust-company-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Sava Trust Company Rate Limits
  slug: sava-trust-company-rate-limits
scopes:
- name: Sava Trust Company Scopes
  scope_count: 1
  slug: sava-trust-company-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.15
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.7
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sava Trust Company Authentication
  slug: sava-trust-company-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sava Trust Company Domain Security
  slug: sava-trust-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sava-trust-company
tags:
- Company
- Trust
- Fiduciary Services
- Estate Planning
- Wealth Management
- Financial Services
- QSBS
website: https://www.savatrustcompany.com
---
