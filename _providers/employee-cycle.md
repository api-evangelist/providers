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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://employeecycle.com/
- group: company
  title: ''
  type: Blog
  url: https://www.employeecycle.com/blog/
- group: start
  title: ''
  type: Login
  url: https://app.employeecycle.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.employeecycle.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.employeecycle.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.employeecycle.com/privacy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.employeecycle.com/features/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.employeecycle.com/features/security/
- group: auth
  href: https://artifacts.apis.io/employee-cycle/security/employee-cycle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/employee-cycle-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/employee-cycle/security/employee-cycle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/employee-cycle-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/employee-cycle/terms/employee-cycle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/employee-cycle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/employee-cycle/privacy/employee-cycle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/employee-cycle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/employee-cycle/compliance/employee-cycle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/employee-cycle-compliance.yml
- group: other
  href: https://artifacts.apis.io/employee-cycle/eligibility/employee-cycle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/employee-cycle-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/employee-cycle/data-license/employee-cycle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/employee-cycle-data-license.yml
created: '2026-07-17'
description: Employee Cycle is an HR analytics and reporting platform that bills itself as "the first Employee Data Platform." It connects a company's HRIS, ATS, payroll, performance, and engagement systems into one place and turns that data into automated, real-time dashboards and reports covering headcount, turnover, tenure, DEI, and other people metrics. The no-code dashboard and report builder lets non-technical HR teams run multi-dimensional workforce analysis without manual spreadsheets, with a claimed one-day implementation. Employee Cycle integrates with 20+ HR systems (ADP, BambooHR, Greenhouse, Lattice, Rippling, UKG, and more) and is aimed at enterprise HR teams, typically at organizations with 500+ employees. The company is SOC 2 compliant (audited by Sensiba San Filippo, monitored by Drata), GDPR and CCPA aligned, and built on the NIST Cybersecurity Framework. It is backed by the Techstars accelerator and venture funding. Employee Cycle offers pre-built data integrations rather
  than a public developer REST API; this profile tracks the company's identity and security posture in the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/employee-cycle.png
layout: provider
modified: '2026-07-19'
name: Employee Cycle
nav: Providers
network: true
overview: 'Employee Cycle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, People Analytics, HR Analytics, and Workforce Analytics.


  Employee Cycle''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.86
      facet: regulatory
      mean: 18.8
      score: 13.1
      weight: 0.15
    base: 17.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/employee-cycle/employee-cycle-2026-07-25T213254.png
security:
- kind: domain-security
  name: Employee Cycle Domain Security
  slug: employee-cycle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Employee Cycle Trust Center
  slug: employee-cycle-trust-center
  summary_line: SOC 2, GDPR, CCPA
slug: employee-cycle
tags:
- Company
- Human Resources
- People Analytics
- HR Analytics
- Workforce Analytics
- Employee Data
- Reporting
- Dashboards
- Software-as-a-Service
website: https://employeecycle.com/
---
