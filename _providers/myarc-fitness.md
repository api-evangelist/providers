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
- group: auth
  href: https://artifacts.apis.io/myarc-fitness/security/myarc-fitness-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myarc-fitness-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myarc.io/
- group: company
  title: Creator platform site
  type: Website
  url: https://myarc.fitness/
- group: start
  title: Apply as a creator
  type: SignUp
  url: https://myarc.fitness/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myarc.io/terms
- group: operate
  title: Support email
  type: Support
  url: mailto:support@myarc.io
- group: auth
  href: https://artifacts.apis.io/myarc-fitness/security/myarc-fitness-domain-security.yml
  title: Domain security probe
  type: DomainSecurity
  url: security/myarc-fitness-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/myarc-fitness/terms/myarc-fitness-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/myarc-fitness-terms-of-service.yml
created: '2026-07-17'
description: MyARC (operated by Vert Analytics Limited) is an all-in-one platform that lets fitness creators and coaches scale their business without writing code. Coaches use MyARC to launch a branded mobile app, automate AI-personalized workout and meal plans for thousands of members at once, run challenges and 1-on-1 coaching, build community, and earn recurring subscription revenue. The consumer-facing MyARC Fitness app ships on iOS and Android with progress tracking and accountability features. As of this profile MyARC exposes no public developer API, SDKs, or documentation surface — it is a creator-facing SaaS and mobile product, not an API provider. Offices in London, New York, Melbourne, and India.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/myarc-fitness.png
layout: provider
modified: '2026-07-20'
name: MyARC Fitness
nav: Providers
network: true
overview: 'MyARC Fitness is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fitness, Health and Wellness, Creator Economy, and Coaching.


  MyARC Fitness'' developer surface includes signup flow, support, and 6 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 10.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.48
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/myarc-fitness/myarc-fitness-2026-08-07T184516.png
security:
- kind: domain-security
  name: MyARC Fitness Domain Security
  slug: myarc-fitness-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: myarc-fitness
tags:
- Company
- Fitness
- Health and Wellness
- Creator Economy
- Coaching
- Mobile App
- Software-as-a-Service
website: https://myarc.io/
---
