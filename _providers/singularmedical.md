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
  href: https://artifacts.apis.io/singularmedical/security/singularmedical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/singularmedical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.singularmedical.net
- group: company
  title: ''
  type: Blog
  url: https://www.singularmedical.net/newscenter/
created: '2026-07-17'
description: Singular Medical (Suzhou Singular Medical Equipment Co., Ltd. / 苏州无双医疗设备有限公司) is a Chinese medical-device company pioneering the domestic research, development, and manufacturing of cardiac rhythm management (CRM) products. It builds China's own implantable cardioverter defibrillators (ICD) and implantable cardiac monitors (ICM) — devices that automatically identify malignant arrhythmias, deliver anti-tachycardia pacing and defibrillation to prevent sudden cardiac death, and provide long-term subcutaneous ECG monitoring for the diagnosis of unexplained syncope, atrial fibrillation, and cryptogenic stroke, with cloud-based event transmission for remote clinical review. Backed by Qiming Venture Partners. This is a medical-device hardware manufacturer with a corporate marketing web presence and no public developer, API, or documentation program at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/singularmedical.png
layout: provider
modified: '2026-07-21'
name: Singular Medical
nav: Providers
network: true
overview: 'Singular Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Medical Technology, Healthcare, and Cardiology.


  Singular Medical''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/singularmedical/singularmedical-2026-09-02T155717.png
security:
- kind: domain-security
  name: Singular Medical Domain Security
  slug: singularmedical-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: singularmedical
tags:
- Company
- Medical Devices
- Medical Technology
- Healthcare
- Cardiology
- Cardiac Rhythm Management
- Implantable Devices
- China
website: https://www.singularmedical.net
---
