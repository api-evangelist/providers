---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/salarybook/plans/salarybook-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/salarybook-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/salarybook/hosts/salarybook-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/salarybook-hosts.yml
- group: other
  href: https://artifacts.apis.io/salarybook/vendors/salarybook-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/salarybook-vendors.yml
- group: auth
  href: https://artifacts.apis.io/salarybook/security/salarybook-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salarybook-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.salarybook.co.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.salarybook.co.in/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.salarybook.co.in/blog
coverage:
  checked: '2026-12-23'
  detail: www.salarybook.co.in is a Vercel-hosted React SPA marketing payroll/attendance software whose rendered pages name no API, docs or developer portal (only "Custom API Integrations (Tally)" as an Enterprise plan feature), and /docs renders the app's "404 Page Not Found" shell.
  evidence:
  - status: 200
    url: https://www.salarybook.co.in/
  - status: 200
    url: https://www.salarybook.co.in/pricing
  - status: 200
    url: https://www.salarybook.co.in/docs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: SalaryBook provides payroll, attendance, and statutory compliance software for Indian small and medium businesses. The platform automates salary calculations, PF/ESI/TDS deductions, and generates payslips, while offering geo‑fenced selfie punch‑in, biometric integration, and employee self‑service features. It serves teams of 10 to 500+ employees and is used by over 5,000 Indian companies.
layout: provider
modified: '2026-12-23'
name: SalaryBook
nav: Providers
network: true
overview: 'SalaryBook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payroll, Attendance, HR Software, Statutory Compliance, and Small Business.


  SalaryBook''s developer surface includes pricing, engineering blog, and 5 more developer resources.'
plans:
- name: SalaryBook Plans Pricing
  plan_count: 3
  slug: salarybook-plans-pricing
random_paper: 39
score:
  band: minimal
  composite: 9.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.4
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SalaryBook Domain Security
  slug: salarybook-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salarybook
tags:
- Payroll
- Attendance
- HR Software
- Statutory Compliance
- Small Business
website: https://www.salarybook.co.in/
---
