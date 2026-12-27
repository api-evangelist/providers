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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: OffStereo provides an interactive music and video exploration platform with curated shows, artist pages, and scene overviews.
  name: OffStereo API
  slug: offstereo-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/offstereo-com/llms/offstereo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offstereo-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/offstereo-com/well-known/offstereo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offstereo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/offstereo-com/hosts/offstereo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offstereo-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.offstereo.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.offstereo.com/help/listening-in-the-car
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.offstereo.com/privacy
- group: auth
  href: https://artifacts.apis.io/offstereo-com/security/offstereo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offstereo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://offstereo.com/
created: '2026-11-19'
description: OffStereo is an interactive music and video exploration platform that transforms listening experiences into narrative journeys. Users can start with a song, artist, scene, or idea, and the service weaves connections through related recordings, cultural contexts, and sampled material. The platform offers curated shows, artist pages, scene overviews, and era collections, allowing deep dives into musical histories and influences while supporting playlist creation via integrated services.
image: https://www.offstereo.com/offstereo-home-social-v3.png
layout: provider
modified: '2026-11-19'
name: OffStereo
nav: Providers
network: true
overview: 'OffStereo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Media, Exploration, Audio, and Video.


  OffStereo''s developer surface includes support and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OffStereo Domain Security
  slug: offstereo-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: offstereo-com
tags:
- Music
- Media
- Exploration
- Audio
- Video
- Platform
website: https://offstereo.com/
---
