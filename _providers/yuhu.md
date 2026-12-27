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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API (v1) for integration partners to synchronize property-management data with Yuhu: companies, sites/projects, buildings, unit types, units, site staff, roles and permissions, leases, tenants, s'
  name: Yuhu Partners API
  slug: yuhu-partners-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://yuhu.io
- group: auth
  href: https://artifacts.apis.io/yuhu/security/yuhu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yuhu-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.yuhu.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.yuhu.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.yuhu.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.yuhu.io/login
- group: start
  title: ''
  type: Login
  url: https://app.yuhu.io/login
- group: commercial
  title: ''
  type: Pricing
  url: https://happy.co/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.happy.co/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.happy.co/hc/en-us/articles/24882424053396-Terms-of-Service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yuhu.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://happy.co/explore/resources
- group: auth
  title: ''
  type: Compliance
  url: https://happy.co/press/happyco-announces-soc-2-type-ii-security-certification
- group: auth
  href: https://artifacts.apis.io/yuhu/authentication/yuhu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/yuhu-authentication.yml
- group: operate
  href: https://artifacts.apis.io/yuhu/rate-limits/yuhu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/yuhu-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/yuhu/conventions/yuhu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/yuhu-conventions.yml
- group: design
  href: https://artifacts.apis.io/yuhu/conventions/yuhu-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/yuhu-conventions.yml
- group: design
  href: https://artifacts.apis.io/yuhu/lifecycle/yuhu-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/yuhu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/yuhu/conformance/yuhu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yuhu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/yuhu/well-known/yuhu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yuhu-well-known.yml
- group: agent
  href: https://artifacts.apis.io/yuhu/mcp/yuhu-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/yuhu-mcp.yml
- group: design
  href: https://artifacts.apis.io/yuhu/data-model/yuhu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/yuhu-data-model.yml
- group: agent
  href: https://artifacts.apis.io/yuhu/llms/yuhu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yuhu-llms.txt
- group: commercial
  href: https://artifacts.apis.io/yuhu/terms/yuhu-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/yuhu-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/yuhu/eligibility/yuhu-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/yuhu-eligibility.yml
created: '2026-07-17'
description: Yuhu is a cloud-based rental lifecycle management platform for multifamily and single-family property managers, covering leasing, prospects and applications, tenants and leases, buildings and units, service requests, notices, amenities, showings, rentable items, and rent payments (EFT/ACH pre-authorized debit). Founded in Toronto in 2015 and acquired by HappyCo in November 2022, Yuhu is now part of HappyCo's Happy Property suite. Yuhu exposes a REST Partners API (v1) at api.yuhu.io that lets integration partners and PMS systems synchronize companies, sites, buildings, unit types, units, leases, tenants, service requests, notices, and payments using OAuth 2.0 client-credentials bearer tokens, upsert-style writes, synchronous and asynchronous batch endpoints, and per-resource hourly rate limits.
image: https://cdn.prod.website-files.com/6414ce4dcbfbc386d105ceb9/64784cb7f5cd8d6fe9023736_HappCo-logo-Navy.svg
layout: provider
modified: '2026-09-16'
name: Yuhu
nav: Providers
network: true
overview: 'Yuhu is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Property Management, PropTech, Real Estate, and Multifamily.


  Yuhu''s developer surface includes documentation, API reference, signup flow, pricing, support, engineering blog, authentication, and 18 more developer resources.'
random_paper: 19
rate_limits:
- limit_count: 5
  name: Yuhu Rate Limits
  slug: yuhu-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 19.5
      score: 18.0
      weight: 0.15
    base: 28.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.8
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 28.6
  previous_composite: 27.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/yuhu/yuhu-2026-09-02T171359.png
security:
- kind: authentication
  name: Yuhu Authentication
  slug: yuhu-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Yuhu Domain Security
  slug: yuhu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: yuhu
tags:
- Company
- Property Management
- PropTech
- Real Estate
- Multifamily
- Rentals
- Leasing
- Payments
- Partners API
website: https://yuhu.io
---
