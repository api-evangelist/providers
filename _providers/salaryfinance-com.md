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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/salaryfinance-com/hosts/salaryfinance-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/salaryfinance-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/salaryfinance-com/vendors/salaryfinance-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/salaryfinance-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.salaryfinance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.salaryfinance.com/
- group: auth
  href: https://artifacts.apis.io/salaryfinance-com/security/salaryfinance-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salaryfinance-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://salaryfinance.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://salaryfinance.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: SalaryFinance provides an employee benefit platform that helps staff improve their financial health by enabling them to pay off debt faster without cost to the employer. The service offers payroll‑linked financing options, financial education resources, and tools to manage personal finances, aiming to reduce financial stress and increase employee wellbeing.
layout: provider
modified: '2026-12-14'
name: SalaryFinance
nav: Providers
network: true
overview: 'SalaryFinance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Employee Benefits, Payroll, Financial Wellbeing, and Software-as-a-Service.


  SalaryFinance''s developer surface includes documentation and 5 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 18.8
      score: 7.4
      weight: 0.15
    base: 7.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SalaryFinance Domain Security
  slug: salaryfinance-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: salaryfinance-com
tags:
- Finance
- Employee Benefits
- Payroll
- Financial Wellbeing
- Software-as-a-Service
website: https://salaryfinance.com
---
