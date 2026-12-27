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
  href: https://artifacts.apis.io/555-comic/security/555-comic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/555-comic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://555comic.com/
created: '2026-07-17'
description: '555 Comic is an interactive storytelling and virtual-influencer studio founded by Ben Watanabe. It runs casts of anime-styled virtual characters — such as @CRC_Luna — who publish real-time alternate-reality-game (ARG) stories across TikTok, Twitter/X and Instagram, letting fans create original characters (OCs) and interact with official storylines across four interconnected fictional worlds: Conspiracy Research Club, All Night Arcade, The Convenience Store, and a Paranormal Research Club. Stories unfold in real time on "Poppy-valley Standard Time," with fans participating through social comments. 555 Comic is a Techstars Music portfolio company. It publishes no public developer API, OpenAPI, or documentation surface; this profile captures its identity and a domain-security probe of its web host.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/555-comic.png
layout: provider
modified: '2026-07-17'
name: 555 Comic
nav: Providers
network: true
overview: 555 Comic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Media, Storytelling, and Virtual Influencers.
random_paper: 7
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.89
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.9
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
screenshot: https://apis.io/screenshots/555-comic/555-comic-2026-07-25T181218.png
security:
- kind: domain-security
  name: 555 Comic Domain Security
  slug: 555-comic-domain-security
  summary_line: TLSv1.3 · HSTS
slug: 555-comic
tags:
- Company
- Entertainment
- Media
- Storytelling
- Virtual Influencers
- Anime
- Social Media
- ARG
website: https://555comic.com/
---
