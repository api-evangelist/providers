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
  url: https://www.nollahealth.com
- group: company
  title: ''
  type: Blog
  url: https://www.nollahealth.com/blog
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nollahealth.com/knowledge
- group: operate
  title: ''
  type: Support
  url: https://www.nollahealth.com/faq
- group: start
  title: ''
  type: Login
  url: https://www.nollahealth.com/profile
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nollahealth.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nollahealth.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.nollahealth.com
- group: auth
  href: https://artifacts.apis.io/nolla-health/security/nolla-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nolla-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/nolla-health/conformance/nolla-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nolla-health-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/nolla-health/terms/nolla-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nolla-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nolla-health/privacy/nolla-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nolla-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nolla-health/eligibility/nolla-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nolla-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nolla-health/ai-preferences/nolla-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nolla-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nolla-health/data-license/nolla-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nolla-health-data-license.yml
created: '2026-07-17'
description: 'Nolla Health is a Norway-born, AI-powered telehealth and dermatology company that entered the U.S. market with a $4.5M seed round led by General Catalyst and set up its headquarters in New York City. After treating more than 50,000 patients in Europe and becoming one of Norway''s top-five medical apps, Nolla launched an AI-guided skin and acne care platform across 40+ U.S. states. The service pairs proprietary AI symptom assessment with clinician-in-the-loop oversight: patients complete a guided chat, a licensed U.S. medical provider reviews and approves every diagnosis and prescription, and topical medications are shipped directly to the patient. Nolla operates as a consumer-facing product (per-consultation and a monthly subscription) rather than an API provider, and publicly states HIPAA and GDPR compliance.'
image: https://www.nollahealth.com/og-image.jpg
layout: provider
modified: '2026-07-20'
name: Nolla Health
nav: Providers
network: true
overview: 'Nolla Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Telehealth, and Dermatology.


  Nolla Health''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 18.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 18.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/nolla-health/nolla-health-2026-08-07T185438.png
security:
- kind: domain-security
  name: Nolla Health Domain Security
  slug: nolla-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nolla-health
tags:
- Company
- Health
- Healthcare
- Telehealth
- Dermatology
- Digital Health
- Artificial Intelligence
- Consumer Health
website: https://www.nollahealth.com
---
