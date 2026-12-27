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
api_count: 5
apis:
- description: Industry-standard finite element analysis suite covering Abaqus/Standard, Abaqus/Explicit, Abaqus/CAE, Abaqus Multiphysics, CAD Associative Interface, Composites Modeler, and Czone. Automation and int
  name: SIMULIA Abaqus
  slug: abaqus
- description: '3D electromagnetic analysis software for antenna and filter design, EMC/EMI, bioelectromagnetics, electrical machines, and high-power thermal effects. Combines FIT, FEM, and integral-equation solvers '
  name: SIMULIA CST Studio Suite
  slug: cst-studio-suite
- description: Process automation and design optimization framework that chains simulation tools into workflows and runs Design of Experiments, optimization, and Six Sigma studies across SIMULIA and third-party solv
  name: SIMULIA Isight
  slug: isight
- description: Durability and fatigue analysis software for advanced multi-axial strain-based fatigue, integrated with Abaqus and other FEA solvers for life prediction of metals, composites, and elastomers.
  name: SIMULIA fe-safe
  slug: fe-safe
- description: Topology, shape, sizing, and bead optimization for structural and flow problems, layered on top of Abaqus and other commercial solvers.
  name: SIMULIA Tosca
  slug: tosca
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/simulia/plans/simulia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/simulia-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/simulia/rate-limits/simulia-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/simulia-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/simulia/finops/simulia-finops.yml
  title: ''
  type: FinOps
  url: finops/simulia-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.3ds.com/brands/simulia/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.3ds.com/feed.xml
- group: auth
  href: https://artifacts.apis.io/simulia/security/simulia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/simulia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/simulia/security/simulia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/simulia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.3ds.com/products-services/simulia/
- group: other
  title: Dassault Systemes (parent company)
  type: Parent
  url: https://www.3ds.com/
- group: operate
  title: 3DEXPERIENCE / SIMULIA user communities
  type: Community
  url: https://community.3ds.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.3ds.com/HelpProductsDS.aspx
- group: learn
  title: ''
  type: Training
  url: https://www.3ds.com/products-services/simulia/training/
- group: operate
  title: ''
  type: Support
  url: https://www.3ds.com/support/
- group: other
  title: ''
  type: Events
  url: https://www.3ds.com/events/
- group: other
  title: ''
  type: ChampionsProgram
  url: https://www.3ds.com/products-services/simulia/champions/
- group: other
  href: https://artifacts.apis.io/simulia/compliance/simulia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/simulia-compliance.yml
created: '2026-05-23'
description: SIMULIA is Dassault Systemes' multidisciplinary simulation portfolio for evaluating product performance, reliability, and safety before physical prototyping. The product family includes Abaqus (nonlinear FEA), CST Studio Suite (electromagnetics), Isight (process automation and design optimization), fe-safe (durability), Tosca (topology and shape optimization), and additional structural, CFD, multibody, and vibro-acoustics solvers, integrated on the 3DEXPERIENCE platform. Programmatic access is delivered through scripting interfaces (Python for Abaqus, Visual Basic / macros for CST, Java/JavaScript for Isight) rather than a public web API.
finops:
- has_sources: false
  method: generated
  name: SIMULIA (Dassault Systemes) Finops
  primary_unit: ''
  service_category: API
  slug: simulia-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/simulia.png
layout: provider
modified: '2026-10-06'
name: SIMULIA (Dassault Systemes)
nav: Providers
network: true
overview: 'SIMULIA (Dassault Systemes) is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Simulation, FEA, CFD, Electromagnetics, and Optimization.


  SIMULIA (Dassault Systemes)''s developer surface includes engineering blog, documentation, training material, support, and 12 more developer resources.'
plans:
- name: SIMULIA (Dassault Systemes) Plans Pricing
  plan_count: 1
  slug: simulia-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 2
  name: SIMULIA (Dassault Systemes) Rate Limits
  slug: simulia-rate-limits
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.8
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 0.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 78.6
    operational_transparency: 4.8
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/simulia/simulia-2026-06-20T193942.png
security:
- kind: domain-security
  name: SIMULIA (Dassault Systemes) Domain Security
  slug: simulia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SIMULIA (Dassault Systemes) Trust Center
  slug: simulia-trust-center
  summary_line: ISO 27001, GDPR
slug: simulia
tags:
- Simulation
- FEA
- CFD
- Electromagnetics
- Optimization
- Engineering
- Dassault Systemes
- 3DEXPERIENCE
website: https://www.3ds.com/products-services/simulia/
---
