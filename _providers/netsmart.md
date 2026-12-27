---
access_model:
  confidence: low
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 5
apis:
- description: FHIR R4 API enabling patients and authorized applications to access clinical health records from Netsmart provider EHR systems including myAvatar, myEvolv, myUnity, GEHRIMED, and TheraOffice. Implemen
  name: Netsmart CareConnect Provider Patient Access API
  slug: netsmart-careconnect-provider-patient-access-api
- description: FHIR R4 backend service API for system-to-system integration and asynchronous bulk data export from Netsmart provider EHR platforms. Supports population-level data extraction per the HL7 Bulk Data 2.0
  name: Netsmart CareConnect Provider System Access API
  slug: netsmart-careconnect-provider-system-access-api
- description: FHIR R4 API for payer organizations enabling patient-directed access to claims, clinical, and coverage data. Supports 30+ FHIR R4 resources including ExplanationOfBenefit, Coverage, and US Core clinic
  name: Netsmart CareConnect Payer Patient Access API
  slug: netsmart-careconnect-payer-patient-access-api
- description: Publicly accessible FHIR R4 API for discovering healthcare providers, organizations, locations, services, and insurance plans within payer networks. No authentication required. Implements DaVinci PDex
  name: Netsmart CareConnect Payer Provider Directory API
  slug: netsmart-careconnect-payer-provider-directory-api
- description: Public endpoint returning an HL7 FHIR R4 Bundle of Organization and Endpoint resources that describe all available CareConnect service base URLs across Netsmart EHR products. Implements SMART App Laun
  name: Netsmart CareConnect Service Base URLs API
  slug: netsmart-careconnect-service-base-urls-api
artifact_total: 10
common:
- group: auth
  href: https://artifacts.apis.io/netsmart/security/netsmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netsmart-domain-security.yml
- group: commercial
  title: Plans
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/netsmart/refs/heads/main/plans/netsmart-plans-pricing.yml
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/netsmart/refs/heads/main/rate-limits/netsmart-rate-limits.yml
- group: commercial
  title: FinOps
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/netsmart/refs/heads/main/finops/netsmart-finops.yml
- group: docs
  title: Documentation
  type: Documentation
  url: https://careconnect.netsmartcloud.com/docs/
- group: start
  title: Developer Portal
  type: Portal
  url: https://careconnect.netsmartcloud.com/
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://careconnect.netsmartcloud.com/docs/getting-started/registration/index.html
- group: auth
  title: Authentication
  type: Authentication
  url: https://careconnect.netsmartcloud.com/docs/certified/authorization/index.html
- group: start
  title: Sandbox
  type: Sandbox
  url: https://fhirtest.netsmartcloud.com/developers
- group: start
  title: Production Developer Console
  type: Portal
  url: https://fhir.netsmartcloud.com/developers
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://oauthtest.netsmartcloud.com/terms
- group: commercial
  title: CareConnect Terms of Service
  type: TermsOfService
  url: https://careconnect.netsmartcloud.com/terms-of-service/index.html
- group: learn
  title: Tutorials
  type: Tutorials
  url: https://careconnect.netsmartcloud.com/docs/tutorials/index.html
- group: learn
  title: Postman Tutorial
  type: Tutorials
  url: https://careconnect-dev.netsmartdev.com/docs/tutorials/testing-fhir-patient-access-apis-with-postman/index.html
- group: operate
  title: Information Sharing Contact
  type: Contact
  url: https://www.ntst.com/lp/information-sharing
- group: company
  title: Netsmart Website
  type: Website
  url: https://www.ntst.com/
- group: company
  title: Blog
  type: Blog
  url: https://www.ntst.com/blog
- group: commercial
  href: https://artifacts.apis.io/netsmart/terms/netsmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/netsmart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/netsmart/eligibility/netsmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/netsmart-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/netsmart/data-license/netsmart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/netsmart-data-license.yml
created: '2026-06-13'
description: Netsmart is a healthcare IT platform provider serving behavioral health, post-acute care, and human services organizations. Its CareConnect integration platform exposes FHIR R4 REST APIs for EHR data access, care coordination, analytics, and interoperability across care settings. APIs support Patient Access, System Access (bulk data), Provider Directory, and General Purpose FHIR R4/STU3 resources across Netsmart EHR products including myAvatar, myEvolv, myUnity, GEHRIMED, and TheraOffice.
finops:
- has_sources: false
  method: generated
  name: Netsmart Finops
  primary_unit: ''
  service_category: ''
  slug: netsmart-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netsmart.png
jsonld:
- class_count: 36
  name: Netsmart Context
  property_count: 19
  slug: netsmart-context
layout: provider
modified: '2026-06-13'
name: Netsmart
nav: Providers
network: true
overview: 'Netsmart is listed with 5 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Healthcare IT, Electronic Health Records, FHIR, Behavioral Health, and Post-Acute Care.


  The Netsmart catalog on APIs.io includes 1 JSON-LD context.


  Netsmart''s developer surface includes documentation, developer portal, getting-started guide, authentication, sandbox, engineering blog, and 14 more developer resources.'
plans:
- name: Netsmart Plans Pricing
  plan_count: 2
  slug: netsmart-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Netsmart Rate Limits
  slug: netsmart-rate-limits
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.14
      facet: regulatory
      mean: 12.1
      score: 13.0
      weight: 0.15
    base: 29.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.19
  coverage:
    artifact_dirs: 13
    catalog_earned: 56.0
    catalog_earned_first_party: 0.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 17.5
    developer_ergonomics: 51.2
    discoverability: 71.4
    operational_transparency: 7.1
  previous_composite: 29.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netsmart/netsmart-2026-06-20T190207.png
security:
- kind: domain-security
  name: Netsmart Domain Security
  slug: netsmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: netsmart
tags:
- Healthcare IT
- Electronic Health Records
- FHIR
- Behavioral Health
- Post-Acute Care
- Human Services
- Interoperability
- HL7
- Care Coordination
- Mental Health
website: https://www.ntst.com/
---
