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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: VBB's REST API with timetable information for Berlin and Brandenburg public transport (arrivalBoard, departureBoard, GIS route, HimSearch, journeyDetail, journeyPosition, location.name, location.nearb
  name: VBB API
  slug: vbb-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/transport-for-berlin-germany/well-known/transport-for-berlin-germany-production-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transport-for-berlin-germany-production-security.txt
- group: agent
  href: https://artifacts.apis.io/transport-for-berlin-germany/well-known/transport-for-berlin-germany-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transport-for-berlin-germany-well-known.yml
- group: other
  href: https://artifacts.apis.io/transport-for-berlin-germany/hosts/transport-for-berlin-germany-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transport-for-berlin-germany-hosts.yml
- group: other
  href: https://artifacts.apis.io/transport-for-berlin-germany/vendors/transport-for-berlin-germany-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transport-for-berlin-germany-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vbb.de/datenschutz/
- group: company
  title: ''
  type: Newsroom
  url: https://www.vbb.de/news/sonderzug-zum-bevorstehenden-betriebsstart/
- group: auth
  href: https://artifacts.apis.io/transport-for-berlin-germany/security/transport-for-berlin-germany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transport-for-berlin-germany-domain-security.yml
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
coverage:
  checked: '2026-12-19'
  detail: Provider documentation page lists API access but no OpenAPI or other machine-readable contract is available.
  evidence:
  - status: 200
    url: https://unternehmen.vbb.de/digitale-services/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-28'
description: Public transport for Berlin and Brandenburg is coordinated by the Verkehrsverbund Berlin‑Brandenburg (VBB). VBB provides a REST API that gives access to timetable information such as arrival boards, departure boards, journey details, journey positions, location names, nearby stops, trips, routes and the HimSearch service. Access to a test server is granted after an email request, and production access follows agreement to VBB’s usage rules. In addition to the API, VBB publishes open datasets including GTFS timetable data (updated twice weekly), a GTFS Realtime feed and other transport‑related data under a CC‑BY‑4.0 licence. The earlier entry mistakenly linked to a community‑run wrapper (derhuerst/vbb‑rest) which is now listed separately as a ThirdPartyAPI.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transport-for-berlin-germany.png
layout: provider
modified: '2026-11-11'
name: Transport for Berlin, Germany
nav: Providers
network: true
overview: Transport for Berlin, Germany is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transportation, Public APIs, Public Transport, Germany, and Transit.
random_paper: 18
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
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
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transport-for-berlin-germany/transport-for-berlin-germany-2026-06-20T195554.png
security:
- kind: domain-security
  name: Transport for Berlin, Germany Domain Security
  slug: transport-for-berlin-germany-domain-security
  summary_line: TLSv1.3 · DMARC
slug: transport-for-berlin-germany
tags:
- Transportation
- Public APIs
- Public Transport
- Germany
- Transit
website: https://www.vbb.de/
---
