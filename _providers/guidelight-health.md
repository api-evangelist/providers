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
  href: https://artifacts.apis.io/guidelight-health/security/guidelight-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guidelight-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guidelighthealth.com
- group: company
  title: ''
  type: About
  url: https://guidelighthealth.com/about/
- group: company
  title: ''
  type: Blog
  url: https://guidelighthealth.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://guidelighthealth.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://guidelighthealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://guidelighthealth.com/terms-of-use/
- group: start
  title: ''
  type: Login
  url: https://guidelighthealth.kipuworks.com/portal/sign_in
- group: commercial
  href: https://artifacts.apis.io/guidelight-health/terms/guidelight-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/guidelight-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/guidelight-health/privacy/guidelight-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/guidelight-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/guidelight-health/eligibility/guidelight-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/guidelight-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/guidelight-health/ai-preferences/guidelight-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/guidelight-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/guidelight-health/data-license/guidelight-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/guidelight-health-data-license.yml
created: '2026-07-17'
description: Guidelight Health is a mental healthcare provider delivering evidence-based day treatment programs — Partial Hospitalization Programs (PHPs) and Intensive Outpatient Programs (IOPs) — for people managing anxiety, depression, trauma, PTSD, and personality disorders. Care combines group therapy, individual psychotherapy, and medication management, offered in-person and virtually across Colorado, California, Massachusetts, North Carolina, and Washington. Backed by GV (Google Ventures), the company operates a patient-facing clinical service rather than a public developer API; its client portal runs on the third-party Kipu (kipuworks.com) EHR platform, so there is no first-party API, SDK, or developer surface to catalog at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/guidelight-health.png
layout: provider
modified: '2026-07-19'
name: Guidelight Health
nav: Providers
network: true
overview: 'Guidelight Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Health, Mental Health, and Behavioral Health.


  Guidelight Health''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 10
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
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guidelight-health/guidelight-health-2026-07-25T220422.png
security:
- kind: domain-security
  name: Guidelight Health Domain Security
  slug: guidelight-health-domain-security
  summary_line: TLSv1.3 · DMARC
slug: guidelight-health
tags:
- Company
- Life Sciences
- Health
- Mental Health
- Behavioral Health
- Healthcare
- Telehealth
website: https://guidelighthealth.com
---
