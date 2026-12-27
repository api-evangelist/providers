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
  href: https://artifacts.apis.io/imperfect/security/imperfect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imperfect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imperfect.co
- group: company
  title: ''
  type: Blog
  url: https://imperfect.co/blog
- group: start
  title: ''
  type: SignUp
  url: https://imperfect.co/app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imperfect.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imperfect.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:privacy@imperfect.co
- group: commercial
  href: https://artifacts.apis.io/imperfect/terms/imperfect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imperfect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imperfect/privacy/imperfect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imperfect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imperfect/eligibility/imperfect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imperfect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imperfect/ai-preferences/imperfect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imperfect-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/imperfect/data-license/imperfect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imperfect-data-license.yml
created: '2026-07-17'
description: Imperfect (Imperfect Wellness, Inc.) is a San Francisco-based, Y Combinator-backed (Spring 2026) consumer startup building an adaptive AI training coach for endurance athletes across cycling, trail running, swimming, and other sports. The mobile app connects to a user's wearables and health apps to generate real-time training, recovery, and nutrition recommendations that adapt to how the athlete's body is actually responding day to day, rather than following a static plan written weeks in advance. Founded by Matin Tamizi (previously built and sold two fintech companies and authored a widely used open-source Garmin library used by Stanford Health). Imperfect ships as a consumer mobile application (Google Play) and publishes no public developer API, SDK, or developer portal at this time.
image: https://imperfect.co/icon
layout: provider
modified: '2026-07-19'
name: Imperfect
nav: Providers
network: true
overview: 'Imperfect is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Fitness, Wellness, and Sports.


  Imperfect''s developer surface includes engineering blog, signup flow, support, and 9 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.02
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imperfect/imperfect-2026-07-25T222153.png
security:
- kind: domain-security
  name: Imperfect Domain Security
  slug: imperfect-domain-security
  summary_line: TLSv1.3 · DMARC
slug: imperfect
tags:
- Company
- Health
- Fitness
- Wellness
- Sports
- Artificial Intelligence
- Coaching
- Wearables
- Consumer App
- Y Combinator
website: https://imperfect.co
---
