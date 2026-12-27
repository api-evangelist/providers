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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/comsol/security/comsol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/comsol-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.comsol.com
- group: other
  title: ''
  type: Products
  url: https://www.comsol.com/products
- group: docs
  title: ''
  type: Documentation
  url: https://doc.comsol.com
- group: learn
  title: ''
  type: LearningCenter
  url: https://www.comsol.com/support/learning-center
- group: other
  title: ''
  type: APIOverview
  url: https://www.comsol.com/support/learning-center/article/overview-of-the-comsol-api-107912
- group: other
  title: ''
  type: ApplicationBuilder
  url: https://www.comsol.com/application-builder
- group: other
  title: ''
  type: LiveLinkMATLAB
  url: https://www.comsol.com/livelink-for-matlab
- group: other
  title: ''
  type: LiveLinkExcel
  url: https://www.comsol.com/livelink-for-excel
- group: other
  title: ''
  type: LiveLinkSOLIDWORKS
  url: https://www.comsol.com/livelink-for-solidworks
- group: other
  title: ''
  type: LiveLinkInventor
  url: https://www.comsol.com/livelink-for-inventor
- group: other
  title: ''
  type: LiveLinkAutoCAD
  url: https://www.comsol.com/livelink-for-autocad
- group: other
  title: ''
  type: LiveLinkRevit
  url: https://www.comsol.com/livelink-for-revit
- group: other
  title: ''
  type: LiveLinkSolidEdge
  url: https://www.comsol.com/livelink-for-solid-edge
- group: other
  title: ''
  type: COMSOLServer
  url: https://www.comsol.com/comsol-server
- group: other
  title: ''
  type: COMSOLCompiler
  url: https://www.comsol.com/comsol-compiler
- group: commercial
  title: ''
  type: Pricing
  url: https://www.comsol.com/contact
- group: operate
  title: ''
  type: Support
  url: https://www.comsol.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.comsol.com/blogs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/comsol
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/COMSOLMultiphysics
- group: build
  title: ''
  type: GitHub
  url: https://github.com/COMSOL
created: '2026-05-23'
description: COMSOL is a Swedish-American engineering software company best known for COMSOL Multiphysics, a desktop platform for physics-based simulation. The platform exposes a unified COMSOL API that powers the GUI, the Application Builder (Java-based Method Editor), LiveLink for MATLAB, LiveLink for Excel, and the LiveLink family of CAD/CAE interfacing products (SOLIDWORKS, Inventor, AutoCAD, Revit, Solid Edge, CATIA V5, MATLAB, Simulink, Excel). COMSOL is primarily licensed desktop software with web deployment via COMSOL Server and standalone applications via COMSOL Compiler. There is no public web REST API and no public GitHub SDK organization; programmatic surfaces are the Java API, the MATLAB LiveLink interface, and the module-specific LiveLink integrations bundled with the licensed product.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/comsol.png
layout: provider
modified: '2026-05-23'
name: COMSOL
nav: Providers
network: true
overview: 'COMSOL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Simulation, Multiphysics, Engineering, CAE, and CAD.


  COMSOL''s developer surface includes documentation, pricing, support, engineering blog, YouTube channel, GitHub presence, and 16 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 8.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/comsol/comsol-2026-06-20T174837.png
security:
- kind: domain-security
  name: COMSOL Domain Security
  slug: comsol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: comsol
tags:
- Simulation
- Multiphysics
- Engineering
- CAE
- CAD
- Modeling
- Desktop Software
- Scripting
website: https://www.comsol.com
---
