---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 9
apis:
- description: Modern Python API for Maya scripting and plugin development, offering improved performance and a more Pythonic interface compared to API 1.0.
  name: Maya Python API 2.0
  slug: maya-python-api-20
- description: Original Python wrapper for the Maya C++ API providing access to OpenMaya, OpenMayaUI, OpenMayaAnim, OpenMayaFX, OpenMayaRender, and OpenMayaCloth modules.
  name: Maya Python API 1.0
  slug: maya-python-api-10
- description: C++ API for high-performance Maya plugin development, providing low-level access to Maya internals through OpenMaya, OpenMayaUI, OpenMayaAnim, OpenMayaFX, and OpenMayaRender libraries.
  name: Maya C++ API
  slug: maya-c-api
- description: Maya Embedded Language command API for scripting and automating tasks within Maya using the built-in MEL interpreter.
  name: Maya Commands (MEL)
  slug: maya-commands-mel
- description: Python command interface (maya.cmds) providing access to all MEL commands through Python, enabling scripting and automation with Python syntax.
  name: Maya Commands (Python)
  slug: maya-commands-python
- description: Universal Scene Description integration API for Maya, enabling USD stage loading, editing, and interchange within the Maya viewport.
  name: Maya USD API
  slug: maya-usd-api
- description: API for batch rendering and render farm integration, enabling automated rendering workflows and pipeline integration.
  name: Maya Batch Rendering API
  slug: maya-batch-rendering-api
- description: Maya plugin API that replaces the main Maya viewport with a Hydra viewer, enabling custom render delegate integration for viewport rendering.
  name: Maya Hydra API
  slug: maya-hydra-api
- description: Cloud-based API for Maya through Autodesk Platform Services (APS), providing web service integration, OAuth authentication, and cloud workflow capabilities for Maya development.
  name: Autodesk Platform Services - Maya API
  slug: autodesk-platform-services-maya-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/maya/plans/maya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/maya/rate-limits/maya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/maya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/maya/finops/maya-finops.yml
  title: ''
  type: FinOps
  url: finops/maya-finops.yml
- group: start
  title: ''
  type: X-portal
  url: https://www.autodesk.com/developer-network/platform-technologies/maya
- group: operate
  title: ''
  type: X-developer-help-center
  url: https://help.autodesk.com/view/MAYADEV/2026/ENU/
- group: docs
  title: ''
  type: X-documentation
  url: https://help.autodesk.com/view/MAYAUL/2026/ENU/
- group: operate
  title: ''
  type: X-support
  url: https://forums.autodesk.com/t5/maya-forum/bd-p/area-c-autodesk-maya
- group: learn
  title: ''
  type: X-learning
  url: https://area.autodesk.com/maya/
- group: build
  title: ''
  type: X-sdk-download
  url: https://www.autodesk.com/developer-network/platform-technologies/maya
- group: build
  title: ''
  type: X-github
  url: https://github.com/autodesk
- group: build
  title: ''
  type: X-github-developer-network
  url: https://github.com/ADN-DevTech
- group: operate
  title: ''
  type: X-release-notes
  url: https://help.autodesk.com/view/MAYAUL/2026/ENU/?guid=MAYA_RELEASENOTES_2026_RELEASE_NOTES_HTML
- group: other
  title: ''
  type: X-whats-new
  url: https://help.autodesk.com/view/MAYAUL/2026/ENU/?guid=GUID-BAF59B47-E24F-4F87-9B77-ABE78D3F8268
- group: commercial
  title: ''
  type: X-terms-of-service
  url: https://www.autodesk.com/company/terms-of-use/en/general-terms
- group: commercial
  title: ''
  type: X-privacy-policy
  url: https://www.autodesk.com/trust/privacy
- group: company
  title: ''
  type: X-developer-blog
  url: https://blog.autodesk.io/maya-2026-api-update-guide/
- group: other
  title: ''
  type: X-platform-services
  url: https://aps.autodesk.com/
- group: company
  title: ''
  type: X-twitter
  url: https://twitter.com/AdskMaya
- group: build
  title: ''
  type: X-python-libraries
  url: https://help.autodesk.com/view/MAYAUL/2026/ENU/?guid=GUID-49701DA7-9224-424D-93F7-EC1DA779C99C
created: '2024'
description: A collection of APIs for Maya, the popular 3D animation and modeling software developed by Autodesk, providing scripting and plugin development capabilities through Python, C++, MEL, and .NET interfaces.
finops:
- has_sources: false
  method: generated
  name: Maya Finops
  primary_unit: request
  service_category: API
  slug: maya-finops
  template: true
image: https://www.autodesk.com/products/maya/overview
layout: provider
modified: '2026-04-28'
name: Maya
nav: Providers
network: true
overview: Maya is listed with 9 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 3D, Animation, Autodesk, CGI, and Modeling.
plans:
- name: Maya Plans Pricing
  plan_count: 3
  slug: maya-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 5
  name: Maya Rate Limits
  slug: maya-rate-limits
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.3
  coverage:
    artifact_dirs: 5
    catalog_earned: 36.0
    catalog_earned_first_party: 0.0
    catalog_gap: 79.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maya/maya-2026-06-20T185053.png
slug: maya
tags:
- 3D
- Animation
- Autodesk
- CGI
- Modeling
- Rendering
- Scripting
- VFX
website: https://www.autodesk.com/products/maya/overview
---
