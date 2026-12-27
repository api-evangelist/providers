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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: find-ref's Claude connector (MCP) exposes the service's Korean accounting / tax / legal / labor reference search to MCP clients. The endpoint is a Streamable-HTTP MCP server at https://api.find-ref.co
  name: find-ref MCP
  slug: find-ref-mcp
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/find-ref-com/rate-limits/find-ref-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/find-ref-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/find-ref-com/plans/find-ref-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/find-ref-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/find-ref-com/changelog/find-ref-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/find-ref-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/find-ref-com/conventions/find-ref-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/find-ref-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/find-ref-com/authentication/find-ref-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/find-ref-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/find-ref-com/scopes/find-ref-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/find-ref-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/find-ref-com/lifecycle/find-ref-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/find-ref-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/find-ref-com/lifecycle/find-ref-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/find-ref-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/find-ref-com/well-known/find-ref-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/find-ref-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/find-ref-com/hosts/find-ref-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/find-ref-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/find-ref-com/vendors/find-ref-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/find-ref-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/find-ref-com/security/find-ref-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/find-ref-com-domain-security.yml
- group: agent
  title: ''
  type: MCPServer
  url: https://api.find-ref.com/mcp
- group: company
  title: ''
  type: Website
  url: https://find-ref.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://find-ref.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://find-ref.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://find-ref.com/privacy/
coverage:
  checked: '2026-11-07'
  detail: find-ref ships only an MCP endpoint at api.find-ref.com/mcp; tools/list and the live tool schemas require an OAuth 2.0 authorization_code + PKCE flow (client_secret_basic / none, scopes findref.read + offline_access) and no public OpenAPI / AsyncAPI / GraphQL contract is published on find-ref.com or api.find-ref.com.
  evidence:
  - status: 401
    url: https://api.find-ref.com/mcp
  - status: 200
    url: https://api.find-ref.com/.well-known/oauth-authorization-server
  - status: 404
    url: https://api.find-ref.com/openapi.json
  - status: 404
    url: https://find-ref.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-07'
description: find-ref is a Korean-language reference-search service for accounting, tax, legal and labor practitioners, built by CPA Lee Chul (공인회계사 이철). Users describe a fact pattern with amounts and the service returns an AI-written answer grounded in statutes (법인세법 등), enforcement decrees, accounting standards (K-IFRS), court judgments and tax-tribunal rulings, with every citation linking back to the original text. The product is offered both as a web chat at find-ref.com and as a Claude connector (MCP) at api.find-ref.com/mcp, so answers can be requested from inside Claude using the same corpus.
image: https://find-ref.com/og/find-ref.png
layout: provider
mcp_servers:
- description: ''
  name: find-ref MCP Server
  slug: mcp
modified: '2026-11-07'
name: find-ref
nav: Providers
network: true
overview: 'find-ref is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Tax, Legal Research, Labor Law, and AI Assistant.


  find-ref''s developer surface includes changelog, authentication, pricing, and 14 more developer resources.'
plans:
- name: find-ref Plans Pricing
  plan_count: 3
  slug: find-ref-com-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 3
  name: find-ref Rate Limits
  slug: find-ref-com-rate-limits
scopes:
- name: find-ref Scopes
  scope_count: 2
  slug: find-ref-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 17.9
      score: 23.3
      weight: 0.15
    base: 25.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.68
  coverage:
    artifact_dirs: 15
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 26.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: find-ref Authentication
  slug: find-ref-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: find-ref Domain Security
  slug: find-ref-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: find-ref-com
tags:
- Accounting
- Tax
- Legal Research
- Labor Law
- AI Assistant
- MCP
- South Korea
- Reference Search
website: https://find-ref.com/
---
