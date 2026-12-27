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
  type: BlogRSS
  url: https://blog.pandai.org/feed/
- group: company
  title: ''
  type: Website
  url: https://pandai.org
- group: start
  title: ''
  type: SignUp
  url: https://app.pandai.org/app/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.pandai.org/app/sign-in
- group: company
  title: ''
  type: Blog
  url: https://blog.pandai.org/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://my.pandai.org/about/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://my.pandai.org/about/privacy-policy
- group: auth
  href: https://artifacts.apis.io/pandai/security/pandai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandai-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/pandai/terms/pandai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pandai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pandai/privacy/pandai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pandai-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/pandai/ai-preferences/pandai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pandai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pandai/data-license/pandai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pandai-data-license.yml
created: '2026-07-17'
description: Pandai is a Malaysian education technology company founded in 2020 that operates a digital learning platform for primary and secondary school students. The app aligns to Malaysia's national curriculum (DSKP) across KSSR Years 1-6 and KSSM Forms 1-5, including SPM exam preparation, and helps learners improve their grades through interactive quizzes, tests, exams, topical practice, notes, flashcards, videos, and live tutoring. Features include personalized assessments, an AI-powered revision assistant (Ask Pbot), gamified learning with battles, leaderboards and rewards, and performance tracking via scorecards and report cards. Pandai is a consumer-facing learning app and does not publish a public developer API surface; this profile was surfaced as a 500 Global portfolio company and enriched by the API Evangelist pipeline.
image: https://framerusercontent.com/assets/qWZuusChNvOZ56NSpucpbbpuVM.jpeg
layout: provider
modified: '2026-10-06'
name: Pandai
nav: Providers
network: true
overview: 'Pandai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, E-Learning, and Students.


  Pandai''s developer surface includes signup flow, engineering blog, and 10 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.48
      facet: regulatory
      mean: 18.4
      score: 8.5
      weight: 0.15
    base: 13.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.88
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 11.9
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
screenshot: https://apis.io/screenshots/pandai/pandai-2026-08-07T191329.png
security:
- kind: domain-security
  name: Pandai Domain Security
  slug: pandai-domain-security
  summary_line: TLSv1.3
slug: pandai
tags:
- Company
- Education
- EdTech
- E-Learning
- Students
- Malaysia
- Assessment
website: https://pandai.org
---
