---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/eazipay-inc/well-known/eazipay-inc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eazipay-inc-well-known.yml
- group: other
  href: https://artifacts.apis.io/eazipay-inc/hosts/eazipay-inc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eazipay-inc-hosts.yml
- group: other
  href: https://artifacts.apis.io/eazipay-inc/vendors/eazipay-inc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eazipay-inc-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.myeazipay.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.myeazipay.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.myeazipay.com/
- group: auth
  href: https://artifacts.apis.io/eazipay-inc/security/eazipay-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eazipay-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myeazipay.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://myeazipay.com
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Eazipay Inc. provides payroll, HR, tax and compliance services for Nigerian businesses, offering automated PAYE filing, pension remittance, and payroll processing through a web platform. The company’s website presents detailed product pages, a blog, and resources such as calculators and certifications, highlighting its role in simplifying workforce financial management and regulatory compliance.
layout: provider
modified: '2026-12-15'
name: Eazipay Inc.
nav: Providers
network: true
overview: 'Eazipay Inc. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payroll, Human Resources, Tax Compliance, Business Loans, and Salary Advance.


  Eazipay Inc.''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.47
      facet: regulatory
      mean: 18.8
      score: 15.7
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 7.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Eazipay Inc. Domain Security
  slug: eazipay-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eazipay-inc
tags:
- Payroll
- Human Resources
- Tax Compliance
- Business Loans
- Salary Advance
- Employee Verification
website: https://myeazipay.com
---
