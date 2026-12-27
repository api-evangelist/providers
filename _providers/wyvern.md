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
api_count: 1
apis:
- description: Public SpatioTemporal Asset Catalog (STAC 1.0.0) for Wyvern's Open Data Program, serving free hyperspectral imagery (L2A surface reflectance and L1B radiance) as machine-readable JSON catalogs, collec
  name: Wyvern Open Data Program STAC Catalog
  slug: wyvern-open-data-program-stac-catalog
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/wyvern/security/wyvern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wyvern-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wyvern.space
- group: start
  title: Wyvern Image Archive Map
  type: Portal
  url: https://archive.wyvern.space/
- group: docs
  title: ''
  type: Documentation
  url: https://knowledge.wyvern.space/
- group: start
  title: ''
  type: GettingStarted
  url: https://knowledge.wyvern.space/docs/documentation/getting_started/geospatial_basics
- group: company
  title: ''
  type: Blog
  url: https://wyvern.space/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wyvern.space/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://github.com/Nrevyw/wyvern-public-resources/discussions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nrevyw
- group: operate
  title: ''
  type: ChangeLog
  url: https://guide.wyvern.space/data-release-notes
- group: operate
  href: https://artifacts.apis.io/wyvern/changelog/wyvern-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wyvern-changelog.yml
- group: agent
  href: https://artifacts.apis.io/wyvern/llms/wyvern-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wyvern-llms.txt
- group: design
  href: https://artifacts.apis.io/wyvern/conformance/wyvern-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wyvern-conformance.yml
- group: other
  href: https://artifacts.apis.io/wyvern/privacy/wyvern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wyvern-privacy-policy.yml
created: '2026-07-17'
description: Wyvern is a Canadian space technology company operating the world's first commercial hyperspectral satellite constellation. Its Dragonette satellites deliver 31-band VNIR imagery at 5.3 metre ground sampling distance for agriculture, forestry, energy, mining, and defence use cases. Wyvern publishes an Open Data Program of free hyperspectral imagery delivered as a public STAC 1.0.0 catalog, alongside a knowledge centre, data product guide, and open notebooks for working with its imagery.
image: https://wyvern-odp.com/wyvern-logo.png
layout: provider
modified: '2026-07-21'
name: Wyvern
nav: Providers
network: true
overview: 'Wyvern is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Space, Earth Observation, Hyperspectral Imaging, Satellite, and Geospatial.


  Wyvern''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, support, changelog, and 8 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 13.3
      score: 9.4
      weight: 0.15
    base: 21.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.39
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 21.4
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wyvern/wyvern-2026-09-02T171047.png
security:
- kind: domain-security
  name: Wyvern Domain Security
  slug: wyvern-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wyvern
tags:
- Space
- Earth Observation
- Hyperspectral Imaging
- Satellite
- Geospatial
- Remote Sensing
- Open Data
- Agriculture
website: https://wyvern.space
---
