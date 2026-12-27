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
  href: https://artifacts.apis.io/dawn/security/dawn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dawn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dawn.health/
- group: company
  title: ''
  type: Blog
  url: https://dawn.health/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://dawn.health/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dawn.health/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dawn.health/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://dawn.health/faq
- group: commercial
  href: https://artifacts.apis.io/dawn/terms/dawn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dawn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dawn/privacy/dawn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dawn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dawn/eligibility/dawn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dawn-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dawn/ai-preferences/dawn-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dawn-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dawn/data-license/dawn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dawn-data-license.yml
created: '2026-07-17'
description: Dawn (Sleepedy, Inc. dba Dawn) is a digital-health company offering a clinician-guided Cognitive Behavioral Therapy for Insomnia (CBT-I) program delivered through a mobile app. The service pairs users with licensed sleep coaches and therapists for weekly video sessions and between-session chat, daily 5-7 minute sleep lessons, live sleep-performance insights, and weekly progress reports, with the goal of treating primary and chronic insomnia and reducing reliance on sleep medication. Dawn is in-network with major U.S. insurers (Aetna, Anthem, Cigna, United Healthcare, Blue Cross Blue Shield) and offers an employer/enterprise workplace-wellness program. Backed by Kindred Ventures. Dawn publishes a consumer app and marketing site but no public developer API, SDKs, or OpenAPI at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dawn.png
layout: provider
modified: '2026-07-18'
name: Dawn
nav: Providers
network: true
overview: 'Dawn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Healthcare, Sleep, and Insomnia.


  Dawn''s developer surface includes engineering blog, pricing, support, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.79
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/dawn/dawn-2026-07-25T211435.png
security:
- kind: domain-security
  name: Dawn Domain Security
  slug: dawn-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dawn
tags:
- Company
- Digital Health
- Healthcare
- Sleep
- Insomnia
- CBT-I
- Telehealth
- Mental Health
- Consumer Health
website: https://dawn.health/
---
