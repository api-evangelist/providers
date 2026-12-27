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
- group: auth
  href: https://artifacts.apis.io/openroll/security/openroll-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openroll-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://openroll.com
- group: company
  title: ''
  type: Blog
  url: https://openroll.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.openroll.com/login
- group: operate
  title: ''
  type: Support
  url: mailto:support@openroll.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://openroll.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://openroll.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/openroll
- group: agent
  href: https://artifacts.apis.io/openroll/llms/openroll-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openroll-llms.txt
- group: design
  href: https://artifacts.apis.io/openroll/conformance/openroll-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openroll-conformance.yml
- group: auth
  href: https://artifacts.apis.io/openroll/conformance/openroll-conformance.yml
  title: ''
  type: Compliance
  url: conformance/openroll-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/openroll/terms/openroll-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/openroll-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/openroll/privacy/openroll-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/openroll-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/openroll/eligibility/openroll-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/openroll-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/openroll/ai-preferences/openroll-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/openroll-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/openroll/data-license/openroll-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/openroll-data-license.yml
created: '2026-07-17'
description: Openroll is an AI-native operating system for compensation, built for People and Finance teams. It connects to existing HRIS, ATS, ERP, and finance systems, runs fully auditable analyses, and turns repeated workflows into agentic operations - covering compensation reviews, salary bands, headcount planning, pay-strategy monitoring, and actuals-versus-budget variance. Founded in 2024 and backed by Y Combinator, Openroll operates from San Francisco and Stockholm, is SOC 2 Type I and Type II certified and GDPR compliant, and never uses customer data to train its AI models.
image: https://openroll.com/openroll-logo.png
layout: provider
modified: '2026-07-20'
name: Openroll
nav: Providers
network: true
overview: 'Openroll is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compensation, Human Resources, Finance, and Payroll.


  Openroll''s developer surface includes engineering blog, support, and 14 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 18.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 18.8
      score: 17.6
      weight: 0.15
    base: 18.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.72
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/openroll/openroll-2026-08-07T190636.png
security:
- kind: domain-security
  name: Openroll Domain Security
  slug: openroll-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openroll
tags:
- Company
- Compensation
- Human Resources
- Finance
- Payroll
- Artificial Intelligence
- Workforce Planning
- Software-as-a-Service
website: https://openroll.com
---
