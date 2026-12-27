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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/netease-cloud-music/well-known/netease-cloud-music-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/netease-cloud-music-well-known.yml
- group: other
  href: https://artifacts.apis.io/netease-cloud-music/hosts/netease-cloud-music-hosts.yml
  title: ''
  type: Hosts
  url: hosts/netease-cloud-music-hosts.yml
- group: operate
  title: ''
  type: Support
  url: http://help.mail.163.com/service.html
- group: start
  title: ''
  type: Login
  url: https://music.163.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.163.com/
- group: auth
  href: https://artifacts.apis.io/netease-cloud-music/security/netease-cloud-music-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netease-cloud-music-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://music.163.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.music.163.com/st/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.music.163.com/st/developer/document
- group: commercial
  title: ''
  type: TermsOfService
  url: https://st.music.163.com/official-terms/service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://st.music.163.com/official-terms/privacy
- group: commercial
  title: ''
  type: ChildrenPrivacyPolicy
  url: https://st.music.163.com/official-terms/children
created: '2026-09-23'
description: NetEase Cloud Music (网易云音乐) is a leading Chinese music streaming service offering a vast library of songs, playlists, podcasts, and user‑generated content. Users can discover music, create personal playlists, follow artists, and access high‑quality audio via web and mobile apps. The platform provides APIs for searching tracks, retrieving album details, managing user libraries, and streaming content, serving both consumer and developer ecosystems.
image: http://p3.music.126.net/tBTNafgjNnTL1KlZMt7lVA==/18885211718935735.jpg
layout: provider
modified: '2026-09-23'
name: NetEase Cloud Music
nav: Providers
network: true
overview: 'NetEase Cloud Music is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Streaming, and Chinese.


  NetEase Cloud Music''s developer surface includes support, engineering blog, documentation, and 9 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 13.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netease-cloud-music/netease-cloud-music-2026-10-11T111517.png
security:
- kind: domain-security
  name: NetEase Cloud Music Domain Security
  slug: netease-cloud-music-domain-security
  summary_line: TLSv1.3 · DMARC
slug: netease-cloud-music
tags:
- Company
- Music
- Streaming
- Chinese
website: https://music.163.com/
---
