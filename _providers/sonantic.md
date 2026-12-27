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
  href: https://artifacts.apis.io/sonantic/security/sonantic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonantic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sonantic.io
- group: company
  title: ''
  type: AcquirerWebsite
  url: https://www.spotify.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://newsroom.spotify.com/2022-06-13/spotify-to-acquire-sonantic-an-ai-voice-platform/
- group: company
  title: ''
  type: Press
  url: https://www.pymnts.com/acquisitions/2022/spotify-to-acquire-ai-text-to-voice-platform-sonantic/
- group: company
  title: ''
  type: Press
  url: https://www.subscriptioninsider.com/topics/mergers-and-acquisitions/spotify-acquires-ai-voice-platform-sonantic
- group: other
  title: ''
  type: PostAcquisitionProduct
  url: https://newsroom.spotify.com/2023-02-22/spotify-debuts-a-new-ai-dj-right-in-your-pocket/
- group: other
  title: ''
  type: PatentAnalysis
  url: https://www.greyb.com/blog/how-spotifys-e93m-sonantic-deal-strengthened-its-ai-voice-ip-portfolio/
- group: other
  title: ''
  type: CaseStudyValKilmer
  url: https://www.youtube.com/watch?v=Ye_tIyt5RC8
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sonantic
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/sonantic
created: '2026-05-23'
description: 'Sonantic was a London-based AI voice company that built hyper-realistic, emotionally expressive text-to-speech models for entertainment, gaming, and film. The company is best known for recreating Val Kilmer''s voice for Top Gun: Maverick after he lost his speaking voice to throat cancer. Spotify acquired Sonantic in June 2022 for a reported 93 million euros, and the underlying TTS technology has since been folded into Spotify products, most visibly the Spotify AI DJ feature launched in 2023. As of 2026, Sonantic no longer operates as a standalone product or public API. This apis.yml entry exists as a historical and archival record of the company, its technology, and its acquisition.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sonantic.png
layout: provider
modified: '2026-05-23'
name: Sonantic
nav: Providers
network: true
overview: Sonantic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Voice, Text-to-Speech, Emotive AI, Acquired, and Spotify.
random_paper: 23
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 17.9
      score: 2.8
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.74
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 2.7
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
screenshot: https://apis.io/screenshots/sonantic/sonantic-2026-06-20T194156.png
security:
- kind: domain-security
  name: Sonantic Domain Security
  slug: sonantic-domain-security
  summary_line: DMARC
slug: sonantic
tags:
- Voice
- Text-to-Speech
- Emotive AI
- Acquired
- Spotify
- Audio
- Entertainment
- Historical
website: https://www.sonantic.io
---
