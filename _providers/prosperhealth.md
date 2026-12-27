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
  url: https://www.prosperhealth.io/
- group: company
  title: ''
  type: Blog
  url: https://www.prosperhealth.io/blog
- group: operate
  title: ''
  type: Support
  url: mailto:help@prosperhealth.io
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.prosperhealth.io/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prosperhealth.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prosperhealth.io/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.prosperhealth.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/prosperhealth
- group: auth
  href: https://artifacts.apis.io/prosperhealth/security/prosperhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prosperhealth-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/prosperhealth/terms/prosperhealth-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prosperhealth-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prosperhealth/privacy/prosperhealth-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prosperhealth-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prosperhealth/eligibility/prosperhealth-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prosperhealth-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prosperhealth/ai-preferences/prosperhealth-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prosperhealth-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/prosperhealth/data-license/prosperhealth-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/prosperhealth-data-license.yml
created: '2026-07-17'
description: Prosper Health is a telehealth provider focused exclusively on autistic and neurodivergent adults, offering virtual autism diagnostic assessments and ongoing affirming, strength-based therapy delivered by licensed psychologists and therapists who specialize in adult autism. Its adult-validated, telehealth-native assessment (an alternative to the child-oriented ADOS) runs entirely online across two psychologist sessions plus a feedback session, with results reported within roughly two weeks. Prosper Health accepts major insurers (Aetna, BCBS, Cigna, Oscar, Oxford, United) across 20-plus US states. It is a direct-to-consumer clinical care company with no public developer API surface; this profile tracks its web, security, and identity properties for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prosperhealth.png
layout: provider
modified: '2026-07-20'
name: Prosper Health
nav: Providers
network: true
overview: 'Prosper Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Mental Health, and Autism.


  Prosper Health''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.44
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
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 15.4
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
screenshot: https://apis.io/screenshots/prosperhealth/prosperhealth-2026-09-02T152217.png
security:
- kind: domain-security
  name: Prosper Health Domain Security
  slug: prosperhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prosperhealth
tags:
- Company
- Healthcare
- Telehealth
- Mental Health
- Autism
- Neurodiversity
- Diagnostics
- Therapy
website: https://www.prosperhealth.io/
---
