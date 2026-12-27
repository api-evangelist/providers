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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/trayd/security/trayd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trayd-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buildtrayd.com/
- group: company
  title: ''
  type: Blog
  url: https://www.buildtrayd.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buildtrayd.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buildtrayd.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/trayd/terms/trayd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/trayd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/trayd/privacy/trayd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/trayd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/trayd/eligibility/trayd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/trayd-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/trayd/ai-preferences/trayd-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/trayd-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/trayd/data-license/trayd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/trayd-data-license.yml
created: '2026-07-17'
description: Trayd is a construction payroll, HR, and compliance platform built for commercial trade contractors and subcontractors. It automates certified and prevailing-wage payroll, union and multi-state compliance reporting, field and labor tracking, crew scheduling and dispatch, HR onboarding and benefits, and offers same-day pay, moving tens of millions of payroll dollars each week. Founded in 2022 (Y Combinator S23) and backed by Bloomberg Beta, Trayd operates a private SaaS and mobile application with no public developer API, documentation, or integration surface published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trayd.png
layout: provider
modified: '2026-07-21'
name: Trayd
nav: Providers
network: true
overview: 'Trayd is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Payroll, Human Resources, and Compliance.


  Trayd''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 18.8
      score: 11.9
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/trayd/trayd-2026-09-02T164155.png
security:
- kind: domain-security
  name: Trayd Domain Security
  slug: trayd-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: trayd
tags:
- Company
- Construction
- Payroll
- Human Resources
- Compliance
- Fintech
- Workforce Management
website: https://www.buildtrayd.com/
---
