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
    openapi_examples: documented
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
  score: 2.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Blender Python API (bpy) provides Python access to Blender's internal data, operators, and UI components. It enables developers to automate tasks, create addons, build custom tools, manipulate sce
  name: Blender Python API
  slug: blender-python-api
- description: The Blender Extensions Platform (extensions.blender.org) provides a curated repository of addons, themes, and node presets for Blender. The platform supports structured addon packaging, versioning, an
  name: Blender Extensions Platform
  slug: blender-extensions
artifact_total: 33
common:
- group: design
  href: https://artifacts.apis.io/blender/rules/blender-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/blender-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blender/rules/blender-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/blender-jsonschema-spectral-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://developer.blender.org/docs/handbook/bug_reports/vulnerability_reports/
- group: auth
  href: https://artifacts.apis.io/blender/well-known/blender-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blender-security.txt
- group: auth
  href: https://artifacts.apis.io/blender/well-known/blender-opendata-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blender-opendata-security.txt
- group: auth
  href: https://artifacts.apis.io/blender/well-known/blender-extensions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blender-extensions-security.txt
- group: auth
  href: https://artifacts.apis.io/blender/well-known/blender-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blender-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/blender/well-known/blender-developer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blender-developer-security.txt
- group: agent
  href: https://artifacts.apis.io/blender/well-known/blender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blender-well-known.yml
- group: other
  href: https://artifacts.apis.io/blender/hosts/blender-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blender-hosts.yml
- group: build
  href: https://artifacts.apis.io/blender/integrations/blender-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/blender-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/blender/vendors/blender-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blender-vendors.yml
- group: build
  href: https://artifacts.apis.io/blender/packages/blender-packages.yml
  title: ''
  type: SDKs
  url: packages/blender-packages.yml
- group: build
  href: https://artifacts.apis.io/blender/packages/blender-packages.yml
  title: ''
  type: Packages
  url: packages/blender-packages.yml
- group: auth
  href: https://artifacts.apis.io/blender/security/blender-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blender-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/blender/plans/blender-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/blender-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/blender/rate-limits/blender-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/blender-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/blender/finops/blender-finops.yml
  title: ''
  type: FinOps
  url: finops/blender-finops.yml
- group: auth
  href: https://artifacts.apis.io/blender/security/blender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blender-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/blender-foundation
- group: company
  title: ''
  type: Website
  url: https://www.blender.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.blender.org/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.blender.org/api/current/info_quickstart.html
- group: operate
  title: ''
  type: Community
  url: https://www.blender.org/community/
- group: operate
  title: ''
  type: Support
  url: https://www.blender.org/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/blender
- group: build
  title: ''
  type: GitHub
  url: https://github.com/blender/blender
- group: company
  title: ''
  type: Blog
  url: https://www.blender.org/news/
- group: learn
  title: ''
  type: Training
  url: https://www.blender.org/training/
- group: operate
  title: ''
  type: FAQ
  url: https://www.blender.org/support/faq/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://developer.blender.org/docs/release_notes/
- group: commercial
  title: GPL-2.0-or-later
  type: License
  url: https://www.blender.org/about/license/
- group: start
  title: ''
  type: PackageRegistry
  url: https://extensions.blender.org
- group: design
  href: https://artifacts.apis.io/blender/rules/blender-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/blender-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/blender/vocabulary/blender-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/blender-vocabulary.yaml
- group: commercial
  href: https://artifacts.apis.io/blender/terms/blender-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/blender-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/blender/data-license/blender-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/blender-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: Blender's website returns a bot‑challenge (403) and its documentation pages provide only HTML without OpenAPI/GraphQL specs.
  evidence:
  - status: 403
    url: https://www.blender.org/
  reason: js-rendered-docs
  state: unreadable
created: '2024-01-01'
description: Blender is the free and open source 3D creation suite supporting the entirety of the 3D pipeline including modeling, rigging, animation, simulation, rendering, compositing, motion tracking, video editing, and game creation. Blender's Python API provides extensive scripting capabilities for automation, tool development, and addon creation, enabling developers to extend Blender with custom functionality. The project is governed by the Blender Foundation and maintained at blender.org.
examples:
- key_count: 11
  name: Blender Addon Manifest Example
  slug: blender-addon-manifest-example
- key_count: 6
  name: Blender Bpy Operator Example
  slug: blender-bpy-operator-example
