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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: VBB's REST API with timetable information for Berlin and Brandenburg public transport (arrivalBoard, departureBoard, GIS route, HimSearch, journeyDetail, journeyPosition, location.name, location.nearb
  name: VBB API
  slug: vbb-api
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.vbb.de/
- group: other
  title: Offene Datensätze des VBB (CC BY 4.0)
  type: OpenData
  url: https://unternehmen.vbb.de/digitale-services/datensaetze/
- group: other
  title: VBB GTFS timetable data (ZIP, updated twice weekly)
  type: GTFS
  url: https://www.vbb.de/vbbgtfs
- group: other
  title: VBB GTFS Realtime Feed
  type: GTFS
  url: https://production.gtfsrt.vbb.de
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenDataVBB
- group: other
  title: vbb-rest (community-run wrapper by derhuerst, not VBB; public endpoint v6.vbb.transport.rest)
  type: ThirdPartyAPI
  url: https://github.com/derhuerst/vbb-rest
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
created: '2026-05-28'
description: 'Public transport for Berlin and Brandenburg, run by the Verkehrsverbund Berlin-Brandenburg (VBB). VBB offers a REST API with timetable information (arrivalBoard, departureBoard, journeyDetail, journeyPosition, location.name, location.nearbystops, trip, route, HimSearch) on request: access to a test server is granted by email, and production access after agreeing to VBB''s usage rules. VBB also publishes GTFS timetable data (updated twice weekly), a GTFS Realtime feed and further open datasets under CC BY 4.0. The previous listing pointed at derhuerst/vbb-rest, a community-run third-party wrapper, which is kept below as ThirdPartyAPI.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transport-for-berlin-germany.png
layout: provider
modified: '2026-11-11'
name: Transport for Berlin, Germany
nav: Providers
network: true
overview: Transport for Berlin, Germany is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation and Public APIs.
random_paper: 2
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.16
  coverage:
    artifact_dirs: 2
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: never_enriched
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transport-for-berlin-germany/transport-for-berlin-germany-2026-06-20T195554.png
slug: transport-for-berlin-germany
tags:
- Transportation
- Public APIs
website: https://www.vbb.de/
---
