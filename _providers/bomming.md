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
  href: https://artifacts.apis.io/bomming/security/bomming-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bomming-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bomming.com
created: '2026-07-17'
description: Zhuhai Boming Vision Technology Co., Ltd. (珠海博明视觉科技有限公司) is a Chinese high-tech industrial machine-vision company founded in September 2016 and headquartered in the Zhuhai High-tech Zone. It develops optical and machine-vision inspection technology for manufacturing quality control, including 3D structured-light sensors, flash measuring instruments (闪测仪), 2D/3D profile measurement systems, PCB back-drill thickness gauges, surface-defect inspection systems, glue-dispensing systems, and an AI deep-learning algorithm platform for automated visual inspection. Its solutions serve the lithium-battery, magnetic-materials, 3C electronics, semiconductor, photovoltaic, metalworking, and pharmaceutical industries. This is a hardware/equipment manufacturer with no public developer or API surface; the profile is retained as a VC-portfolio company lead.
image: https://omo-oss-image1.thefastimg.com/portal-saas/pg2024121318592259454/cms/image/2c8b843a-a42c-43dc-9530-5ee9569be5bf.png?vf=B7gH3s
layout: provider
modified: '2026-07-18'
name: bomming
nav: Providers
network: true
overview: bomming is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Machine Vision, Industrial Inspection, 3D Sensors, and Optical Measurement.
random_paper: 25
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.71
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bomming/bomming-2026-07-25T203550.png
security:
- kind: domain-security
  name: bomming Domain Security
  slug: bomming-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bomming
tags:
- Company
- Machine Vision
- Industrial Inspection
- 3D Sensors
- Optical Measurement
- Computer Vision
- Manufacturing
- Quality Control
- China
website: https://www.bomming.com
---
