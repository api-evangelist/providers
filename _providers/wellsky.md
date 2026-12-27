---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    auth_clarity: bearer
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 4
apis:
- description: Integration hub API for WellSky's CareTend home infusion and specialty pharmacy platform, providing programmatic access to patient management, billing authorizations, clinical visits, inventory, purch
  name: WellSky CareTend API
  slug: caretend-api
- description: FHIR R4-compliant API built on the US Core Implementation Guide, providing read access to patient health data including demographics, conditions, medications, lab results, care plans, and clinical doc
  name: WellSky FHIR API
  slug: fhir-api
- description: FHIR R4 interoperability API for EHR partners integrating with WellSky's Consolo hospice and palliative care platform, supporting patient demographics, care plans, medication requests, observations, e
  name: WellSky Hospice and Palliative API
  slug: hospice-palliative-api
- description: FHIR-compliant API for WellSky Personal Care software platform enabling data integration and interoperability for home care agencies, built on OAuth 2.0 client credentials flow for scheduling, care wo
  name: WellSky Personal Care Connect API
  slug: personal-care-connect-api
artifact_total: 9
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://wellsky.com/feed/
- group: company
  title: ''
  type: Website
  url: https://www.wellsky.com/
- group: auth
  href: https://artifacts.apis.io/wellsky/security/wellsky-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellsky-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://wellsky.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://wellsky.com/support/
- group: commercial
  href: https://artifacts.apis.io/wellsky/plans/wellsky-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wellsky-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wellsky/rate-limits/wellsky-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wellsky-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wellsky/finops/wellsky-finops.yml
  title: ''
  type: FinOps
  url: finops/wellsky-finops.yml
- group: commercial
  href: https://artifacts.apis.io/wellsky/terms/wellsky-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wellsky-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wellsky/eligibility/wellsky-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wellsky-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wellsky/data-license/wellsky-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wellsky-data-license.yml
created: '2026-06-13'
description: WellSky provides care coordination and home health software with REST APIs for managing patient referrals, authorizations, visit scheduling, clinical documentation, and billing workflows across home health, hospice, palliative care, personal care, and specialty pharmacy settings.
finops:
- has_sources: false
  method: generated
  name: WellSky Finops
  primary_unit: ''
  service_category: ''
  slug: wellsky-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wellsky.png
jsonld:
- class_count: 39
  name: Wellsky Context
  property_count: 5
  slug: wellsky-context
layout: provider
modified: '2026-10-06'
name: WellSky
nav: Providers
network: true
overview: 'WellSky is listed with 4 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare, Home Care, Hospice, Care Coordination, and FHIR.


  The WellSky catalog on APIs.io includes 1 JSON-LD context.


  WellSky''s developer surface includes engineering blog, support, and 9 more developer resources.'
plans:
- name: WellSky Plans Pricing
  plan_count: 4
  slug: wellsky-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: WellSky Rate Limits
  slug: wellsky-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 12.1
      score: 13.9
      weight: 0.15
    base: 21.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.77
  coverage:
    artifact_dirs: 13
    catalog_earned: 54.0
    catalog_earned_first_party: 0.0
    catalog_gap: 61.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 27.9
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 21.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wellsky/wellsky-2026-06-20T201350.png
security:
- kind: domain-security
  name: WellSky Domain Security
  slug: wellsky-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellsky
tags:
- Healthcare
- Home Care
- Hospice
- Care Coordination
- FHIR
- Clinical Documentation
- Billing
- Electronic Health Records
website: https://www.wellsky.com/
---
