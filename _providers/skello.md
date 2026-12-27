---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
- group: company
  title: ''
  type: Blog
  url: https://www.skello.io/en/blog
- group: company
  title: ''
  type: Website
  url: https://www.skello.io/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.skello.io/fr/
- group: operate
  title: ''
  type: Support
  url: https://www.skello.io/en/customer-support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skello.io/en/landing/general-terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skello.io/en/landing/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.skello.io/en/landing/faq-securite
- group: auth
  href: https://artifacts.apis.io/skello/security/skello-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skello-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/skello/terms/skello-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skello-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skello/privacy/skello-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skello-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skello/eligibility/skello-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skello-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skello/ai-preferences/skello-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skello-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skello/data-license/skello-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skello-data-license.yml
created: '2026-07-17'
description: Skello is a European (French) workforce management SaaS for shift-based businesses in retail, hospitality, restaurants, and health. It provides employee scheduling and shift planning, time and attendance tracking, absence and leave management, labor-cost and legal-compliance controls, team communication, and payroll preparation exports. Skello is a Partech portfolio company. As of this enrichment pass Skello publishes no public developer API, developer portal, API reference, OpenAPI, or status page; integrations are delivered through its own partner program rather than a documented public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skello.png
layout: provider
modified: '2026-10-06'
name: Skello
nav: Providers
network: true
overview: 'Skello is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Applicative Saas, Workforce Management, Employee Scheduling, and Time and Attendance.


  Skello''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 18.8
      score: 15.2
      weight: 0.15
    base: 14.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skello/skello-2026-09-02T155713.png
security:
- kind: domain-security
  name: Skello Domain Security
  slug: skello-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skello
tags:
- Company
- Applicative Saas
- Workforce Management
- Employee Scheduling
- Time and Attendance
- Human Resources
- Shift Planning
- Payroll
- Scheduling
website: https://www.skello.io/en/
---
