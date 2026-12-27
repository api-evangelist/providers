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
  href: https://artifacts.apis.io/medmotion/security/medmotion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medmotion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medmotion.cn
created: '2026-07-17'
description: 'MedMotion (复动肌骨 / 复动医疗, Shanghai Fudong Medical Management Co.) is a China-based musculoskeletal medical company founded in 2018 in Shanghai, building an integrated orthopedic, rehabilitation, orthotics, and physical-conditioning care model for conservative treatment and pre-/post-surgical recovery of sports and skeletal injuries. It operates three product lines: offline musculoskeletal rehabilitation medical centers, the PhysioCloud cloud service platform, and the NMPA-approved TELEREHAB (悦行) musculoskeletal digital-therapeutics device. It is backed by Qiming Venture Partners (Pre-A lead), TF Capital, and SunMed Capital. As of this enrichment pass MedMotion publishes a patient/clinic-facing marketing site and app backend but no public developer API, OpenAPI specification, SDKs, or developer portal, so no API artifacts were harvested.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medmotion.png
layout: provider
modified: '2026-07-20'
name: medmotion
nav: Providers
network: true
overview: medmotion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical, Rehabilitation, and Orthopedics.
random_paper: 12
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.17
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
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medmotion/medmotion-2026-12-08T230606.png
security:
- kind: domain-security
  name: medmotion Domain Security
  slug: medmotion-domain-security
  summary_line: DMARC
slug: medmotion
tags:
- Company
- Healthcare
- Medical
- Rehabilitation
- Orthopedics
- Digital Therapeutics
- Sports Medicine
- China
website: https://medmotion.cn
---
