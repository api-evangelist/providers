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
- group: other
  title: Spotify
  type: ParentCompany
  url: https://apis.io/providers/spotify/
- group: company
  title: ''
  type: Website
  url: https://soundbetter.com
- group: company
  title: ''
  type: About
  url: https://soundbetter.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundbetter.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://soundbetter.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://soundbetter.com/faq
- group: auth
  href: https://artifacts.apis.io/soundbetter/security/soundbetter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundbetter-domain-security.yml
- group: other
  href: https://artifacts.apis.io/soundbetter/privacy/soundbetter-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/soundbetter-privacy-policy.yml
created: '2026-07-17'
description: SoundBetter is an online marketplace that connects musicians and artists with professional audio talent for hire — mixing and mastering engineers, music producers, singers, songwriters, beat makers, and studio session musicians. Clients post jobs or browse curated professional profiles, audition portfolio tracks, and hire and pay through the platform, which handles escrow, milestones, and delivery. The company also operates a storefront (my.soundbetter.com) and a plugins shop (shop.soundbetter.com / Imagine Plugins). SoundBetter was acquired by Spotify in 2019. As of this enrichment pass, SoundBetter publishes a consumer/creator web marketplace but exposes no public developer API, OpenAPI specification, SDKs, or /.well-known discovery surface; this profile therefore captures company identity and a live domain-security probe rather than API artifacts.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/soundbetter.png
layout: provider
modified: '2026-07-21'
name: SoundBetter
nav: Providers
network: true
overview: 'SoundBetter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Marketplace, Audio, and Music Production.


  SoundBetter''s developer surface includes support, FAQ, and 6 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.11
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/soundbetter/soundbetter-2026-09-02T160244.png
security:
- kind: domain-security
  name: SoundBetter Domain Security
  slug: soundbetter-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: soundbetter
tags:
- Company
- Music
- Marketplace
- Audio
- Music Production
- Mixing and Mastering
- Creative Services
- Freelance
website: https://soundbetter.com
---
