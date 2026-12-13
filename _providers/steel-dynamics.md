---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - '{''url'': ''https://www.steel-dynamics.com'', ''status'': 301, ''note'': ''declared website redirects to https://expireddomains.com/domain/steel-dynamics.com?utm_source=redi — a different registrable domain (steel-dynamics.com -> expireddomains.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/steel-dynamics
- group: company
  title: ''
  type: Website
  url: https://www.steel-dynamics.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.steeldynamics.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.steeldynamics.com/news-releases
- group: design
  href: https://artifacts.apis.io/steel-dynamics/json-ld/steel-dynamics-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/steel-dynamics-context.jsonld
- group: design
  href: https://artifacts.apis.io/steel-dynamics/vocabulary/steel-dynamics-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/steel-dynamics-vocabulary.yml
- group: company
  title: ''
  type: Blog
  url: https://ir.steeldynamics.com/feed/
created: '2025-03-01'
description: Steel Dynamics, Inc. is one of the largest domestic steel producers and metals recyclers in the United States, with operations spanning steel manufacturing, steel processing, and metals recycling. Founded in 1993 and headquartered in Fort Wayne, Indiana, the company operates steel mills, fabrication operations, and metals recycling facilities. Steel Dynamics is a Fortune 500 company listed on NASDAQ (STLD) and does not offer public developer APIs; data access is available through financial data providers and investor relations communications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/steel-dynamics.png
jsonld:
- class_count: 17
  name: Steel Dynamics Context
  property_count: 0
  slug: steel-dynamics-context
layout: provider
modified: '2026-05-02'
name: Steel Dynamics
nav: Providers
network: true
overview: 'Steel Dynamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Steel, Manufacturing, Metals, Recycling, and Industrial.


  The Steel Dynamics catalog on APIs.io includes 1 JSON-LD context.


  Steel Dynamics'' developer surface includes engineering blog and 6 more developer resources.'
press:
- date: ''
  title: Steel Dynamics, Inc.
  url: https://www.sec.gov/Archives/edgar/data/1022671/000155837025002901/stld-20250425xdef14a.htm
- date: ''
  title: Steel Dynamics Provides Fourth Quarter 2025 Earnings ...
  url: https://www.prnewswire.com/news-releases/steel-dynamics-provides-fourth-quarter-2025-earnings-guidance-302644694.html
- date: ''
  title: Noodle.ai and SMS digital launch AI-fueled application for ...
  url: https://www.sms-group.com/es-es/press-and-media/press-releases/press-release-detail/noodleai-and-sms-digital-launch-ai-fueled-application-for-the-steel-industry
- date: ''
  title: Sustainable steel supply deal for Tuscaloosa.
  url: https://group.mercedes-benz.com/sustainability/resources-circularity/materials/co2-reduced-steel-tuscaloosa.html
- date: ''
  title: Steel Dynamics schedules first-quarter earnings call and ...
  url: https://www.sahmcapital.com/news/content/steel-dynamics-schedules-first-quarter-earnings-call-and-webcast-2026-04-09
random_paper: 14
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.53
      facet: regulatory
      mean: 15.1
      score: 4.9
      weight: 0.15
    base: 10.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.74
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: never_enriched
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/steel-dynamics/steel-dynamics-2026-06-20T194541.png
slug: steel-dynamics
tags:
- Steel
- Manufacturing
- Metals
- Recycling
- Industrial
- Fortune 500
- Materials
website: https://www.steel-dynamics.com
---
