---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: Digital intake, consent, and clinical questionnaire capture - logic-driven interviews customized per patient and delivered as mobile intake in 20+ languages. Completed intake, consent, and patient-rep
  name: Phreesia Intake & Forms API
  provenance: modeled
  slug: phreesia-intake-forms-api
- description: Bidirectional patient registration and demographic data exchange - verify and update patient identity, contact, and demographic fields and write them back to the EHR/PM system of record. Modeled on HL
  name: Phreesia Registration & Demographics API
  provenance: modeled
  slug: phreesia-registration-demographics-api
- description: Appointment scheduling, reminders, and contactless mobile/kiosk check-in, driving arrival status back into the practice management system. Modeled on HL7v2 SIU and FHIR Appointment/Schedule/Slot flows
  name: Phreesia Scheduling & Appointments API
  provenance: modeled
  slug: phreesia-scheduling-appointments-api
- description: Real-time insurance eligibility and benefits verification at or before check-in, returning coverage, copay, and patient-responsibility estimates. Modeled on X12 270/271 eligibility and FHIR Coverage/C
  name: Phreesia Insurance Eligibility Verification API
  provenance: modeled
  slug: phreesia-eligibility-verification-api
- description: Patient payments, card-on-file, copay collection, and payment plans, with real-time payment posting back to the PM/billing system. Endpoints are modeled from published product capability; Phreesia doe
  name: Phreesia Payments API
  provenance: modeled
  slug: phreesia-payments-api
artifact_total: 7
common:
- group: company
  title: ''
  type: Blog
  url: https://www.phreesia.com/articles/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.phreesia.com/articles/feed/
- group: auth
  href: https://artifacts.apis.io/phreesia/security/phreesia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/phreesia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/phreesia/security/phreesia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/phreesia-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phreesia
- group: company
  title: ''
  type: Website
  url: https://www.phreesia.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.phreesia.com/products/integrations/
- group: commercial
  title: ''
  type: Plans
  url: https://www.phreesia.com/pricing/
- group: other
  title: ''
  type: Company
  url: https://www.phreesia.com/company/about-us/
- group: other
  href: https://artifacts.apis.io/phreesia/compliance/phreesia-compliance.yml
  title: ''
  type: Attestations
  url: compliance/phreesia-compliance.yml
created: '2026-07-05'
description: Phreesia is a patient intake, registration, scheduling, payments, and engagement platform for healthcare organizations, powering more than 150 million patient visits annually. It delivers digital check-in, mobile intake and consent forms in 20+ languages, logic-driven patient interviews, real-time insurance eligibility verification, and patient payments, and pushes the resulting data back into the provider's systems of record. Phreesia is not a self-serve public API product - it is an enterprise platform whose integrations are delivered by a dedicated interoperability team using open healthcare standards (HL7v2, FHIR, CCD, CSV) alongside proprietary APIs and data extracts, with bidirectional interfaces into EHR/EMR, PM, HIE, data warehouse, and data lake systems (Epic, athenahealth, eClinicalWorks, NextGen, Oracle Health/Cerner, Veradigm, Meditech, ModMed, and more). There is no publicly documented developer portal, API reference, or self-service key registration as of this
  writing; the API surface below is modeled from Phreesia's published product and integration capabilities, not from public reference documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/phreesia.png
layout: provider
modified: '2026-10-06'
name: Phreesia
nav: Providers
network: true
overview: 'Phreesia is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Patient Intake, Patient Registration, Patient Engagement, and Scheduling.


  Phreesia''s developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 12.1
      score: 6.4
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.84
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/phreesia/phreesia-2026-09-02T151202.png
security:
- kind: domain-security
  name: Phreesia Domain Security
  slug: phreesia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Phreesia Trust Center
  slug: phreesia-trust-center
  summary_line: SOC 2, PCI DSS
slug: phreesia
tags:
- Healthcare
- Patient Intake
- Patient Registration
- Patient Engagement
- Scheduling
- Payments
- Insurance Eligibility
- HL7
- FHIR
- Interoperability
- EHR Integration
- Partner API
website: https://www.phreesia.com/
---
