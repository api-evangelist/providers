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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.ubeya.com
- group: company
  title: ''
  type: Blog
  url: https://www.ubeya.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ubeya.com/pricing-ubeya
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ubeya.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ubeya.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://learn.ubeya.com/en/
- group: start
  title: ''
  type: Login
  url: https://auth.ubeya.com/login
- group: build
  title: ''
  type: Integrations
  url: https://www.ubeya.com/company/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://www.ubeya.com/status
- group: design
  href: https://artifacts.apis.io/ubeya/lifecycle/ubeya-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ubeya-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/ubeya/changelog/ubeya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ubeya-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ubeya/llms/ubeya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ubeya-llms.txt
- group: build
  href: https://artifacts.apis.io/ubeya/packages/ubeya-packages.yml
  title: ''
  type: Packages
  url: packages/ubeya-packages.yml
- group: design
  href: https://artifacts.apis.io/ubeya/conformance/ubeya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ubeya-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ubeya.com/trust-center
- group: auth
  href: https://artifacts.apis.io/ubeya/security/ubeya-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ubeya-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ubeya/security/ubeya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubeya-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ubeya/terms/ubeya-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubeya-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubeya/privacy/ubeya-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubeya-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ubeya/compliance/ubeya-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ubeya-compliance.yml
- group: other
  href: https://artifacts.apis.io/ubeya/eligibility/ubeya-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ubeya-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ubeya/ai-preferences/ubeya-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ubeya-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ubeya/data-license/ubeya-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubeya-data-license.yml
created: '2026-07-17'
description: Ubeya is an AI-powered workforce management platform for businesses that rely on hourly and temporary workers, including staffing agencies, stadiums, events, hospitality, catering, healthcare, and retail operations. The platform covers scheduling, time and attendance, communication, payroll, compliance, reporting, CRM, vendor management, and a worker app, and integrates with ATS, CRM, payroll, and billing systems as well as Zapier and a customer-facing OpenAPI for programmatic data access.
image: https://cdn.prod.website-files.com/60b36baccb708922434ca8b3/60b36baccb70896b1a4ca9ac_Ubeya%20Webclip.png
layout: provider
modified: '2026-07-21'
name: Ubeya
nav: Providers
network: true
overview: 'Ubeya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Management, Staffing, Scheduling, and Time and Attendance.


  Ubeya''s developer surface includes engineering blog, pricing, support, changelog, and 19 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 18.8
      score: 20.0
      weight: 0.15
    base: 26.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 28.6
  previous_composite: 26.6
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
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ubeya/ubeya-2026-09-02T164713.png
security:
- kind: domain-security
  name: Ubeya Domain Security
  slug: ubeya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ubeya Trust Center
  slug: ubeya-trust-center
  summary_line: ISO 27001, GDPR
slug: ubeya
tags:
- Company
- Workforce Management
- Staffing
- Scheduling
- Time and Attendance
- Payroll
- Event
- Hospitality
- Human Resources
website: https://www.ubeya.com
---
