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
- group: company
  title: ''
  type: Website
  url: https://superquickquestion.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superquickquestion.com/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superquickquestion.com/privacy
- group: auth
  href: https://artifacts.apis.io/superquickquestion/security/superquickquestion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superquickquestion-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/superquickquestion/terms/superquickquestion-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/superquickquestion-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/superquickquestion/privacy/superquickquestion-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/superquickquestion-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/superquickquestion/eligibility/superquickquestion-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/superquickquestion-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/superquickquestion/ai-preferences/superquickquestion-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/superquickquestion-ai-preferences.yml
created: '2026-07-17'
description: SuperQuickQuestion (SQQ) is a fan-engagement platform that hosts brief, 60-second one-on-one live video interactions between fans and celebrities, athletes, and musicians. It is web-based with no app download required, uses industry-standard encryption, and removes traditional event logistics (travel, hotels, agent back-and-forth) so talent only needs WiFi and a camera device while fans receive brand- or team-sponsored free access. Early clients include professional sports organizations such as the Washington Wizards, Cleveland Browns, Washington Mystics, Wrexham AFC, and talent like Ric Flair. No public API, developer portal, or SDK surface is currently published; this remains a consumer product profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/superquickquestion.png
layout: provider
modified: '2026-07-21'
name: SuperQuickQuestion
nav: Providers
network: true
overview: SuperQuickQuestion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Fan Engagement, Sports, and Entertainment.
random_paper: 28
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/superquickquestion/superquickquestion-2026-09-02T161252.png
security:
- kind: domain-security
  name: SuperQuickQuestion Domain Security
  slug: superquickquestion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: superquickquestion
tags:
- Company
- Video
- Fan Engagement
- Sports
- Entertainment
- Celebrity
- Marketing
- Video Calling
website: https://superquickquestion.com/
---
