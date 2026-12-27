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
  url: https://fitonapp.com/
- group: operate
  title: ''
  type: Support
  url: https://help.fitonapp.com/
- group: company
  title: ''
  type: Blog
  url: https://fitonapp.com/posts/
- group: start
  title: ''
  type: SignUp
  url: https://app.fitonapp.com/goal2
- group: start
  title: ''
  type: Login
  url: https://app.fitonapp.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitonapp.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitonapp.com/privacy/
- group: auth
  href: https://artifacts.apis.io/fiton/security/fiton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fiton-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/fiton/llms/fiton-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fiton-llms.txt
- group: commercial
  href: https://artifacts.apis.io/fiton/terms/fiton-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fiton-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fiton/privacy/fiton-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fiton-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fiton/eligibility/fiton-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fiton-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/fiton/data-license/fiton-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fiton-data-license.yml
created: '2026-07-17'
description: FitOn is a consumer digital fitness and wellness platform offering free, on-demand workout classes (cardio, strength, yoga, Pilates, HIIT), guided meditation, personalized meal plans and nutrition tracking, recipes, and social challenges. FitOn serves 15 million+ members with celebrity and world-class trainers across mobile, web, and connected-TV apps (Apple TV, Roku, Chromecast, Fire TV). Its FitOn Health arm delivers an enterprise wellness benefit to employers, health plans, and brokers. FitOn is backed by Accel. As of this enrichment pass FitOn publishes no public developer API, developer portal, SDKs, or OpenAPI; consumer and B2B integration is handled through partnership programs rather than a self-serve API.
image: https://fitonapp.com/wp-content/uploads/cropped-App-icon_512-1.png
layout: provider
modified: '2026-07-19'
name: FitOn
nav: Providers
network: true
overview: 'FitOn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Fitness, Wellness, and Meditation.


  FitOn''s developer surface includes support, engineering blog, signup flow, and 10 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 12.4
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
screenshot: https://apis.io/screenshots/fiton/fiton-2026-07-25T214634.png
security:
- kind: domain-security
  name: FitOn Domain Security
  slug: fiton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fiton
tags:
- Company
- Healthcare
- Fitness
- Wellness
- Meditation
- Nutrition
- Consumer
- Mobile App
- Health and Fitness
website: https://fitonapp.com/
---
