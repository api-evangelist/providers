---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: REST API for generating music and SFX clips with Stable Audio 2.5. Hosted on the Stability Developer Platform at https://api.stability.ai. Authentication via API key; credit-based billing.
  name: Stable Audio API
  slug: stable-audio
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/stability-audio/security/stability-audio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stability-audio-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Stability-AI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stability-ai
- group: company
  title: ''
  type: Website
  url: https://stability.ai/stable-audio
- group: docs
  title: ''
  type: Documentation
  url: https://platform.stability.ai/docs
- group: commercial
  href: https://artifacts.apis.io/stability-audio/plans/stability-audio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stability-audio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stability-audio/rate-limits/stability-audio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stability-audio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stability-audio/finops/stability-audio-finops.yml
  title: ''
  type: FinOps
  url: finops/stability-audio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://stability.ai/news-updates
created: '2026-05-08'
description: Stable Audio (by Stability AI) is a generative audio model for music and sound-effect generation. The Stability Developer Platform exposes Stable Audio 2.5 endpoints alongside image, video, and 3D generation. Pricing is credit-based at 1 credit = $0.01; Stable Audio 2.5 generations are reported at $0.20 per generation regardless of duration.
finops:
- has_sources: true
  method: generated
  name: Stability Audio Finops
  primary_unit: ''
  service_category: AI
  slug: stability-audio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stability-audio.png
layout: provider
modified: '2026-05-08'
name: Stability Audio
nav: Providers
network: true
overview: 'Stability Audio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Audio, Music Generation, SFX, and Stability.


  Stability Audio''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
plans:
- name: Stability Audio Plans Pricing
  plan_count: 3
  slug: stability-audio-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: Stability Audio Rate Limits
  slug: stability-audio-rate-limits
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 15.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 12.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stability-audio/stability-audio-2026-06-20T194441.png
security:
- kind: domain-security
  name: Stability Audio Domain Security
  slug: stability-audio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: stability-audio
tags:
- Artificial Intelligence
- Audio
- Music Generation
- SFX
- Stability
website: https://stability.ai/stable-audio
---
