---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: CDN-backed hosted basemap tile API serving OpenStreetMap-derived vector tiles in MVT format. Provides Style JSON, TileJSON, and ZXY tile endpoints. Free for non-commercial use; commercial use requires
  name: Protomaps Hosted Tile API
  slug: protomaps-hosted-tile-api
- description: Single-binary command-line tool for working with PMTiles archives. Supports show, tile, verify, extract, merge, serve, convert, cluster, upload, and edit operations. Can serve PMTiles as a ZXY tile en
  name: PMTiles CLI
  slug: pmtiles-cli
- description: Daily OpenStreetMap planet builds in PMTiles format available for download and self-hosting. Provides the full planet tileset as well as tools for extracting regional subsets by bounding box or GeoJSO
  name: Protomaps Basemap Downloads
  slug: protomaps-basemap-downloads
artifact_total: 8
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/protomaps/go-pmtiles/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/protomaps/go-pmtiles/releases
- group: commercial
  title: BSD-3-Clause
  type: License
  url: https://github.com/protomaps/go-pmtiles/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/protomaps/security/protomaps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/protomaps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://protomaps.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.protomaps.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/protomaps
- group: company
  title: ''
  type: Blog
  url: https://protomaps.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://github.com/sponsors/protomaps
- group: other
  title: ''
  type: X
  url: https://twitter.com/protomaps
- group: commercial
  href: https://artifacts.apis.io/protomaps/plans/protomaps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/protomaps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/protomaps/rate-limits/protomaps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/protomaps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/protomaps/finops/protomaps-finops.yml
  title: ''
  type: FinOps
  url: finops/protomaps-finops.yml
- group: commercial
  href: https://artifacts.apis.io/protomaps/terms/protomaps-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/protomaps-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/protomaps/data-license/protomaps-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/protomaps-data-license.yml
created: 2026-06-13
description: Protomaps is an open-source map system that delivers an interactive map of the world as a single PMTiles file hosted on cloud storage. It provides a hosted vector tile API powered by Cloudflare CDN, plus tools for converting, serving, and delivering map tiles without servers using HTTP range requests. The PMTiles format enables self-hosting on S3, Cloudflare R2, Azure Blob, and Google Cloud Storage at a fraction of the cost of commercial map APIs.
finops:
- has_sources: false
  method: generated
  name: Protomaps Finops
  primary_unit: ''
  service_category: ''
  slug: protomaps-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/protomaps.png
jsonld:
- class_count: 10
  name: Protomaps Context
  property_count: 0
  slug: protomaps-context
layout: provider
modified: '2026-06-13'
name: Protomaps
nav: Providers
network: true
overview: 'Protomaps is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Hosted Tile API, and 2 more. Tagged areas include Maps, Tiles, Geospatial, PMTiles, and Vector Tiles.


  The Protomaps catalog on APIs.io includes 1 JSON-LD context.


  Protomaps'' developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Protomaps Plans Pricing
  plan_count: 4
  slug: protomaps-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 5
  name: Protomaps Rate Limits
  slug: protomaps-rate-limits
score:
  band: emerging
  composite: 26.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: base
      contribution: -0.25
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 27.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.98
  coverage:
    artifact_dirs: 12
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 11.6
    discoverability: 71.4
    operational_transparency: 26.2
  open_source:
    applies: true
    score: 25.0
  previous_composite: 26.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/protomaps/protomaps-2026-06-20T192223.png
security:
- kind: domain-security
  name: Protomaps Domain Security
  slug: protomaps-domain-security
  summary_line: TLSv1.3 · DMARC
slug: protomaps
tags:
- Maps
- Tiles
- Geospatial
- PMTiles
- Vector Tiles
- Open Source
- Self-Hosted
- OpenStreetMap
website: https://protomaps.com
---
