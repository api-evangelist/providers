---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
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
- description: 'Modeled resource for enrolling and managing monitored patients on the Biobeat patient management platform - create, list, and update patient records, assign devices, and set per-patient alarm limits. '
  name: Biobeat Patients API
  slug: biobeat-patients-api
- description: Modeled resource for provisioning and managing Biobeat wearable devices - the disposable chest-monitor and the reusable wrist-monitor - including registration, assignment to a patient, and status/batt
  name: Biobeat Devices API
  slug: biobeat-devices-api
- description: Modeled resource for retrieving continuous vital-sign readings collected by Biobeat wearables - cuffless blood pressure, pulse rate, respiratory rate, blood oxygen saturation, temperature, stroke volu
  name: Biobeat Vital Signs Measurements API
  slug: biobeat-measurements-api
- description: Modeled resource for the alerts Biobeat raises when a patient's readings cross configured alarm limits or its health-AI flags early deterioration. Covers listing active alerts and per-patient threshol
  name: Biobeat Alerts API
  slug: biobeat-alerts-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/biobeat/security/biobeat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biobeat-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://il.linkedin.com/company/biobeat-ltd.
- group: company
  title: ''
  type: Website
  url: https://www.bio-beat.com/
- group: start
  title: ''
  type: Portal
  url: https://remote-monitoring.us.bio-beat.cloud/
- group: commercial
  href: https://artifacts.apis.io/biobeat/plans/biobeat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/biobeat-plans-pricing.yml
created: '2026-07-05'
description: Biobeat Technologies is an Israeli med-tech company whose remote patient monitoring (RPM) health-AI platform pairs a disposable short-term chest-monitor and a reusable long-term wrist-monitor - both using a photoplethysmography (PPG) sensor - to continuously track up to 13 vital signs, including FDA-cleared cuffless blood pressure, pulse rate, respiratory rate, blood oxygen saturation, temperature, stroke volume, cardiac output, and one-lead ECG (chest-monitor). Readings stream to Biobeat's HIPAA- and GDPR-compliant, cloud-based patient management platform, where clinicians view real-time data, trends, and configurable alerts. Biobeat offers programmatic data access and EMR/EHR integration as a paid add-on for hospitals, health systems, and research partners; there is no publicly documented self-serve developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/biobeat.png
layout: provider
modified: '2026-07-05'
name: Biobeat
nav: Providers
network: true
overview: 'Biobeat is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Remote Patient Monitoring, RPM, Wearables, Vital Signs, and Cuffless Blood Pressure.


  Biobeat''s developer surface includes developer portal and 4 more developer resources.'
plans:
- name: Biobeat Plans Pricing
  plan_count: 2
  slug: biobeat-plans-pricing
random_paper: 6
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 9.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.32
  coverage:
    artifact_dirs: 5
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 71.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.3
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
screenshot: https://apis.io/screenshots/biobeat/biobeat-2026-07-25T203024.png
security:
- kind: domain-security
  name: Biobeat Domain Security
  slug: biobeat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: biobeat
tags:
- Remote Patient Monitoring
- RPM
- Wearables
- Vital Signs
- Cuffless Blood Pressure
- Digital Health
- Medical Devices
- PPG
website: https://www.bio-beat.com/
---
