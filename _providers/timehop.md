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
  href: https://artifacts.apis.io/timehop/security/timehop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timehop-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timehop.com/
- group: operate
  title: ''
  type: Support
  url: https://help.timehop.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.timehop.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timehop.com/terms
- group: other
  title: ''
  type: iOSApp
  url: https://apps.apple.com/us/app/timehop-memories-then-now/id569077959
- group: other
  title: ''
  type: AndroidApp
  url: https://play.google.com/store/apps/details?id=com.timehop
- group: commercial
  href: https://artifacts.apis.io/timehop/terms/timehop-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/timehop-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/timehop/privacy/timehop-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/timehop-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/timehop/eligibility/timehop-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/timehop-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/timehop/ai-preferences/timehop-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/timehop-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/timehop/data-license/timehop-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/timehop-data-license.yml
created: '2026-07-17'
description: Timehop is a consumer mobile application that resurfaces a person's past photos, videos, and social media posts as daily "memories," letting people celebrate what they were doing on this day one, five, or more years ago. It aggregates content from a user's camera roll and connected social accounts and presents it back on a nostalgic timeline. Timehop is made by Sincere Corporation, a family of consumer brands that also includes Punchbowl, Lovebird, and Memento. Timehop ships as iOS and Android apps and does not publish a public developer API, developer portal, or API documentation; this profile captures the company's public web presence for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/timehop.png
layout: provider
modified: '2026-07-21'
name: Timehop
nav: Providers
network: true
overview: 'Timehop is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Mobile, Memories, and Photos.


  Timehop''s developer surface includes support and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/timehop/timehop-2026-09-02T163753.png
security:
- kind: domain-security
  name: Timehop Domain Security
  slug: timehop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timehop
tags:
- Company
- Consumer
- Mobile
- Memories
- Photos
- Nostalgia
- Social
- iOS
- Android
website: https://timehop.com/
---
