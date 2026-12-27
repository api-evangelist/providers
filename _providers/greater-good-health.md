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
  href: https://artifacts.apis.io/greater-good-health/security/greater-good-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greater-good-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/greater-good-health/conformance/greater-good-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/greater-good-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/greater-good-health/conformance/greater-good-health-conformance.yml
  title: ''
  type: Compliance
  url: conformance/greater-good-health-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://greatergoodhealth.com/
- group: company
  title: ''
  type: About
  url: https://greatergoodhealth.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://greatergoodhealth.com/about-us/news/
- group: operate
  title: ''
  type: Support
  url: https://greatergoodhealth.com/patients/get-care/
- group: operate
  title: ''
  type: FAQ
  url: https://greatergoodhealth.com/patients/resources/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://greatergoodhealth.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://greatergoodhealth.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://greatergoodhealth.com/talent/join-our-team/job-openings/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/greater-good-health/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@Greater-Good-Health
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/GreaterGoodHealth/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/greatergoodhealth/
- group: commercial
  href: https://artifacts.apis.io/greater-good-health/terms/greater-good-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/greater-good-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/greater-good-health/privacy/greater-good-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/greater-good-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/greater-good-health/eligibility/greater-good-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/greater-good-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/greater-good-health/ai-preferences/greater-good-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/greater-good-health-ai-preferences.yml
coverage:
  checked: '2026-08-22'
  detail: Greater Good Health is a nurse-practitioner-led senior primary care clinic operator, not a software vendor - its WordPress marketing site has no /developers, /api or docs section at all, and every contract-discovery probe (openapi.json, swagger.json, api-docs, llms.txt) resolves to the same 64,289-byte "Content Not Found" catch-all page.
  evidence:
  - status: 200
    url: https://greatergoodhealth.com/openapi.json
  - status: 200
    url: https://greatergoodhealth.com/developers
  - status: 403
    url: https://greatergoodhealth.com/.well-known/agent-card.json
  - status: 404
    url: https://api.github.com/orgs/greatergoodhealth
  reason: not-a-software-company
  state: none
created: '2026-08-22'
description: 'Greater Good Health is a Manhattan Beach, California value-based senior healthcare organization founded in 2021 that delivers preventive, whole-person primary care to older adults through a nurse-practitioner-led model. It operates its own senior primary care clinics and an integrated clinical services platform — risk adjustment and annual wellness visits, transitions of care, high-risk and chronic condition management, and behavioral health — delivered on behalf of health plans, medical groups, ACOs and other risk-bearing organizations. Alongside care delivery it runs a nurse practitioner community, the Greater Good Institute education portal, and clinical technology and analytics tooling for its employed NPs. It is a care delivery organization rather than a software vendor: it publishes no public developer program, API, SDK or machine-readable API contract of any kind.'
image: https://greatergoodhealth.com/wp-content/uploads/2023/06/cropped-ggh-logo-270x270.png
layout: provider
modified: '2026-08-22'
name: Greater Good Health
nav: Providers
network: true
overview: 'Greater Good Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Primary Care, Senior Care, and Value-Based Care.


  Greater Good Health''s developer surface includes engineering blog, support, FAQ, YouTube channel, and 15 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greater-good-health/greater-good-health-2026-09-02T145627.png
security:
- kind: domain-security
  name: Greater Good Health Domain Security
  slug: greater-good-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greater-good-health
tags:
- Company
- Healthcare
- Primary Care
- Senior Care
- Value-Based Care
- Medicare
- Nurse Practitioners
- Clinics
- Population Health
- Health Services
website: https://greatergoodhealth.com/
---
