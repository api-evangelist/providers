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
  href: https://artifacts.apis.io/output-audio/security/output-audio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/output-audio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://output.com
- group: other
  title: ''
  type: Arcade
  url: https://output.com/products/arcade
- group: other
  title: ''
  type: CoProducer
  url: https://output.com/products/co-producer
- group: start
  title: ''
  type: Portal
  url: https://output.com/products/portal
- group: other
  title: ''
  type: Thermal
  url: https://output.com/products/thermal
- group: other
  title: ''
  type: Movement
  url: https://output.com/products/movement
- group: other
  title: ''
  type: Subscriptions
  url: https://output.com/subscriptions/
- group: commercial
  title: ''
  type: Pricing
  url: https://output.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://subscriptions.output.com/
- group: other
  title: ''
  type: Account
  url: https://account.output.com/
- group: operate
  title: ''
  type: Support
  url: https://support.output.com/
- group: other
  title: ''
  type: OutputOne
  url: https://support.output.com/en/articles/11554585-output-one
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@OutputInc
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/output
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/output
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/output
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/output
- group: company
  title: ''
  type: Blog
  url: https://output.com/blog
created: '2026-05-25'
description: Output is a Los Angeles-based music software company founded in 2013 by composer and CEO Gregg Lehrman that makes creative virtual instruments, audio effects, and a cloud-connected subscription platform for music producers, songwriters, composers, and beatmakers. Its flagship product is Arcade, a cloud-powered playable sampler and instruments plugin whose library of vocal chops, chords, melodies, basslines, loops, samples, and chromatic instruments (organized into product lines such as Hooked, Poolside, and Drip) refreshes daily. Output's catalog also includes Co-Producer, a sample-discovery plugin that finds samples that fit the current project, and the Output FX suite — Portal (granular synthesis engine), Thermal (interactive distortion engine), and Movement (rhythm engine) — alongside legacy Kontakt-based instruments such as Exhale, Analog Brass & Strings, REV, Signal, and Substance. Products are sold as one-time perpetual licenses and bundled in the Output One subscription
  ($14.99/month or $119.99/year) covering Arcade, Co-Producer, and the three FX plugins with all expansion packs included. Output raised a $45M Series A from Summit Partners in 2020. Products are delivered as VST3, AU, and AAX plugins (Arcade also runs as a standalone desktop app) installed via account.output.com and the Output Hub; there is no public REST API, SDK, or developer program — integration is through the industry-standard DAW plugin formats.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/output-audio.png
layout: provider
modified: '2026-05-25'
name: Output
nav: Providers
network: true
overview: 'Output is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music Software, Music Production, Audio Plugins, Virtual Instruments, and Audio Effects.


  Output''s developer surface includes developer portal, pricing, signup flow, support, YouTube channel, engineering blog, and 13 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 11.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/output-audio/output-audio-2026-06-20T191231.png
security:
- kind: domain-security
  name: Output Domain Security
  slug: output-audio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: output-audio
tags:
- Music Software
- Music Production
- Audio Plugins
- Virtual Instruments
- Audio Effects
- Samplers
- Sample Library
- Loops
- Cloud-Connected Plugin
- DAW
- VST
- VST3
- AU
- AAX
- Kontakt
- Granular Synthesis
- Distortion
- Rhythm
- Subscription
- Arcade
- Co-Producer
- Output One
website: https://output.com
---
