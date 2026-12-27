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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The OpenUSD C++ API is the primary interface for working with Universal Scene Description data. Provides access to USD core (scene composition and asset management), UsdImaging and Hydra (rendering in
  name: OpenUSD C++ API
  slug: openusd-c-api
- description: OpenUSD provides comprehensive Python bindings for all major C++ modules, enabling scripting and pipeline integration in Python-based DCC workflows. Python bindings cover the full USD API including px
  name: OpenUSD Python Bindings
  slug: openusd-python-bindings
artifact_total: 29
common:
- group: commercial
  href: https://artifacts.apis.io/aousd/plans/aousd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aousd-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/aousd/rate-limits/aousd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aousd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aousd/finops/aousd-finops.yml
  title: ''
  type: FinOps
  url: finops/aousd-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/PixarAnimationStudios/OpenUSD/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/PixarAnimationStudios/OpenUSD/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/PixarAnimationStudios/OpenUSD/blob/dev/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/aousd/security/aousd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aousd-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/allianceopenusd
- group: start
  title: ''
  type: Portal
  url: https://aousd.org
- group: docs
  title: ''
  type: Documentation
  url: https://openusd.org/release/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://openusd.org/release/tut_usd_tutorials.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PixarAnimationStudios
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/PixarAnimationStudios/OpenUSD
- group: docs
  title: USD Layer Schema
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/aousd/refs/heads/main/json-schema/aousd-usd-layer-schema.json
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/aousd/refs/heads/main/vocabulary/aousd-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://aousd.org/feed/
created: '2026-03-16'
description: The Alliance for OpenUSD (AOUSD) is a Linux Foundation project dedicated to promoting interoperability of 3D content through Universal Scene Description (OpenUSD). Founded by Pixar, Adobe, Apple, Autodesk, and NVIDIA, AOUSD standardizes 3D content ecosystems for film, gaming, architecture, industrial design, and the metaverse. OpenUSD provides a high-performance extensible software platform for collaboratively constructing animated 3D scenes with schemas for geometry, shading, lighting, physics, and volume rendering.
examples:
- key_count: 12
  name: Alliance for OpenUSD Usd Layer Example
  slug: aousd-usd-layer-example
- key_count: 10
  name: Alliance for OpenUSD Usd Prim Example
  slug: aousd-usd-prim-example
features:
- description: USD's composition arcs (references, payloads, variants, instancing, and specializes) enable non-destructive scene assembly from multiple asset layers with override workflows.
  name: Scene Composition
- description: OpenUSD's schema system allows studios and tool vendors to extend the core specification with domain-specific schemas for physics, simulation, characters, and environments.
  name: Schema-Driven Extensibility
- description: The Hydra rendering delegate architecture enables pluggable render backends including Storm (OpenGL), Arnold, RenderMan, and others.
  name: Hydra Rendering Architecture
- description: OpenUSD supports human-readable ASCII (.usda), binary (.usdb), and packaged archive (.usdz) file formats for different use cases.
  name: Multiple File Formats
- description: The ArResolver system enables customizable asset path resolution for integrating USD with studio asset management systems.
  name: Asset Resolution
finops:
- has_sources: false
  method: generated
  name: Alliance for OpenUSD Finops
  primary_unit: request
  service_category: API
  slug: aousd-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aousd.png
integrations:
- description: Import and export USD files via Autodesk's official USD plugins for Maya and 3ds Max, enabling OpenUSD-based pipelines.
  name: Autodesk Maya / 3ds Max
- description: Native USD integration in Houdini via LOPs (Layout Object Primitives) for creating and editing USD scenes and assets.
  name: SideFX Houdini
- description: Apple's spatial computing tools use .usdz as the primary format for augmented reality and visionOS content.
  name: Apple Reality Composer Pro
- description: NVIDIA Omniverse is built on OpenUSD, using it as the foundation for collaborative 3D design and industrial digital twin workflows.
  name: NVIDIA Omniverse
- description: RenderMan natively reads USD scenes, making it the primary production renderer for USD-based feature film pipelines.
  name: Pixar RenderMan
json_schemas:
- name: USDLayer
  property_count: 12
  slug: aousd-usd-layer
- name: USDPrim
  property_count: 10
  slug: aousd-usd-prim
json_structures:
- name: Alliance for OpenUSD Usd Layer Structure
  property_count: 12
  slug: aousd-usd-layer-structure
- name: Alliance for OpenUSD Usd Prim Structure
  property_count: 10
  slug: aousd-usd-prim-structure
jsonld:
- class_count: 5
  name: Aousd Context
  property_count: 18
  slug: aousd-context
layout: provider
modified: '2026-04-19'
name: Alliance for OpenUSD
nav: Providers
network: true
overview: 'Alliance for OpenUSD is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, Interoperability, Linux Foundation, Metaverse, and OpenUSD.


  The Alliance for OpenUSD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alliance for OpenUSD''s developer surface includes developer portal, documentation, getting-started guide, engineering blog, and 14 more developer resources.'
plans:
- name: Alliance for OpenUSD Plans Pricing
  plan_count: 3
  slug: aousd-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Alliance for OpenUSD Rate Limits
  slug: aousd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Alliance for OpenUSD — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: aousd-jsonschema-spectral-rules
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 27.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 57.3
    catalog_earned_first_party: 0.0
    catalog_gap: 57.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 35.7
  previous_composite: 26.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aousd/aousd-2026-06-20T172036.png
security:
- kind: domain-security
  name: Alliance for OpenUSD Domain Security
  slug: aousd-domain-security
  summary_line: TLSv1.3 · HSTS
slug: aousd
tags:
- 3D
- Interoperability
- Linux Foundation
- Metaverse
- OpenUSD
- Specification
- Standards
- USD
- Visual Effects
use_cases:
- description: Exchange complex animated scenes between DCC tools (Maya, Houdini, Blender, Katana) and render farms using OpenUSD as the common format.
  name: Film and Visual Effects Production
- description: Use OpenUSD as an interchange format between game engines like Unreal Engine and Unity and DCC content creation tools.
  name: Game Development
- description: Share 3D building models, materials, and lighting between architectural design tools and real-time visualization platforms.
  name: Architecture and Design Visualization
- description: Enable interoperability of 3D assets and scenes across XR platforms, spatial computing devices, and virtual world applications.
  name: Metaverse and XR
- description: Represent complex mechanical assemblies and simulation environments for industrial digital twin applications using USD schemas.
  name: Industrial Digital Twins
website: https://aousd.org
---
