---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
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
- description: 'Remote Model Context Protocol server advertised in Tandem''s /.well-known/oauth-protected-resource document. Its descriptor calls it "Tandem CRM data access via MCP": read-only SQL over Tandem data plu'
  name: Tandem Data MCP
  slug: tandem-data-mcp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/tandemspace-com/plans/tandemspace-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tandemspace-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/tandemspace-com/authentication/tandemspace-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tandemspace-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tandemspace-com/scopes/tandemspace-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tandemspace-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/tandemspace-com/conformance/tandemspace-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tandemspace-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tandemspace-com/llms/tandemspace-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tandemspace-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tandemspace-com/mcp/tandemspace-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/tandemspace-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tandemspace-com/well-known/tandemspace-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tandemspace-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tandemspace-com/hosts/tandemspace-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tandemspace-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tandemspace-com/vendors/tandemspace-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tandemspace-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tandemspace-com/security/tandemspace-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandemspace-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tandemspace.com/
- group: company
  title: ''
  type: Blog
  url: https://tandemspace.com/blog
- group: start
  title: ''
  type: Login
  url: https://tandemspace.com/login
- group: start
  title: ''
  type: SignUp
  url: https://tandemspace.com/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tandemspace.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tandemspace.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://tandemspace.com/faq
- group: company
  title: ''
  type: About
  url: https://tandemspace.com/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tandemspace
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://tandemspace.com/privacy-policy
created: '2026-12-23'
description: Tandem (Tandem Space, Inc., a Y Combinator company) is a licensed commercial real estate brokerage and office-leasing marketplace that helps startups and growing teams find, tour, negotiate and lease office space in San Francisco, New York City and Boston. It is free for tenants and paid by landlords when a lease is signed. Tandem publishes an llms.txt for AI agents and advertises an OAuth-protected Tandem Data MCP server through its own well-known protected-resource metadata; that server describes itself as CRM data access and appears to serve Tandem staff.
image: https://tandemspace.com/images/opengraph/general.jpg
layout: provider
mcp_servers:
- description: Tandem CRM data access via MCP
  name: Tandem Data MCP
  slug: tandem-data
modified: '2026-12-24'
name: Tandem
nav: Providers
network: true
overview: 'Tandem is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commercial Real Estate, Office Space, Leasing, and Real Estate Brokerage.


  Tandem''s developer surface includes authentication, engineering blog, signup flow, support, and 16 more developer resources.'
plans:
- name: Tandem Plans Pricing
  plan_count: 2
  slug: tandemspace-com-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Tandem Rate Limits
  slug: tandemspace-com-rate-limits
scopes:
- name: Tandem Scopes
  scope_count: 1
  slug: tandemspace-com-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.65
      facet: regulatory
      mean: 15.1
      score: 32.8
      weight: 0.15
    base: 22.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Tandem Authentication
  slug: tandemspace-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tandem Domain Security
  slug: tandemspace-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: tandemspace-com
tags:
- Company
- Commercial Real Estate
- Office Space
- Leasing
- Real Estate Brokerage
- Marketplace
- PropTech
- MCP
website: https://tandemspace.com/
---
