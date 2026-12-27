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
    openapi_examples: documented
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
api_count: 6
apis:
- description: The historical Descartes Labs Platform — a managed geospatial data refinery and analytics environment exposing imagery catalog, raster access, vector tables, compute functions, and authentication thro
  name: Descartes Labs Platform (Archived)
  slug: descartes-labs-platform
- description: The Catalog organised all imagery and derived data on the Platform. Products group Bands which group Images; Storage Blobs hold arbitrary file artefacts; Events emit notifications when new images, blo
  name: Descartes Labs Catalog API
  slug: catalog
- description: 'The Compute service ran user-supplied Python code as containerised Functions against the imagery archive at scale. Users defined a `Function` (CPUs, memory, environment, Docker image), submitted Jobs '
  name: Descartes Labs Compute API
  slug: compute
- description: 'The Vector service hosted tabular and geospatial feature data as Tables of typed columns with `uuid` identifiers and ipyleaflet visualisation. Supported property filtering (including `ilike` wildcard '
  name: Descartes Labs Vector API
  slug: vector
- description: Dynamic Compute was the Platform's lazy map-computation engine for interactive raster algebra and tile rendering in notebooks. Expressions over imagery products (band math, mosaicking, temporal compos
  name: Descartes Labs Dynamic Compute API
  slug: dynamic-compute
- description: The Auth module handled token-based authentication against app.descarteslabs.com — OAuth login flow, refresh tokens, and the user namespace claim that served as a global identifier for the authenticat
  name: Descartes Labs Auth API
  slug: auth
artifact_total: 22
common:
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dlarchives/descarteslabs-python/releases
- group: auth
  href: https://artifacts.apis.io/descartes-labs/security/descartes-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/descartes-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.descarteslabs.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.descarteslabs.com
- group: operate
  title: ''
  type: Support
  url: https://support.descarteslabs.com
- group: start
  title: ''
  type: Login
  url: https://app.descarteslabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dlarchives
- group: build
  title: Descartes Labs Python Client (descarteslabs)
  type: SDKs
  url: https://github.com/dlarchives/descarteslabs-python
- group: build
  title: Descartes Labs Dynamic Compute
  type: SDKs
  url: https://github.com/dlarchives/descarteslabs-dynamic-compute
- group: build
  title: Descartes Labs Vector (legacy standalone)
  type: SDKs
  url: https://github.com/dlarchives/descarteslabs-vector
- group: build
  title: Tutorials
  type: CodeExamples
  url: https://github.com/dlarchives/tutorials
- group: build
  title: Example notebooks
  type: CodeExamples
  url: https://github.com/dlarchives/example-notebooks
- group: build
  title: Workflows examples
  type: CodeExamples
  url: https://github.com/dlarchives/workflows-examples
- group: build
  title: Enterprise Accelerator onboarding notebooks
  type: CodeExamples
  url: https://github.com/dlarchives/descarteslabs-ea-notebooks
- group: other
  title: DL-COVID-19 mobility dataset
  type: Dataset
  url: https://github.com/dlarchives/DL-COVID-19
- group: other
  title: Contrastive Sensor Fusion for remote sensing
  type: Research
  url: https://github.com/dlarchives/contrastive_sensor_fusion
- group: build
  title: ''
  type: PythonPackage
  url: https://pypi.org/project/descarteslabs/
- group: build
  title: descarteslabs-dynamic-compute on PyPI
  type: PythonPackage
  url: https://pypi.org/project/descarteslabs-dynamic-compute/
- group: other
  title: EarthDaily EarthOne Python client (replaces descarteslabs)
  type: Successor
  url: https://github.com/earthdaily/earthone-python
- group: other
  title: EarthDaily Analytics
  type: Successor
  url: https://earthdaily.com
- group: other
  title: EarthDaily Analytics Announces Acquisition of Descartes Labs (Oct 2024)
  type: Acquisition
  url: https://earthdaily.com/blog/descartes-labs-acquisition
- group: other
  title: PR Newswire — EarthDaily Analytics acquires Descartes Labs
  type: Acquisition
  url: https://www.prnewswire.com/news-releases/earthdaily-analytics-announces-acquisition-of-descartes-labs-302276388.html
