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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/spectra/security/spectra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spectra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spectraexperiences.com
- group: other
  title: ''
  type: SuccessorEntity
  url: https://www.oakviewgroup.com/ovg360-2/
- group: other
  title: ''
  type: ParentCompany
  url: https://www.oakviewgroup.com
- group: other
  title: ''
  type: PriorOwner
  url: https://www.comcastspectacor.com
- group: other
  title: ''
  type: AcquisitionAnnouncement
  url: https://www.inquirer.com/business/oak-view-group-spectra-comcast-spectacor-merger-20210831.html
- group: other
  title: ''
  type: AcquisitionClose
  url: https://www.prnewswire.com/news-releases/oak-view-group-completes-major-acquisition-of-spectra-301429247.html
- group: other
  title: ''
  type: Rebrand
  url: https://www.thestadiumbusiness.com/2022/02/25/oak-view-group-unites-ovg-facilities-spectra-under-ovg360-brand/
- group: other
  title: ''
  type: HistoricalContext
  url: https://en.wikipedia.org/wiki/Comcast_Spectacor
- group: design
  href: https://artifacts.apis.io/spectra/vocabulary/spectra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spectra-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spectra/json-ld/spectra-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/spectra-context.jsonld
created: '2026-05-23'
description: 'Spectra (formerly Spectra Experiences, originally Comcast-Spectacor Ventures / Global Spectrum + Ovations Food Services + Paciolan + Front Row Marketing) was a North American venue management, food services & hospitality, and partnership-sales company headquartered in Philadelphia, PA. Owned jointly by Comcast Spectacor and Atairos, Spectra was acquired by Oak View Group (OVG) in a deal announced August 31, 2021 and closed on November 15, 2021 after receiving U.S. Department of Justice approval. On February 25, 2022, OVG formally consolidated Spectra and OVG Facilities into a single, rebranded division called OVG360. The Spectra and Spectra Experiences brands were retired as a result, and the spectraexperiences.com domain is no longer resolvable. This apis.yml is preserved as an historical record only — Spectra never published a public developer API, OpenAPI specification, SDK, or developer portal. Operational successor: OVG360 (https://www.oakviewgroup.com/ovg360-2/). Ticketing
  platform Paciolan, which had been part of the Spectra portfolio, was divested before the OVG deal and is now an independent Learfield subsidiary.'
jsonld:
- class_count: 32
  name: Spectra Context
  property_count: 10
  slug: spectra-context
layout: provider
modified: '2026-09-15'
name: Spectra
nav: Providers
network: true
overview: 'Spectra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Venue Management, Food Service, Hospitality, Live Events, and Sports And Entertainment.


  The Spectra catalog on APIs.io includes 1 JSON-LD context.'
random_paper: 34
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 6
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/spectra/spectra-2026-06-20T194300.png
security:
- kind: domain-security
  name: Spectra Domain Security
  slug: spectra-domain-security
  summary_line: no transport/DNS hardening detected
slug: spectra
tags:
- Venue Management
- Food Service
- Hospitality
- Live Events
- Sports And Entertainment
- Defunct
- Merged
- Historical Record
website: https://spectraexperiences.com
---
