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
  href: https://artifacts.apis.io/biotyx-medical/security/biotyx-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biotyx-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.biotyxmed.com/en_index.html
- group: company
  title: ''
  type: About
  url: https://www.biotyxmed.com/en_about.html
- group: company
  title: ''
  type: LinkedIn
  url: https://cn.linkedin.com/company/biotyxmedical
created: '2026-07-17'
description: 'Biotyx Medical (Shenzhen) Co., Ltd. is a medical device company founded in 2019 as a subsidiary of LifeTech Scientific Corporation (HKEX: 01302), headquartered in Shenzhen, China. It develops iron-based bioresorbable vascular scaffolds (the IBS platform) for coronary, peripheral, and congenital cardiovascular disease, and is the only company in the world commercializing iron-based bioresorbable stents. Its products include the IBS Coronary Scaffold, IBS Titan peripheral scaffold, and IBS Angel pulmonary artery scaffold, with NMPA innovative-device approvals, US and Malaysia sales licenses, and CE certification. This is a medical device manufacturer with no public developer, API, or technology-platform surface; it was surfaced as a portfolio company of IDG Capital and added to the API Evangelist network for tracking.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/biotyx-medical.png
layout: provider
modified: '2026-07-18'
name: Biotyx Medical
nav: Providers
network: true
overview: Biotyx Medical is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Devices, Cardiovascular, and Bioresorbable Scaffold.
random_paper: 35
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
screenshot: https://apis.io/screenshots/biotyx-medical/biotyx-medical-2026-07-25T203111.png
security:
- kind: domain-security
  name: Biotyx Medical Domain Security
  slug: biotyx-medical-domain-security
  summary_line: TLSv1.2 · DMARC
slug: biotyx-medical
tags:
- Company
- Healthcare
- Medical Devices
- Cardiovascular
- Bioresorbable Scaffold
- Medical Technology
- Life Sciences
website: https://www.biotyxmed.com/en_index.html
---
