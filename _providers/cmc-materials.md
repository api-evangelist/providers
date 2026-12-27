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
api_count: 4
apis:
- description: 'Chemical mechanical planarization (CMP) slurries for semiconductor wafer polishing. CMC slurries cover tungsten, copper, dielectric, barrier metal, and STI applications across leading-edge and legacy '
  name: CMC Materials CMP Slurries
  slug: cmp-slurries
- description: 'Polyurethane and composite polishing pads engineered for CMP processes across semiconductor fab operations. Used in combination with CMC slurries to achieve target surface flatness and defectivity at '
  name: CMC Materials CMP Polishing Pads
  slug: cmp-polishing-pads
- description: Wood treatment chemicals and preservation solutions sold to industrial customers for utility poles, railroad ties, and construction lumber. Part of the historical CMC Materials portfolio that was carv
  name: CMC Materials Wood Treatment Chemicals
  slug: wood-treatment
- description: Drag reduction agents and pipeline performance chemicals used by oil and gas pipeline operators to improve throughput. Part of the historical CMC Materials portfolio, with the operating business reorg
  name: CMC Materials Pipeline Performance Chemicals
  slug: pipeline-performance
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/cmc-materials/hosts/cmc-materials-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cmc-materials-hosts.yml
- group: other
  href: https://artifacts.apis.io/cmc-materials/vendors/cmc-materials-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cmc-materials-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cmc-materials/security/cmc-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmc-materials-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cmc-materials
- group: company
  title: ''
  type: Website
  url: https://www.cmcmaterials.com/
- group: other
  title: ''
  type: AcquiringCompany
  url: https://www.entegris.com/
created: '2026-05-05'
description: CMC Materials is a global supplier of consumable materials primarily to the semiconductor industry, including chemical mechanical planarization (CMP) slurries and polishing pads. Acquired by Entegris in 2022, CMC's materials portfolio is now part of the Entegris specialty chemicals and CMP solutions business, serving semiconductor manufacturers through advanced materials and process technologies.
features:
- description: Advanced slurries and pads for semiconductor wafer polishing.
  name: Chemical Mechanical Planarization
- description: Process chemicals for semiconductor manufacturing applications.
  name: Specialty Chemicals
- description: Industrial wood preservation chemicals for utility and construction.
  name: Wood Treatment Solutions
- description: Drag reduction agents for oil and gas pipeline operators.
  name: Pipeline Performance
- description: Direct engineering and applications support for semiconductor customers.
  name: Technical Sales Engagement
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cmc-materials.png
integrations:
- description: Acquired CMC Materials in 2022 and integrated CMP and specialty chemicals into Entegris business units.
  name: Entegris
- description: CMC consumables are qualified into Applied Materials, Ebara, and Lam Research CMP tools.
  name: Semiconductor Equipment OEMs
layout: provider
modified: '2026-05-16'
name: CMC Materials
nav: Providers
network: true
overview: CMC Materials is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Semiconductors, Materials, Manufacturing, CMP, and Specialty Chemicals.
random_paper: 34
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.34
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CMC Materials Domain Security
  slug: cmc-materials-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cmc-materials
tags:
- Semiconductors
- Materials
- Manufacturing
- CMP
- Specialty Chemicals
use_cases:
- description: CMP slurries and pads used in logic semiconductor fab production.
  name: Logic Semiconductor CMP
- description: CMP consumables used in DRAM and NAND fabrication.
  name: Memory Semiconductor CMP
- description: Long-life wood preservation for utility infrastructure.
  name: Utility Pole Treatment
- description: Drag reduction additives for crude oil and refined-product pipelines.
  name: Pipeline Throughput Optimization
website: https://www.cmcmaterials.com/
---
