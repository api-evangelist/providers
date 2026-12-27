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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/doccla/security/doccla-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doccla-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.doccla.com
- group: auth
  href: https://artifacts.apis.io/doccla/security/doccla-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/doccla-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/doccla/security/doccla-trust-center.yml
  title: ''
  type: Compliance
  url: security/doccla-trust-center.yml
- group: operate
  title: ''
  type: Support
  url: https://www.doccla.com/contact
created: '2026-07-17'
description: Doccla is a UK-founded virtual care platform delivering remote patient monitoring and virtual wards across Europe. It combines pre-configured, Bluetooth-connected medical devices, a patient app, and a clinician dashboard to monitor patients at home, reducing hospital admissions and freeing bed capacity for health systems. The platform integrates bidirectionally with electronic health record (EHR) systems, including Oracle Cerner for the Northwest London Virtual Hospital, and is deployed with NHS trusts and European providers. Doccla holds ISO 27001 and ISO 13485 certifications, UKCA and CE medical-device marks, is GDPR compliant, and is registered with the UK Care Quality Commission (CQC). No public developer API or portal is published at this time; integration is delivered via managed EHR and medical-device connections.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doccla.png
layout: provider
modified: '2026-07-18'
name: Doccla
nav: Providers
network: true
overview: 'Doccla is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Remote Patient Monitoring, Virtual Wards, and Digital Health.


  Doccla''s developer surface includes support and 4 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/doccla/doccla-2026-07-25T212159.png
security:
- kind: domain-security
  name: Doccla Domain Security
  slug: doccla-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Doccla Trust Center
  slug: doccla-trust-center
  summary_line: ISO 27001, ISO 13485, UKCA, CE, GDPR, CQC registered
slug: doccla
tags:
- Company
- Healthcare
- Remote Patient Monitoring
- Virtual Wards
- Digital Health
- Telehealth
- Medical Devices
- EHR Integration
website: https://www.doccla.com
---
