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
- group: company
  title: ''
  type: Website
  url: https://rezilienthealth.com/
- group: company
  title: ''
  type: About
  url: https://rezilienthealth.com/company/about-us
- group: company
  title: ''
  type: Blog
  url: https://rezilienthealth.com/for-patients/blog
- group: operate
  title: ''
  type: Support
  url: https://rezilienthealth.com/for-patients/contact-member-support
- group: start
  title: ''
  type: Login
  url: https://app.rezilienthealth.com/auth/signin
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rezilienthealth.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rezilienthealth.com/legal/platform-tos
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rezilienthealth
- group: auth
  href: https://artifacts.apis.io/rezilient-health/security/rezilient-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezilient-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/rezilient-health/terms/rezilient-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rezilient-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rezilient-health/privacy/rezilient-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rezilient-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rezilient-health/eligibility/rezilient-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rezilient-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rezilient-health/ai-preferences/rezilient-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rezilient-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rezilient-health/data-license/rezilient-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rezilient-health-data-license.yml
created: '2026-07-17'
description: Rezilient Health is an employer-sponsored primary and specialty care provider that combines physical CloudClinics with telehealth to deliver unlimited, zero-cost care to employees on behalf of employers, health plans, health systems, and brokers. Its hybrid CloudClinic model pairs on-site medical staff with remote physicians and connected diagnostic equipment so members can access in-person and virtual visits, with the goal of lowering total healthcare spend and improving clinical outcomes. Rezilient offers patient-facing web and mobile apps for scheduling and care, but publishes no public developer portal, API, SDK, or documentation surface. This profile was surfaced as a Techstars portfolio company and enriched by the API Evangelist pipeline; the honest result is that Rezilient operates a consumer/enterprise healthcare service rather than a developer platform.
image: https://cdn.prod.website-files.com/67b67cfa5a4be7178ec745a8/67e079e9346261a59c2be2c4_OG_patient%20LP.png
layout: provider
modified: '2026-07-21'
name: Rezilient Health
nav: Providers
network: true
overview: 'Rezilient Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Digital Health, Primary Care, and Telehealth.


  Rezilient Health''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rezilient-health/rezilient-health-2026-09-02T153742.png
security:
- kind: domain-security
  name: Rezilient Health Domain Security
  slug: rezilient-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rezilient-health
tags:
- Company
- Healthcare
- Digital Health
- Primary Care
- Telehealth
- Employer Benefits
- Hybrid Care
website: https://rezilienthealth.com/
---
