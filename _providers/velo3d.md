---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Sapphire family (Sapphire, Sapphire XC, Sapphire 1MZ) of laser powder bed fusion metal 3D printers, using multiple 1-kilowatt lasers to produce large-format support-free parts. Product feature - n
  name: Velo3D Sapphire Printers
  slug: sapphire-printers
- description: Flow print-preparation software with native CAD import for designing and preparing support-free builds, including Flow Developer for engineers to tune process parameters within the Sapphire ecosystem.
  name: Velo3D Flow Print Preparation
  slug: flow-print-prep
- description: The Assure quality-assurance and control system, a real-time dashboard using multi-sensor physics-based detection to validate powder health, chamber atmosphere, optics, and per-layer melt-pool data du
  name: Velo3D Assure Quality Assurance
  slug: assure-qa
- description: The Intelligent Fusion manufacturing process that integrates the Sapphire printers, Flow, and Assure into an end-to-end metal additive-manufacturing workflow. Process technology - no documented public
  name: Velo3D Intelligent Fusion
  slug: intelligent-fusion
artifact_total: 9
collections:
- collection_type: open
  name: Velo3D
  slug: open-velo3d
common:
- group: auth
  href: https://artifacts.apis.io/velo3d/security/velo3d-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/velo3d-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/velo3d
- group: company
  title: ''
  type: Website
  url: https://velo3d.com/
- group: docs
  title: ''
  type: Documentation
  url: https://support.velo3d.com/
- group: commercial
  href: https://artifacts.apis.io/velo3d/plans/velo3d-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/velo3d-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/velo3d/rate-limits/velo3d-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/velo3d-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/velo3d/finops/velo3d-finops.yml
  title: ''
  type: FinOps
  url: finops/velo3d-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://velo3d.com/blogs
created: '2026-06-20'
description: Velo3D builds metal additive-manufacturing systems for aerospace, defense, and energy - the Sapphire family of laser powder bed fusion printers, Flow print-preparation software, the Assure quality-assurance and control system, all powered by the Intelligent Fusion manufacturing process. These are enterprise hardware and software products; Velo3D does not publish a documented public developer API.
finops:
- has_sources: true
  method: generated
  name: Velo3D Finops
  primary_unit: ''
  service_category: Manufacturing
  slug: velo3d-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/velo3d.png
layout: provider
modified: '2026-06-20'
name: Velo3D
nav: Providers
network: true
overview: 'Velo3D publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Sapphire Printers, Flow Print Preparation, Assure Quality Assurance, and 1 more. Tagged areas include 3D Printing, Metal 3D Printing, Laser Powder Bed Fusion, Aerospace, and Defense.


  Velo3D''s developer surface includes documentation, engineering blog, and 6 more developer resources.'
plans:
- name: Velo3D Plans Pricing
  plan_count: 2
  slug: velo3d-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Velo3D Rate Limits
  slug: velo3d-rate-limits
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 17.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 34.0
    catalog_earned_first_party: 0.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/velo3d/velo3d-2026-06-20T200904.png
security:
- kind: domain-security
  name: Velo3D Domain Security
  slug: velo3d-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: velo3d
tags:
- 3D Printing
- Metal 3D Printing
- Laser Powder Bed Fusion
- Aerospace
- Defense
website: https://velo3d.com/
---
