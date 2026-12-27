---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.hillrom.com'', ''status'': 301, ''note'': ''declared website redirects to https://pro.baxter.com/ — a different registrable domain (hillrom.com -> baxter.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- description: Smart hospital beds, ICU beds, med-surg beds, and patient support systems including Centrella, Progressa, and VersaCare platforms. Integrates with hospital IT systems for fall risk monitoring, pressur
  name: Hill-Rom Smart Beds and Patient Support
  slug: hill-rom-smart-beds
- description: Welch Allyn vital signs monitors, otoscopes, ophthalmoscopes, ECG devices, and diagnostic instruments used across primary care, hospitals, and clinics. Connex Spot and Connex Vital Signs Monitors conn
  name: Welch Allyn Vital Signs and Diagnostic Devices
  slug: welch-allyn-vital-signs
- description: Bardy Diagnostics CAM (Carnation Ambulatory Monitor) patch-based ambulatory cardiac monitoring solution for arrhythmia detection, acquired by Hill-Rom in 2021 prior to Baxter's acquisition of Hill-Rom
  name: Bardy Diagnostics Cardiac Monitoring
  slug: bardy-diagnostics-cardiac
- description: 'Hillrom connected care platforms including Voalte clinical communication, nurse call systems, patient engagement, real-time location services, and clinical workflow tools that integrate with hospital '
  name: Hillrom Connected Care and Clinical Workflow
  slug: hillrom-connected-care
artifact_total: 17
common:
- group: auth
  href: https://artifacts.apis.io/hill-rom-holdings/security/hill-rom-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hill-rom-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hillrom.com
- group: other
  title: ''
  type: Parent
  url: https://www.baxter.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hillrom
created: '2026-05-23'
description: 'Hill-Rom Holdings was a global medical technology company best known for its hospital beds, patient support systems, Welch Allyn vital signs monitors, and Bardy Diagnostics cardiac monitoring devices. Hill-Rom was acquired by Baxter International (NYSE: BAX) in December 2021 for $12.4 billion and now operates as Baxter''s Hillrom and Front Line Care segment, continuing to deliver connected care, smart beds, vital signs monitoring, and clinical workflow solutions to hospitals and health systems worldwide.'
features:
- description: 'Hill-Rom Holdings was acquired by Baxter International (NYSE: BAX) in December 2021 in a $12.4 billion all-cash transaction and now operates as Baxter''s Hillrom and Front Line Care segment.'
  name: Acquired by Baxter International
- description: Connected ICU, med-surg, and birthing beds with integrated patient monitoring, fall prevention, pressure injury prevention, and EMR connectivity.
  name: Smart Hospital Beds
- description: Vital signs monitors, physical exam instruments, ECG devices, and connected diagnostic equipment used across hospitals, clinics, and primary care.
  name: Welch Allyn Diagnostic Portfolio
- description: Bardy Diagnostics CAM patch-based ambulatory cardiac monitoring with cloud analytics for arrhythmia detection.
  name: Cardiac Diagnostics
- description: Voalte clinical communication, nurse call, patient engagement, and clinical workflow platforms integrated with hospital EMR and IT systems.
  name: Connected Care and Workflow
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hill-rom-holdings.png
integrations:
- description: Operates as Baxter's Hillrom and Front Line Care segment following the December 2021 acquisition.
  name: Baxter International (Parent)
- description: Welch Allyn Connex devices, Hillrom smart beds, and Voalte communication platforms integrate with Epic, Cerner, Meditech, and other hospital EMRs.
  name: Hospital EMR Systems
- description: Hillrom and Welch Allyn devices participate in Baxter's broader connected device strategy alongside the DeviceBridge platform.
  name: Baxter DeviceBridge
layout: provider
modified: '2026-05-23'
name: Hill-Rom Holdings
nav: Providers
network: true
overview: Hill-Rom Holdings is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Medical Devices, Hospital Beds, Patient Monitoring, and Vital Signs.
random_paper: 25
score:
  band: minimal
  composite: 6.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.7
  coverage:
    artifact_dirs: 5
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
  previous_composite: 6.7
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
screenshot: https://apis.io/screenshots/hill-rom-holdings/hill-rom-holdings-2026-06-20T182736.png
security:
- kind: domain-security
  name: Hill-Rom Holdings Domain Security
  slug: hill-rom-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hill-rom-holdings
tags:
- Healthcare
- Medical Devices
- Hospital Beds
- Patient Monitoring
- Vital Signs
- Connected Care
- Cardiac Diagnostics
use_cases:
- description: Smart beds for ICU, med-surg, and progressive care environments with integrated monitoring and mobility analytics.
  name: Acute Care Hospital Beds
- description: Automated capture and EMR posting of vital signs from Welch Allyn Connex devices at the bedside.
  name: Vital Signs Documentation
- description: Long-duration patch-based ECG monitoring for arrhythmia diagnosis using the Bardy CAM device.
  name: Ambulatory Cardiac Monitoring
- description: Secure mobile messaging, alarm routing, and care team coordination via Voalte across hospital care settings.
  name: Clinical Communication
website: https://www.hillrom.com
---
