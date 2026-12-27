---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for the Customer Portal
  name: Customer Portal API
  slug: customer-portal-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/bmgmoney/conformance/bmgmoney-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bmgmoney-conformance.yml
- group: other
  href: https://artifacts.apis.io/bmgmoney/hosts/bmgmoney-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bmgmoney-hosts.yml
- group: other
  href: https://artifacts.apis.io/bmgmoney/vendors/bmgmoney-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bmgmoney-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.bmgmoney.com/pages/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bmgmoney.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/bmgmoney/authentication/bmgmoney-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bmgmoney-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bmgmoney/security/bmgmoney-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bmgmoney-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bmgmoney.com
created: '2026-12-10'
description: BMG Money provides affordable loans and financial wellness solutions aimed at employees and retirees, helping them manage unexpected expenses and improve financial health. The platform offers flexible repayment options, transparent terms, and tools for budgeting and financial education, positioning itself as a supportive partner for personal finance stability.
image: https://bmgmoney.com/assets/img/logo.svg
layout: provider
modified: '2026-12-10'
name: Bmgmoney
nav: Providers
network: true
overview: 'Bmgmoney is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Loans, Employee Benefits, Financial Wellness, and Retirement.


  Bmgmoney''s developer surface includes signup flow, authentication, and 6 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 13.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Bmgmoney Authentication
  slug: bmgmoney-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bmgmoney Domain Security
  slug: bmgmoney-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bmgmoney
tags:
- Finance
- Loans
- Employee Benefits
- Financial Wellness
- Retirement
website: https://bmgmoney.com
---
