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
  href: https://artifacts.apis.io/kanghui-medical/security/kanghui-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kanghui-medical-domain-security.yml
- group: other
  title: Medtronic
  type: ParentCompany
  url: https://apis.io/providers/medtronic/
- group: company
  title: ''
  type: Website
  url: https://en.kanghui-med.com/
created: '2026-07-17'
description: 'Kanghui Medical (Changzhou Kanghui Medical Innovation Co., Ltd.), founded in 1997 and headquartered in Changzhou, Jiangsu Province, China, is an orthopedic medical device manufacturer focused on the R&D and production of trauma and spine implants and instruments, plus professional surgical education and services across China and emerging markets. Formerly China Kanghui Holdings (NYSE: KH), it was acquired by Medtronic in 2012 and now operates as a Medtronic company. This is a corporate/physical-device provider with a public marketing website but no public developer portal, API documentation, or API surface; the profile is maintained as an API Evangelist network company record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kanghui-medical.png
layout: provider
modified: '2026-07-19'
name: Kanghui Medical
nav: Providers
network: true
overview: Kanghui Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Orthopedics, and Trauma.
random_paper: 27
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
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
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kanghui-medical/kanghui-medical-2026-07-25T223449.png
security:
- kind: domain-security
  name: Kanghui Medical Domain Security
  slug: kanghui-medical-domain-security
  summary_line: TLSv1.2 · DMARC
slug: kanghui-medical
tags:
- Company
- Healthcare
- Medical Devices
- Orthopedics
- Trauma
- Spine
- Implants
- Medtronic
- China
website: https://en.kanghui-med.com/
---
