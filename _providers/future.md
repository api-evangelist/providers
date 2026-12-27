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
  href: https://artifacts.apis.io/future/security/future-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/future-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.future.co
- group: company
  title: ''
  type: Blog
  url: https://www.future.co/blog
- group: operate
  title: ''
  type: Support
  url: https://faq.future.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.future.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.future.co/terms-and-conditions
- group: commercial
  href: https://artifacts.apis.io/future/terms/future-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/future-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/future/privacy/future-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/future-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/future/eligibility/future-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/future-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/future/ai-preferences/future-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/future-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/future/data-license/future-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/future-data-license.yml
created: '2026-07-17'
description: Future (Future Research, Inc., future.co) is a consumer fitness technology company that delivers custom, one-on-one personal training through a mobile app. Members are paired with a dedicated certified coach who builds an individualized workout program, provides real-time messaging and accountability check-ins, and adapts the plan over time. The product includes an exercise library with form-guidance videos, flexible scheduling, and Apple Watch integration for workout tracking. Future is a direct-to-consumer subscription service (first month $50, then $199/month with a 30-day money-back guarantee) and does not currently publish a public API, developer portal, or OpenAPI. It is tracked in the API Evangelist network as a Kleiner Perkins portfolio company.
image: https://future.co/images/seo/future-pro-opengraph-image.jpg
layout: provider
modified: '2026-07-19'
name: Future
nav: Providers
network: true
overview: 'Future is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fitness, Health, and Personal Training.


  Future''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 12.1
      score: 0.9
      weight: 0.15
    base: 8.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/future/future-2026-07-25T215330.png
security:
- kind: domain-security
  name: Future Domain Security
  slug: future-domain-security
  summary_line: TLSv1.3 · DMARC
slug: future
tags:
- Company
- Consumer
- Fitness
- Health
- Personal Training
- Coaching
- Wellness
- Mobile App
website: https://www.future.co
---
