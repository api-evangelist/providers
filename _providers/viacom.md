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
  title: Skydance Media
  type: ParentCompany
  url: https://apis.io/providers/skydance-media/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viacom
- group: other
  title: Viacom Open Source Software on GitHub
  type: OpenSourceOrg
  url: https://github.com/ViacomInc
- group: build
  title: data-point on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/data-point
- group: build
  title: roku_builder on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/roku_builder
- group: build
  title: TVOSPicker on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/TVOSPicker
- group: build
  title: Router on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/Router
- group: build
  title: broadcast-calendar on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/broadcast-calendar
- group: build
  title: openap-inventory-manager on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/openap-inventory-manager
- group: build
  title: ViaSwiftUtils on GitHub
  type: GitHubRepository
  url: https://github.com/ViacomInc/ViaSwiftUtils
- group: docs
  title: Paramount Global (formerly ViacomCBS) on Wikipedia
  type: Reference
  url: https://en.wikipedia.org/wiki/ViacomCBS
created: '2024-01-01'
description: Viacom was an American mass media conglomerate that merged with CBS Corporation in December 2019 to form ViacomCBS (later rebranded as Paramount Global). The combined entity, which included brands such as CBS, MTV, Nickelodeon, Comedy Central, BET, Paramount Pictures, Showtime, and Paramount+, was subsequently acquired by Skydance Media and ceased to exist as an independent public company in August 2025. Viacom maintained open source software through its GitHub organization (ViacomInc), including tools for Roku channel development, tvOS UI components, and broadcast calendar utilities. No public external developer API program was offered.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viacom.png
layout: provider
modified: '2026-05-03'
name: Viacom
nav: Providers
network: true
overview: Viacom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Media, Entertainment, Streaming, Broadcasting, and Television.
press:
- date: ''
  title: AI at Disney, Viacom, and Other Entertainment Giants
  url: https://emerj.com/ai-at-disney-viacom-and-other-entertainment-giants/
- date: ''
  title: AI is coming for your job after all. These new ...
  url: https://www.facebook.com/marketwatch/posts/ai-is-coming-for-your-job-after-all-these-new-announcements-prove-it/1340876701245981/
- date: ''
  title: Viacom | part of Artificial Intelligence in Practice
  url: https://ieeexplore.ieee.org/document/10950732/
- date: ''
  title: The Impact of Artificial Intelligence In The Newsroom And ...
  url: https://pollackgroup.com/the-impact-of-artificial-intelligence-in-the-newsroom-and-what-it-means-for-public-relations-professionals/
- date: ''
  title: How Viacom uses artificial intelligence to predict the ...
  url: https://digiday.com/media/viacom-uses-artificial-intelligence-predict-success-social-campaigns/
random_paper: 39
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.58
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
    - owner: catalog
      reason: never_enriched
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viacom/viacom-2026-06-20T201007.png
slug: viacom
tags:
- Media
- Entertainment
- Streaming
- Broadcasting
- Television
- Fortune 500
---
