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
  url: https://www.peak.net/
- group: operate
  title: ''
  type: Support
  url: https://peaklabs.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://medium.com/@peaklabs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.synapticlabs.uk/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.synapticlabs.uk/termsofservice
- group: auth
  href: https://artifacts.apis.io/peak/security/peak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peak-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/peak/terms/peak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/peak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/peak/privacy/peak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/peak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/peak/eligibility/peak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/peak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/peak/ai-preferences/peak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/peak-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/peak/data-license/peak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peak-data-license.yml
created: '2026-07-17'
description: Peak is a consumer brain-training mobile application operated by Synaptic Labs (formerly Peak Labs) that offers cognitive exercise games and personalized workouts spanning memory, attention, problem-solving, mental agility, language, and emotion. Its games and Advanced Training Programmes are developed with researchers from institutions including Cambridge, Yale, UCL, and King's College London. Peak Pro is a subscription that unlocks 40+ games, personalized workouts, performance analytics, and an AI Coach. Peak is a mobile-only consumer product distributed via the App Store and Google Play and does not currently publish a public API or developer platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peak.png
layout: provider
modified: '2026-07-20'
name: Peak
nav: Providers
network: true
overview: 'Peak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Brain Training, Cognitive Training, and Mobile App.


  Peak''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.12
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peak/peak-2026-08-07T191722.png
security:
- kind: domain-security
  name: Peak Domain Security
  slug: peak-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peak
tags:
- Company
- Consumer
- Brain Training
- Cognitive Training
- Mobile App
- Games
- Health and Fitness
- Education
website: https://www.peak.net/
---
