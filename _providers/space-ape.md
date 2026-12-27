---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.spaceapegames.com'', ''status'': 301, ''note'': ''declared website redirects to https://supercell.com/ — a different registrable domain (spaceapegames.com -> supercell.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://supercell.com/en/news/
- group: auth
  href: https://artifacts.apis.io/space-ape/security/space-ape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/space-ape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.spaceapegames.com
created: '2026-07-17'
description: 'Space Ape Games is a London-based mobile game studio founded in 2012 and now part of Supercell, known for live-service mobile titles including Beatstar, Fastlane: Road to Revenge, Transformers: Earth Wars, Samurai Siege, and Rival Kingdoms. The studio operates in the consumer gaming sector and does not publish a public developer API, developer portal, or SDK; its primary web presence redirects to Supercell. This profile was surfaced as an Accel portfolio lead and enriched by the API Evangelist pipeline, which found no public API surface and captured domain-security posture for the studio domain.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/space-ape.png
layout: provider
modified: '2026-10-06'
name: Space Ape
nav: Providers
network: true
overview: 'Space Ape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Gaming, Mobile Games, and Game Studio.


  Space Ape''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.3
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/space-ape/space-ape-2026-09-02T160301.png
security:
- kind: domain-security
  name: Space Ape Domain Security
  slug: space-ape-domain-security
  summary_line: no transport/DNS hardening detected
slug: space-ape
tags:
- Company
- Consumer
- Gaming
- Mobile Games
- Game Studio
- Entertainment
website: http://www.spaceapegames.com
---
