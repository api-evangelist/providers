---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/udio/security/udio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/udio-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/udiomusic
- group: company
  title: ''
  type: Website
  url: https://www.udio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.udio.com/blog
- group: commercial
  href: https://artifacts.apis.io/udio/plans/udio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/udio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/udio/rate-limits/udio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/udio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/udio/finops/udio-finops.yml
  title: ''
  type: FinOps
  url: finops/udio-finops.yml
created: '2026-05-08'
description: Udio is an AI music generation platform creating songs with vocals, instrumentation, and remixing capabilities. As of May 2026 Udio does NOT publish a public developer API. Production integrations are limited to consumer web/app surfaces; programmatic access is not supported.
finops:
- has_sources: true
  method: generated
  name: Udio Finops
  primary_unit: ''
  service_category: AI
  slug: udio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/udio.png
layout: provider
modified: '2026-05-08'
name: Udio
nav: Providers
network: true
overview: 'Udio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Music Generation, Audio, Generative, and Songs.


  Udio''s developer surface includes engineering blog and 6 more developer resources.'
plans:
- name: Udio Plans Pricing
  plan_count: 1
  slug: udio-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: Udio Rate Limits
  slug: udio-rate-limits
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 6.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 31.0
    catalog_earned_first_party: 0.0
    catalog_gap: 84.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 4.1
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
screenshot: https://apis.io/screenshots/udio/udio-2026-10-11T193058.png
security:
- kind: domain-security
  name: Udio Domain Security
  slug: udio-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: udio
tags:
- Artificial Intelligence
- Music Generation
- Audio
- Generative
- Songs
- Music
website: https://www.udio.com/
---
