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
  href: https://artifacts.apis.io/medxtmc/security/medxtmc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medxtmc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.medxtmc.net
- group: company
  title: ''
  type: About
  url: https://www.medxtmc.net/Overview.shtml
created: '2026-07-17'
description: MEDx Translational Medicine Co., Ltd (MEDx TMC) is a Suzhou, China based precision medicine company founded in 2013, formerly QIAGEN (Suzhou) Translational Medicine. It is a leading provider of companion diagnostics (CDx) and total precision-medicine solutions, offering pharma services (biomarker discovery, target validation, patient stratification, IVD/CDx R&D and commercialization), clinical testing panels for solid tumors, blood cancers and infectious diseases, and diagnostic products built on IHC, PCR and NGS platforms. MEDx has collaborated with 400+ pharmaceutical and technology partners and holds ISO 13485, ISO 17025, CAP and CNAS accreditations. It is a portfolio company of Qiming Venture Partners. MEDx TMC publishes no public developer API, developer portal, or SDKs; this profile captures company identity for the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/medxtmc.png
layout: provider
modified: '2026-07-20'
name: medxtmc
nav: Providers
network: true
overview: medxtmc is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Precision Medicine, Companion Diagnostics, Molecular Diagnostics, and Biomarkers.
random_paper: 34
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.01
  coverage:
    artifact_dirs: 4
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
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medxtmc/medxtmc-2026-08-07T172418.png
security:
- kind: domain-security
  name: medxtmc Domain Security
  slug: medxtmc-domain-security
  summary_line: TLSv1.2
slug: medxtmc
tags:
- Company
- Precision Medicine
- Companion Diagnostics
- Molecular Diagnostics
- Biomarkers
- Clinical Testing
- Healthcare
- Life Sciences
website: https://www.medxtmc.net
---