created: '2026-05-24'
description: Descartes Labs was a Santa Fe, New Mexico geospatial intelligence company founded in 2014 as a spin-out from Los Alamos National Laboratory. The company built the Descartes Labs Platform, a cloud-native geospatial data refinery and analytics environment combining a petabyte-scale satellite imagery archive (Landsat, Sentinel-1/2, MODIS, NAIP, PlanetScope, SkySat, commercial radar, NEXRAD weather radar, plus client-uploaded data) with a Python client library, JupyterHub-based workbench, and distributed compute for training and running deep learning and remote-sensing models at scale. Customers in agriculture, mining, energy, defense, insurance, and the U.S. government used the platform to build production geospatial machine learning pipelines covering crop forecasting, mineral exploration, infrastructure monitoring, methane detection, wildfire response, and ESG reporting. The Platform exposed a Catalog (imagery, bands, products, blobs, events), a Compute service (containerised
  functions, jobs, schedules), a Vector service (tabular and geospatial features), Dynamic Compute (lazy raster algebra and tiling), Auth, and a `descarteslabs` CLI. In October 2024, EarthDaily Analytics — backed by Antarctica Capital — acquired Descartes Labs and the Descartes Labs Government, Inc. subsidiary, folding the team, customers, and platform into the EarthDaily Constellation programme. The product was rebranded EarthOne in 2025; the `descarteslabs` Python package has been formally discontinued in favour of `earthdaily-earthone` (v5.x), the github.com/descarteslabs organisation has been renamed to `dlarchives`, www.descarteslabs.com is now a parked domain, and the docs.descarteslabs.com developer portal has been retired in favour of EarthDaily-hosted EarthOne documentation. This catalog entry preserves the historical Descartes Labs Platform surface as an archive — see the EarthDaily / EarthOne profile for the active product.
features:
- Cloud-native geospatial data refinery built on a petabyte-scale satellite imagery archive
- Native ingest and time-aligned access to Landsat, Sentinel-1, Sentinel-2, MODIS, NAIP, PlanetScope, SkySat, commercial radar, and NEXRAD
- Catalog service organising Products, Bands, Images, Storage Blobs, Events, and EventSchedules
- Event-driven processing — NewImage / NewStorage / NewVector / compute-function-completed subscriptions delivered to SQS or Compute Functions
- Compute service for containerised Python Functions, Jobs, and bulk `Function.map` submissions over the imagery archive
- Vector service for tabular and geospatial feature tables with property filtering, `ilike` wildcards, and ipyleaflet visualisation
- Dynamic Compute engine for lazy raster algebra and on-demand XYZ tile rendering in notebooks
- JupyterHub-based workbench on app.descarteslabs.com for in-browser notebook authoring
- Python client `descarteslabs` (PyPI) with auth, catalog, compute, config, core, geo, and vector subpackages
- '`descarteslabs` CLI for managing Products, Bands, Blobs, and sharing from the command line'
- Sharing model with owners / writers / readers and AuthCatalogObject permission helpers
- DL-COVID-19 mobility dataset and Contrastive Sensor Fusion research releases
- Enterprise customers across agriculture, mining, energy, defense, insurance, and U.S. government
- Descartes Labs Government, Inc. subsidiary for U.S. federal workloads
- Discontinued in 2025 and superseded by EarthDaily EarthOne (`earthdaily-earthone` 5.x) following the October 2024 acquisition
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/descartes-labs.png
layout: provider
modified: '2026-05-24'
name: Descartes Labs
nav: Providers
network: true
overview: 'Descartes Labs is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Geospatial, Geospatial Intelligence, Earth Observation, Satellite Imagery, and Remote Sensing.


  Descartes Labs'' developer surface includes documentation, support, code examples, and 19 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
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
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/descartes-labs/descartes-labs-2026-07-25T211750.png
security:
- kind: domain-security
  name: Descartes Labs Domain Security
  slug: descartes-labs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: descartes-labs
tags:
- Geospatial
- Geospatial Intelligence
- Earth Observation
- Satellite Imagery
- Remote Sensing
- Raster
- Vectors
- GIS
- Machine Learning
- Geospatial Analytics
- Agriculture
- Mining
- Energy
- Defense
- Climate
- Acquired
- Earth One
- Earth Daily
- Discontinued
website: https://www.descarteslabs.com
---
