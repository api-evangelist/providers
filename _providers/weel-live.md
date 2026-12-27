---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/weel-live/hosts/weel-live-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/weel-live-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://weel.live/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/weel-inc/
coverage:
  checked: '2026-12-24'
  detail: Weel (YC S24) ships only a consumer dashcam/navigation smartphone app; its listed website weel.live has GoDaddy nameservers but no A record, and api./docs./developers.weel.live do not resolve, so there is no developer surface to read.
  evidence:
  - status: 'no response (DNS: no A record)'
    url: https://weel.live/
  - status: NS ns15/ns16.domaincontrol.com; A record absent
    url: dns:weel.live
  - status: 'no response (DNS: NXDOMAIN)'
    url: https://api.weel.live/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: 'Weel is a Paris-based Y Combinator (Summer 2024) startup building a free smartphone driving co-pilot app: a built-in dashcam with video sharing, smart navigation, and AI features such as augmented-reality navigation and ADAS driver assistance. It ships only as an end-user mobile product; no public API, SDK, webhook or developer documentation was found, and its website domain weel.live did not resolve in DNS when checked on 2026-12-24.'
image: https://bookface-images.s3.amazonaws.com/small_logos/22dac63897681e1a31dc26b877ee786266ae0bff.png
layout: provider
modified: '2026-12-24'
name: Weel
nav: Providers
network: true
overview: Weel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Navigation, Computer Vision, and Augmented Reality.
random_paper: 26
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.56
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: weel-live
tags:
- Company
- Automotive
- Navigation
- Computer Vision
- Augmented Reality
- Mobility
- Dash Cam
website: https://weel.live/
---
