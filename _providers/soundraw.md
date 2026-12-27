---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: B2B HTTP API for generating royalty-free AI music at scale, supporting per-end-user music creation with style, mood, genre, length, and instrument customization. Generated tracks are cleared for perpe
  name: SOUNDRAW API
  slug: music-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/soundraw/plans/soundraw-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundraw-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/soundraw/rate-limits/soundraw-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soundraw-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soundraw/finops/soundraw-finops.yml
  title: ''
  type: FinOps
  url: finops/soundraw-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://soundraw.io/press
- group: auth
  href: https://artifacts.apis.io/soundraw/security/soundraw-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundraw-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soundraw.io/
- group: other
  title: ''
  type: ProductPage
  url: https://soundraw.io/api
- group: start
  title: ''
  type: FreeTrial
  url: https://soundraw.io/generate_music
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundraw.io/terms_of_use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundraw.io/privacy_policy
- group: operate
  title: ''
  type: Contact
  url: https://soundraw.io/contact
created: '2026-05-23'
description: SOUNDRAW is an AI music generation platform that produces royalty-free, copyright-cleared music customized by genre, mood, theme, length, and instrumentation. Beyond the soundraw.io consumer product, SOUNDRAW offers a B2B API for embedding music generation into video platforms, games, social tools, and ad tech, with Canva, Filmora, and Captions Mirage cited as integration partners.
finops:
- has_sources: false
  method: generated
  name: SOUNDRAW Finops
  primary_unit: ''
  service_category: API
  slug: soundraw-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundraw.png
integrations:
- description: SOUNDRAW music generation embedded within the Canva creative suite.
  name: Canva
- description: AI music generation inside the Wondershare Filmora video editor.
  name: Filmora
- description: AI music for Captions' Mirage AI video tooling.
  name: Captions Mirage
layout: provider
modified: '2026-10-06'
name: SOUNDRAW
nav: Providers
network: true
overview: 'SOUNDRAW is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Music, Generative, Royalty-Free, B2B, and Music Generation.


  SOUNDRAW''s developer surface includes engineering blog and 10 more developer resources.'
plans:
- name: SOUNDRAW Plans Pricing
  plan_count: 1
  slug: soundraw-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 2
  name: SOUNDRAW Rate Limits
  slug: soundraw-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 17.9
      score: 2.8
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 8.7
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soundraw/soundraw-2026-06-20T194220.png
security:
- kind: domain-security
  name: SOUNDRAW Domain Security
  slug: soundraw-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soundraw
tags:
- AI Music
- Generative
- Royalty-Free
- B2B
- Music Generation
- Customization
- Video
- Games
website: https://soundraw.io/
---
