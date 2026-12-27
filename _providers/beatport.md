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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/beatport/security/beatport-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/beatport-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beatport/well-known/beatport-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beatport-security.txt
- group: auth
  href: https://artifacts.apis.io/beatport/well-known/beatport-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beatport-api-security.txt
- group: auth
  href: https://artifacts.apis.io/beatport/well-known/beatport-account-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beatport-account-security.txt
- group: agent
  href: https://artifacts.apis.io/beatport/well-known/beatport-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beatport-well-known.yml
- group: other
  href: https://artifacts.apis.io/beatport/hosts/beatport-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beatport-hosts.yml
- group: other
  href: https://artifacts.apis.io/beatport/vendors/beatport-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beatport-vendors.yml
- group: build
  href: https://artifacts.apis.io/beatport/packages/beatport-packages.yml
  title: ''
  type: SDKs
  url: packages/beatport-packages.yml
- group: build
  href: https://artifacts.apis.io/beatport/packages/beatport-packages.yml
  title: ''
  type: Packages
  url: packages/beatport-packages.yml
- group: auth
  href: https://artifacts.apis.io/beatport/security/beatport-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beatport-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beatport/security/beatport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beatport-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beatport.com
- group: company
  title: ''
  type: About
  url: https://about.beatport.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.beatport.com/v4/docs/
- group: start
  title: ''
  type: PartnerPortal
  url: https://partnerportal.beatport.com/hc/en-us
- group: auth
  title: ''
  type: Authentication
  url: https://account.beatport.com
- group: other
  title: ''
  type: Streaming
  url: https://www.beatport.com/streaming
- group: other
  title: ''
  type: LINK
  url: https://www.beatport.com/link
- group: other
  title: ''
  type: Beatsource
  url: https://www.beatsource.com
- group: other
  title: ''
  type: DJCITY
  url: https://www.djcity.com
- group: other
  title: ''
  type: BeatportAmp
  url: https://www.beatportamp.com
- group: build
  title: ''
  type: PluginBoutique
  url: https://www.pluginboutique.com
- group: other
  title: ''
  type: Loopcloud
  url: https://www.loopcloud.com
- group: other
  title: ''
  type: LabelRadar
  url: https://www.labelradar.com
- group: other
  title: ''
  type: BeatportLive
  url: https://live.beatport.com
- group: start
  title: ''
  type: Beatportal
  url: https://www.beatportal.com
- group: other
  title: ''
  type: InternationalMusicSummit
  url: https://www.internationalmusicsummit.com
- group: operate
  title: ''
  type: Help
  url: https://support.beatport.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.beatport.com/pricing
- group: company
  title: ''
  type: Careers
  url: https://about.beatport.com/careers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/beatport
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/beatport
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/beatport
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Beatport
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@beatport
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/beatport
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@beatport
coverage:
  checked: '2026-12-07'
  detail: Beatport Developer portal requires partner login, blocking public access to the API documentation.
  evidence:
  - status: 200
    url: https://api.beatport.com/v4/docs/
  reason: auth-required
  state: gated
created: '2026-05-25'
description: Beatport is the leading online music store and streaming platform for electronic dance music DJs and producers, founded in 2004 and headquartered in Denver, Colorado. Beatport sells high-quality downloads (lossless WAV, AIFF, and FLAC, plus AAC) of tracks, releases, and DJ tools across more than 150 electronic genres, and operates a subscription streaming tier — Beatport Streaming — that delivers catalog tracks directly into supported DJ applications and hardware including Pioneer DJ rekordbox, Serato DJ Pro, Denon DJ Engine DJ, Algoriddim djay, Virtual DJ, Traktor, and others through integration partners. The Beatport Group also operates Beatsource (open- format DJ streaming and download store), DJCity (open-format record pool), Beatport LINK and Beatsource LINK (in-app streaming for DJ software), BeatportAmp (distribution and rights management for labels, formerly Ampsuite), Plugin Boutique (audio software and plugin marketplace), Loopcloud (sample subscription for producers),
  Label Radar (demo submission), Beatport Live (live events and streaming), Beatportal (editorial and media), and the International Music Summit (IMS) industry conference. The company reports ten million registered users, eighty thousand labels, four hundred thousand artists, and four hundred million USD paid out to rights holders since launch. Beatport operates a v4 REST API at api.beatport.com governed by OAuth 2.0 (authorization-code grant) with an interactive Swagger-UI developer portal at /v4/docs/; access is gated to approved partners through the Beatport Partner Portal, and there is no public client-credentials tier for general developers. The API exposes the Beatport catalog (tracks, releases, artists, labels, genres, sub-genres, charts, playlists, my-beatport collections, holds, and DJ-oriented search filters such as BPM, key, and released-date) and is the same surface that powers the public beatport.com applications and third-party DJ-software integrations. Beatport does not publish
  a downloadable OpenAPI document, an official SDK, or a CLI; partner integration is brokered case-by-case through the Partner Portal and the business-development team.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beatport.png
layout: provider
modified: '2026-05-25'
name: Beatport
nav: Providers
network: true
overview: 'Beatport is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Electronic Music, Dance Music, DJ, and Music Store.


  Beatport''s developer surface includes authentication, pricing, GitHub presence, YouTube channel, and 33 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 15.1
      score: 20.0
      weight: 0.15
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.76
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.8
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beatport/beatport-2026-07-25T202559.png
security:
- kind: domain-security
  name: Beatport Domain Security
  slug: beatport-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Beatport Vulnerability Disclosure
  slug: beatport-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: beatport
tags:
- Music
- Electronic Music
- Dance Music
- DJ
- Music Store
- Music Streaming
- Downloads
- Catalog
- Tracks
- Releases
- Artists
- Labels
- Charts
- Playlists
- Distribution
- Rights Management
- Audio Plugins
- Samples
- Live Events
- Media
website: https://www.beatport.com
---
