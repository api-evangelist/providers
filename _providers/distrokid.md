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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://distrokid.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/distrokid/security/distrokid-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/distrokid-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/distrokid/security/distrokid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/distrokid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://distrokid.com
- group: commercial
  title: ''
  type: Pricing
  url: https://distrokid.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://distrokid.com/signup/
- group: start
  title: ''
  type: Login
  url: https://distrokid.com/signin/
- group: operate
  title: ''
  type: HelpCenter
  url: https://distrokid.zendesk.com/hc/en-us
- group: other
  title: ''
  type: Stores
  url: https://distrokid.com/stores/
- group: other
  title: ''
  type: HyperFollow
  url: https://distrokid.com/hyperfollow/
- group: other
  title: ''
  type: DistroVid
  url: https://distrokid.com/distrovid/
- group: other
  title: ''
  type: Mixea
  url: https://mixea.com
- group: other
  title: ''
  type: Upstream
  url: https://distrokid.com/upstream/
- group: other
  title: ''
  type: Direct
  url: https://distrokid.com/direct/
- group: other
  title: ''
  type: Teams
  url: https://distrokid.com/teams/
- group: company
  title: ''
  type: Blog
  url: https://blog.distrokid.com
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/distrokid
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/distrokid
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/distrokid
- group: company
  title: ''
  type: Facebook
  url: https://facebook.com/distrokid
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@distrokid
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/distrokid
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Distrokid
- group: company
  title: ''
  type: Careers
  url: https://jobs.insightpartners.com/companies/distrokid
- group: operate
  title: ''
  type: Contact
  url: https://distrokid.zendesk.com/hc/en-us/requests/new
created: '2026-05-25'
description: DistroKid is a Brooklyn, New York based digital music distribution service founded in 2013 by Philip Kaplan that lets independent musicians and labels upload an unlimited number of songs and albums to Spotify, Apple Music, Amazon Music, YouTube Music, TikTok, Instagram, Pandora, Tidal, Deezer, and dozens of other streaming and download stores for a flat annual subscription fee while keeping 100% of their royalties. By 2020 the platform was distributing roughly a third of all new music released worldwide and serving more than two million artists; Spotify and Insight Partners both hold equity stakes following a 2021 valuation around $1.3B. Around the core distribution product DistroKid has built out a suite of artist services including Teams for automated royalty splits, cover-song mechanical licensing, YouTube Content ID monetization, DistroVid music-video distribution, Upstream label matching, Mixea AI mastering, and DistroKid Direct for fan merchandising and pre-orders. The
  company has historically operated without a public developer API — integrations with stores, DSPs, rights organizations, and partners are handled through private B2B arrangements, and the only public web endpoints exposed under distrokid.com/api are unauthenticated pre-save widgets used to drive Spotify follow/save campaigns. DistroKid is actively hiring API engineers to scale partner and AI-facing integrations, suggesting a more formal developer surface may emerge, but as of 2026 there is no published OpenAPI specification, SDK, CLI, sandbox, or developer portal. Third-party reverse-engineered wrappers such as the unofficial Golang `distrogo` library exist but are not endorsed.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/distrokid.png
layout: provider
modified: '2026-10-06'
name: DistroKid
nav: Providers
network: true
overview: 'DistroKid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Music Distribution, Digital Music, Streaming, and Independent Artists.


  DistroKid''s developer surface includes engineering blog, pricing, signup flow, YouTube channel, GitHub presence, and 20 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.2
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.0
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/distrokid/distrokid-2026-07-25T212120.png
security:
- kind: domain-security
  name: DistroKid Domain Security
  slug: distrokid-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: DistroKid Vulnerability Disclosure
  slug: distrokid-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: distrokid
tags:
- Music
- Music Distribution
- Digital Music
- Streaming
- Independent Artists
- Royalties
- Rights Management
- Content ID
- Music Mastering
- Music Videos
- Merchandise
- Subscription
- Creator Economy
website: https://distrokid.com
---
