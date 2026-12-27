---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - apis
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
api_count: 3
apis:
- description: Real-time same-day appointment availability and booking capability that lets digital-first and virtual-care partners (telehealth navigators, health plans) hand a patient off to an in-person visit at a
  name: Solv Final Mile API
  provenance: modeled
  slug: solv-health-final-mile-api
- description: 'Interoperable API that powers a custom, white-labeled digital patient-booking experience embedded on a health system or clinic''s own website and mobile app - surfacing real-time local urgent care and '
  name: Solv Booking Widget API
  provenance: modeled
  slug: solv-health-booking-widget-api
- description: Bidirectional interoperability layer that automatically syncs patient demographics, appointment details, and media (insurance cards, ID, consent forms) into a clinic's electronic health record, and sy
  name: Solv EHR Interoperability API
  provenance: modeled
  slug: solv-health-ehr-interoperability-api
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/solv-health/security/solv-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solv-health-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/solvhealth
- group: company
  title: ''
  type: Website
  url: https://www.solvhealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.solvhealth.com/for-providers/integrations
- group: commercial
  href: https://artifacts.apis.io/solv-health/plans/solv-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solv-health-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/solv-health/finops/solv-health-finops.yml
  title: ''
  type: FinOps
  url: finops/solv-health-finops.yml
created: '2026-07-03'
description: Solv Health operates a consumer marketplace (solvhealth.com and the Solv app) for booking same-day urgent care, primary care, and lab appointments, plus a provider-facing platform (scheduling, intake, patient acquisition, reputation management, messaging, payments) sold to clinics and health systems. There is no self-serve public developer API or published API reference on solvhealth.com; API access is gated behind a sales-led partnership. Solv states it exposes "interoperable APIs" that power custom booking experiences on partner websites and apps, a "Final Mile" API/network that lets digital-first and virtual-care partners (e.g. Included Health) hand patients off to real-time same-day appointment availability at Solv's national network of urgent care clinics, and bidirectional EHR interoperability (APIs, HL7, FHIR, and RPA) that syncs patient demographics, appointment status, and documents with systems like Epic, Athena, Cerner, Allscripts, DrChrono, eClinicalWorks, Experity,
  and NextGen. None of these capabilities have a published base URL, endpoint reference, or self-serve API key signup; access is provisioned per partner/clinic inside a commercial contract.
finops:
- has_sources: true
  method: generated
  name: Solv Health Finops
  primary_unit: ''
  service_category: Digital Health / Patient Scheduling Platform
  slug: solv-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/solv-health.png
layout: provider
modified: '2026-07-03'
name: Solv Health
nav: Providers
network: true
overview: 'Solv Health is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Urgent Care, Appointment Booking, EHR Interoperability, and HL7.


  Solv Health''s developer surface includes documentation and 5 more developer resources.'
plans:
- name: Solv Health Plans Pricing
  plan_count: 2
  slug: solv-health-plans-pricing
random_paper: 7
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 8.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 7.6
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
screenshot: https://apis.io/screenshots/solv-health/solv-health-2026-09-02T160142.png
security:
- kind: domain-security
  name: Solv Health Domain Security
  slug: solv-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solv-health
tags:
- Healthcare
- Urgent Care
- Appointment Booking
- EHR Interoperability
- HL7
- FHIR
- Digital Health
website: https://www.solvhealth.com/
---
