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
  url: https://elcoach.me
- group: commercial
  title: ''
  type: Pricing
  url: https://elcoach.me/pricing
- group: start
  title: ''
  type: SignUp
  url: https://elcoach.me/signup
- group: start
  title: ''
  type: Login
  url: https://elcoach.me/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://elcoach.me/privacy
- group: other
  title: ''
  type: GooglePlay
  url: https://play.google.com/store/apps/details?id=com.elcoach.me
- group: other
  title: ''
  type: AppStore
  url: https://apps.apple.com/us/app/elcoach-workout-meal-plans/id1431776088
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/ElCoachfit/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/elcoach-tech
- group: auth
  href: https://artifacts.apis.io/elcoach/security/elcoach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elcoach-domain-security.yml
- group: other
  href: https://artifacts.apis.io/elcoach/privacy/elcoach-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/elcoach-privacy-policy.yml
created: '2026-07-17'
description: ElCoach (الكوتش) is a Cairo, Egypt based fitness and nutrition technology company serving the Middle East and North Africa. Its bilingual Arabic/English mobile app delivers personalized workout routines and healthy meal plans tailored to each user, combining certified trainers and nutritionists with AI-driven personalization. The product is a consumer subscription app distributed on iOS and Android with in-app payments; it does not publish a public developer API program. ElCoach is backed by 500 Global (500 Startups), Endure Capital, Wise Capital, and the Misk 500 MENA and Google accelerators, and was added to the API Evangelist network as a 500 Global portfolio company.
image: https://elcoach.me/fav.png
layout: provider
modified: '2026-07-19'
name: ElCoach
nav: Providers
network: true
overview: 'ElCoach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Nutrition, Health and Wellness, and Mobile App.


  ElCoach''s developer surface includes pricing, signup flow, and 9 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.24
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elcoach/elcoach-2026-07-25T213051.png
security:
- kind: domain-security
  name: ElCoach Domain Security
  slug: elcoach-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elcoach
tags:
- Company
- Fitness
- Nutrition
- Health and Wellness
- Mobile App
- Personal Training
- MENA
- Consumer
website: https://elcoach.me
---
