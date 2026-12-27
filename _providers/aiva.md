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
  type: Blog
  url: https://www.aiva.ai/blog/
- group: auth
  href: https://artifacts.apis.io/aiva/security/aiva-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiva-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiva.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aiva.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.aiva.ai/contact
- group: operate
  title: ''
  type: Community
  url: https://discordapp.com/invite/ypDnFXN
created: '2026-07-17'
description: AIVA (Artificial Intelligence Virtual Artist) is an AI music generation platform that composes original music across more than 250 styles in seconds. Musicians, content creators, and studios generate tracks from prompts or from uploaded audio and MIDI influences, build custom style models, edit the resulting compositions, and export to MP3, MIDI, and WAV. Paid plans add higher download limits, longer tracks, social monetization rights, and full copyright ownership. AIVA is a consumer- and creator-facing product; as of this enrichment pass it publishes no public developer API, SDKs, or /.well-known discovery documents.
image: https://www.aiva.ai/assets/img/full-logo.png
layout: provider
modified: '2026-10-06'
name: Aiva
nav: Providers
network: true
overview: 'Aiva is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music, Music Generation, and Generative AI.


  Aiva''s developer surface includes engineering blog, pricing, support, and 3 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 4.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.22
      facet: regulatory
      mean: 17.9
      score: 3.1
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.0
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aiva/aiva-2026-07-25T195455.png
security:
- kind: domain-security
  name: Aiva Domain Security
  slug: aiva-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: aiva
tags:
- Company
- Artificial Intelligence
- Music
- Music Generation
- Generative AI
- Audio
- MIDI
- Creative Tools
- Media
website: https://aiva.ai/
---
