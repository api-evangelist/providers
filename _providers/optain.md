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
  href: https://artifacts.apis.io/optain/security/optain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optainhealth.com/us/
- group: company
  title: ''
  type: About
  url: https://www.optainhealth.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optainhealth.com/privacy
- group: other
  href: https://artifacts.apis.io/optain/privacy/optain-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/optain-privacy-policy.yml
created: '2026-07-17'
description: Optain (Optain Health) is a healthcare technology company delivering AI-powered retinal imaging and oculomics for early, non-invasive detection of chronic disease at the point of care. Its platform pairs the FDA 510(k)-cleared Resolve robotic fundus camera and Eyetelligence Assure Software as a Medical Device (SaMD) with teleophthalmology grading to screen for diabetic retinopathy, glaucoma, age-related macular degeneration, hypertensive retinopathy and cardiovascular risk in seconds, without dilation. Rooted in Australian-founded Eyetelligence (2019) and research from the Centre for Eye Research Australia, Optain integrates with major EHR systems and returns ICD-10-coded reports, typically same day. Backed by Insight Partners. No public developer API surface is currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/optain.png
layout: provider
modified: '2026-07-20'
name: Optain
nav: Providers
network: true
overview: Optain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Medical Imaging, and Ophthalmology.
random_paper: 11
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.24
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 6.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/optain/optain-2026-08-07T190754.png
security:
- kind: domain-security
  name: Optain Domain Security
  slug: optain-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: optain
tags:
- Company
- Healthcare
- Artificial Intelligence
- Medical Imaging
- Ophthalmology
- Retinal Screening
- Oculomics
- Diagnostics
- Medical Devices
website: https://www.optainhealth.com/us/
---