features:
- description: The bpy module provides access to Blender's internal data model, allowing Python scripts to create, read, update, and delete scene objects, materials, animations, constraints, and render settings.
  name: Python Scripting (bpy)
- description: Blender's operator system allows Python developers to create custom operators (commands) accessible from menus, panels, keyboard shortcuts, and scripts.
  name: Operator Framework
- description: Blender addons are Python packages extending functionality across modeling, rigging, animation, rendering, import/export, and UI. Distributed via the Extensions Platform or bundled directly.
  name: Addon Development
- description: Geometry Nodes and Shader Nodes provide visual programming for procedural modeling and materials, scriptable via the Python API.
  name: Node Groups and Geometry Nodes
- description: Python API integrates with Blender's Cycles and EEVEE render engines for batch rendering, render farm integration, and custom render pipeline control.
  name: Render Pipeline Integration
- description: Blender can be invoked headlessly via CLI for batch rendering, script execution, and pipeline automation without a GUI.
  name: Command-Line Interface
- description: Blender 3.x+ includes an asset library system with Python API support for managing and accessing reusable 3D assets across projects.
  name: Asset Library System
finops:
- has_sources: false
  method: generated
  name: Blender Finops
  primary_unit: request
  service_category: API
  slug: blender-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/blender.png
integrations:
- description: Blender's built-in path-tracing render engine with Python API access for controlling render settings, passes, and denoising.
  name: Cycles X Render Engine
- description: Blender supports import and export of Pixar USD scenes, enabling pipeline integration with VFX and game development workflows.
  name: USD (Universal Scene Description)
- description: Blender has built-in glTF 2.0 import/export support with Python API access, enabling web, AR/VR, and game engine pipelines.
  name: glTF 2.0
- description: Blender supports OpenVDB for volumetric simulation and rendering, with Python API access to volume data and simulation parameters.
  name: OpenVDB
- description: Blender integrates with OpenColorIO for ACES and professional color pipeline support in VFX productions.
  name: ACES Color Management
json_schemas:
- name: Blender Addon Manifest
  property_count: 12
  slug: blender-addon-manifest
- name: Blender bpy Operator
  property_count: 6
  slug: blender-bpy-operator
json_structures:
- name: Blender Addon Manifest Structure
  property_count: 0
  slug: blender-addon-manifest-structure
- name: Blender Bpy Operator Structure
  property_count: 0
  slug: blender-bpy-operator-structure
jsonld:
- class_count: 11
  name: Blender Context
  property_count: 0
  slug: blender-context
layout: provider
modified: '2026-04-21'
name: Blender
nav: Providers
network: true
overview: 'Blender is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, Animation, Game Development, Modeling, and Open Source.


  The Blender catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Blender''s developer surface includes documentation, getting-started guide, support, GitHub presence, engineering blog, training material, FAQ, and 30 more developer resources.'
plans:
- name: Blender Plans Pricing
  plan_count: 3
  slug: blender-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Blender Rate Limits
  slug: blender-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Blender — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: blender-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 5
  extends: []
  name: Blender API Rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 5
  slug: blender-spectral-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 34.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 23.5
    contract_quality: 34.8
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 35.7
  previous_composite: 35.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/blender/blender-2026-06-20T173348.png
security:
- kind: domain-security
  name: Blender Domain Security
  slug: blender-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Blender Vulnerability Disclosure
  slug: blender-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: blender
tags:
- 3D
- Animation
- Game Development
- Modeling
- Open Source
- Python
- Rendering
- VFX
use_cases:
- description: VFX and animation studios automate Blender production pipelines using Python scripts for batch rendering, asset processing, and scene assembly.
  name: Pipeline Automation
- description: Developers create custom tools and plugins extending Blender's functionality for modeling, rigging, simulation, and export workflows.
  name: Addon Development
- description: Blender is used for headless server-side rendering via CLI and Python scripts in cloud rendering pipelines and automated content generation workflows.
  name: Headless Rendering
- description: Python scripts and Geometry Nodes enable procedural generation of 3D assets for games, VFX, and architectural visualization.
  name: Procedural Content Generation
- description: Universities, research labs, and educators use Blender's Python API for 3D visualization, scientific rendering, and computer graphics research.
  name: Education and Research
website: https://www.blender.org/
---
