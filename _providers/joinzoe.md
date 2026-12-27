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
  url: https://zoe.com/
- group: company
  title: ''
  type: Blog
  url: https://zoe.com/learn
- group: operate
  title: ''
  type: Support
  url: https://zoe.com/en-gb/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zoe.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zoe.com/en-gb/terms
- group: start
  title: ''
  type: SignUp
  url: https://zoe.com/en-gb/buymembership
- group: auth
  href: https://artifacts.apis.io/joinzoe/security/joinzoe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/joinzoe-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/joinzoe/well-known/joinzoe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/joinzoe-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/joinzoe/terms/joinzoe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/joinzoe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/joinzoe/privacy/joinzoe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/joinzoe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/joinzoe/eligibility/joinzoe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/joinzoe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/joinzoe/ai-preferences/joinzoe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/joinzoe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/joinzoe/data-license/joinzoe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/joinzoe-data-license.yml
created: '2026-07-17'
description: ZOE (joinzoe.com, canonically zoe.com) is a personalized nutrition and health science company founded on data from one of the largest nutrition research studies in the world. Its membership program pairs at-home testing (gut health, blood sugar, and blood fat responses) with an AI-powered app that scores meals, tracks personal food responses, and delivers science-backed dietary guidance. ZOE also sells consumer products including the Daily30+ whole-food supplement and Gut Health products, and publishes the ZOE Science & Nutrition podcast. The company operates as a direct-to-consumer health brand rather than an API provider, and is tracked here as a Balderton Capital portfolio company; it currently exposes no public developer platform, API, or developer portal.
image: https://zoe.com/favicon.ico
layout: provider
modified: '2026-07-19'
name: ZOE
nav: Providers
network: true
overview: 'ZOE is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Nutrition, Wellness, and Personalized Nutrition.


  ZOE''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.95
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
    operational_transparency: 0.0
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/joinzoe/joinzoe-2026-07-25T223226.png
security:
- kind: domain-security
  name: ZOE Domain Security
  slug: joinzoe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: joinzoe
tags:
- Company
- Health
- Nutrition
- Wellness
- Personalized Nutrition
- Consumer Health
- Gut Health
- Direct to Consumer
website: https://zoe.com/
---
