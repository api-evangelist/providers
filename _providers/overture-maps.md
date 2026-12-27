---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.6
  scored_at: '2026-12-26'
api_count: 11
apis:
- description: Open dataset of global address points and ranges, released as cloud-native GeoParquet alongside the other Overture themes.
  name: Overture Addresses Theme
  slug: addresses
- description: Open dataset of base map features - land cover, water, land use, infra - released as cloud-native GeoParquet to serve as a foundation for map rendering.
  name: Overture Base Theme
  slug: base
- description: Open dataset of global building footprints with attributes (heights, classes, sources), released as cloud-native GeoParquet.
  name: Overture Buildings Theme
  slug: buildings
- description: Open dataset of administrative and statistical boundaries (countries, regions, counties, localities, neighborhoods) released as cloud-native GeoParquet.
  name: Overture Divisions Theme
  slug: divisions
- description: Open dataset of global points of interest - businesses, landmarks, and services - released as cloud-native GeoParquet with categories, addresses, and confidence scoring.
  name: Overture Places Theme
  slug: places
- description: Open dataset of the global road and transportation network (segments and connectors) released as cloud-native GeoParquet, suitable for routing and analytics.
  name: Overture Transportation Theme
  slug: transportation
- description: Canonical open schema specification for all Overture themes, maintained in the OvertureMaps/schema GitHub repository and versioned with each data release.
  name: Overture Schema
  slug: schema
- description: Repository of release notes, cloud paths (Amazon S3 and Microsoft Azure), and access scripts for every Overture data release. Datasets are distributed as cloud-native GeoParquet and versioned per rele
  name: Overture Data Releases
  slug: data
- description: Open-source Python command-line tool and library for downloading and querying Overture data. Maintained at OvertureMaps/overturemaps-py.
  name: Overture Maps Python CLI
  slug: cli
- description: Interactive web explorer for browsing and inspecting Overture features across themes and releases.
  name: Overture Explorer
  slug: explorer
- description: Open tile-generation tooling that builds vector tilesets from Overture data for rendering and downstream applications.
  name: Overture Tiles
  slug: tiles
artifact_total: 15
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/OvertureMaps/schema/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/OvertureMaps/schema/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/OvertureMaps/.github/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/OvertureMaps/schema/blob/main/CONTRIBUTING.md
- group: commercial
  title: CC-BY-4.0
  type: License
  url: https://github.com/OvertureMaps/schema/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/overture-maps/security/overture-maps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overture-maps-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/overture-maps-foundation
- group: company
  title: ''
  type: Website
  url: https://overturemaps.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.overturemaps.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/OvertureMaps
- group: commercial
  href: https://artifacts.apis.io/overture-maps/plans/overture-maps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/overture-maps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/overture-maps/rate-limits/overture-maps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/overture-maps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/overture-maps/finops/overture-maps-finops.yml
  title: ''
  type: FinOps
  url: finops/overture-maps-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://docs.overturemaps.org/getting-data/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.overturemaps.org/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://overturemaps.org/blog/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://overturemaps.org/.well-known/agent-skills/index.json
created: '2026-05-23'
description: Overture Maps Foundation is a Linux Foundation collaborative project that produces free, open, and interoperable map data. Overture publishes cloud-native GeoParquet datasets, on a regular release cadence, across six themes - Addresses, Base, Buildings, Divisions, Places, and Transportation - governed by a common conflation pipeline and an open schema. Rather than a hosted REST API, Overture distributes data through Amazon S3 and Microsoft Azure (and via partner mirrors on BigQuery, Snowflake, Databricks, Fused, Wherobots), and provides an open Python CLI, a tile generator, and an Explorer site for developers. Founding members include Amazon, Meta, Microsoft, and TomTom.
finops:
- has_sources: false
  method: generated
  name: Overture Maps Foundation Finops
  primary_unit: ''
  service_category: API
  slug: overture-maps-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/overture-maps.png
layout: provider
modified: '2026-05-23'
name: Overture Maps Foundation
nav: Providers
network: true
overview: 'Overture Maps Foundation is listed with 11 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Maps, Geospatial, Open Data, GeoParquet, and Open Source.


  Overture Maps Foundation''s developer surface includes documentation, GitHub presence, engineering blog, and 14 more developer resources.'
plans:
- name: Overture Maps Foundation Plans Pricing
  plan_count: 1
  slug: overture-maps-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: Overture Maps Foundation Rate Limits
  slug: overture-maps-rate-limits
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 13.3
      score: 1.1
      weight: 0.15
    base: 15.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 78.6
    operational_transparency: 23.8
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/overture-maps/overture-maps-2026-06-20T191239.png
security:
- kind: domain-security
  name: Overture Maps Foundation Domain Security
  slug: overture-maps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overture-maps
tags:
- Maps
- Geospatial
- Open Data
- GeoParquet
- Open Source
- Linux Foundation
website: https://overturemaps.org/
---
