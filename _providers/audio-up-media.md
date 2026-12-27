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
  href: https://artifacts.apis.io/audio-up-media/security/audio-up-media-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audio-up-media-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.audioup.com/
- group: company
  title: ''
  type: About
  url: https://www.audioup.com/about
- group: company
  title: ''
  type: Press
  url: https://www.audioup.com/press
- group: company
  title: ''
  type: Newsletter
  url: https://www.audioup.com/subscribe
- group: agent
  href: https://artifacts.apis.io/audio-up-media/llms/audio-up-media-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audio-up-media-llms.txt
coverage:
  checked: '2026-08-06'
  detail: Audio Up is a podcast and music production studio whose entire public surface is a 21-page Squarespace marketing site of shows, music and brand case studies — there is no developer section, and api.audioup.com, developer.audioup.com and docs.audioup.com do not resolve in DNS.
  evidence:
  - status: 404
    url: https://www.audioup.com/developers
  - status: 404
    url: https://www.audioup.com/openapi.json
  - status: 404
    url: https://www.audioup.com/.well-known/agent-card.json
  - status: 404
    url: https://www.audioup.com/llms.txt
  - status: 200
    url: https://www.audioup.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Audio Up Media is a Los Angeles based podcast studio, music company and audio entertainment network founded in 2020 by Jared Gutstadt, the founder of Jingle Punks. The company develops and produces scripted and unscripted audio series, original music IP and branded audio campaigns, and adapts that intellectual property into television, film and live formats. Its catalog includes scripted titles such as Strawberry Spring, Make It Up As We Go, Where the Bodies Are Buried and Maejor Frequency, alongside branded case-study work for consumer brands. Audio Up is a content studio rather than a software platform: it publishes a marketing site and distributes its shows through third-party podcast platforms, and does not operate a developer program, public API, SDK or machine-readable specification of its own.'
image: https://static1.squarespace.com/static/5e58415fbeb4f12253bdd839/t/5e644fc0d9214e538125939b/1583632324497/Social+Preview_Audio_Up.jpg?format=1500w
layout: provider
modified: '2026-08-06'
name: Audio Up Media
nav: Providers
network: true
overview: Audio Up Media is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Media, Entertainment, Podcasts, and Audio.
random_paper: 1
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 5.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.78
  coverage:
    artifact_dirs: 6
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
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 3.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/audio-up-media/audio-up-media-2026-08-07T161927.png
security:
- kind: domain-security
  name: Audio Up Media Domain Security
  slug: audio-up-media-domain-security
  summary_line: TLSv1.3 · HSTS
slug: audio-up-media
tags:
- Company
- Media
- Entertainment
- Podcasts
- Audio
- Music
- Content Production
- Advertising
website: https://www.audioup.com/
---
