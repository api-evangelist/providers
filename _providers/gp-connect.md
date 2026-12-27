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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: GP Connect Agentic Access
  operation_count: 14
  slug: gp-connect-agentic-access
  summary_line: 14 operations · 4 acting
api_count: 5
apis:
- description: Retrieve unstructured documents (e.g. scanned letters, attachments) from a patient's GP practice record. Complements the structured access API for cases where clinical information is held as binary do
  name: GP Connect Access Document FHIR API
  slug: access-document-fhir
- description: Send a PDF consultation summary or clinical document to a patient's registered GP practice. Used when a patient is seen in a non-GP setting (out-of-hours, community pharmacy, urgent care centre) and t
  name: GP Connect Send Document FHIR API
  slug: send-document-fhir
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The Appointment API from GP Connect — 2 operation(s) for appointment.
  name: GP Connect Appointment API
  slug: gp-connect-appointment-api
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The Documents API from GP Connect — 2 operation(s) for documents.
  name: GP Connect Documents API
  slug: gp-connect-documents-api
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The FHIR API from GP Connect — 1 operation(s) for fhir.
  name: GP Connect FHIR API
  slug: gp-connect-fhir-api
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The Meta API from GP Connect — 1 operation(s) for meta.
  name: GP Connect Meta API
  slug: gp-connect-meta-api
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The Patient API from GP Connect — 4 operation(s) for patient.
  name: GP Connect Patient API
  slug: gp-connect-patient-api
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The Slot API from GP Connect — 1 operation(s) for slot.
  name: GP Connect Slot API
  slug: gp-connect-slot-api
- baseURL: https://sandbox.api.service.nhs.uk/gp-connect-access-record-structured-fhir
  baseurl_source: declared
  description: The Task API from GP Connect — 1 operation(s) for task.
  name: GP Connect Task API
  slug: gp-connect-task-api
artifact_total: 24
collections:
- collection_type: open
  name: gp-connect-access-record-structured-fhir Appointment API
  slug: open-gp-connect-appointment-api
- collection_type: open
  name: gp-connect-access-record-structured-fhir Appointment Documents API
  slug: open-gp-connect-documents-api
- collection_type: open
  name: gp-connect-access-record-structured- Appointment FHIR API
  slug: open-gp-connect-fhir-api
- collection_type: open
  name: gp-connect-access-record-structured-fhir Appointment Meta API
  slug: open-gp-connect-meta-api
- collection_type: open
  name: gp-connect-access-record-structured-fhir Appointment Patient API
  slug: open-gp-connect-patient-api
- collection_type: open
  name: gp-connect-access-record-structured-fhir Appointment Slot API
  slug: open-gp-connect-slot-api
- collection_type: open
  name: gp-connect-access-record-structured-fhir Appointment Task API
  slug: open-gp-connect-task-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nhs.uk/our-policies/terms-and-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.nhs.uk/nhs-app/help/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nhs.uk/nhs-services/vaccine-record/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.nhs.uk/
- group: other
  href: https://artifacts.apis.io/gp-connect/capabilities/gp-connect-capability-edges.yml
  title: GP Connect Business Capability Map
  type: CapabilityMap
  url: capabilities/gp-connect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gp-connect/agentic-access/gp-connect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gp-connect-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/gp-connect/security/gp-connect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gp-connect-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gp-connect/security/gp-connect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gp-connect-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://digital.nhs.uk/services/gp-connect
- group: docs
  title: ''
  type: Documentation
  url: https://digital.nhs.uk/developer/api-catalogue
- group: operate
  title: ''
  type: HelpAndSupport
  url: https://digital.nhs.uk/developer/help-and-support
- group: start
  title: ''
  type: Signup
  url: https://digital.nhs.uk/services/gp-connect/develop-gp-connect-services/specifications-for-developers
- group: auth
  title: ''
  type: Authentication
  url: https://digital.nhs.uk/developer/guides-and-documentation/security-and-authorisation/user-restricted-restful-apis-nhs-login-separate-authentication-and-authorisation
- group: start
  title: ''
  type: GettingStarted
  url: https://digital.nhs.uk/services/gp-connect/develop-gp-connect-services/specifications-for-developers
- group: build
  title: ''
  type: GitHub
  url: https://github.com/NHSDigital
- group: other
  title: ''
  type: Standards
  url: https://standards.nhs.uk/published-standards/gp-connect-access-record-structured-fhir-api
- group: start
  title: ''
  type: Sandbox
  url: https://orange.testlab.nhs.uk/
- group: other
  title: ''
  type: ServiceLevel
  url: https://digital.nhs.uk/developer/guides-and-documentation/reference-guide#service-levels
- group: other
  title: ''
  type: NetworkAccess
  url: https://digital.nhs.uk/developer/guides-and-documentation/network-access-for-apis
- group: build
  title: ''
  type: ClinicalSafety
  url: https://digital.nhs.uk/services/clinical-safety
- group: commercial
  href: https://artifacts.apis.io/gp-connect/plans/gp-connect-plans.yml
  title: ''
  type: Plans
  url: plans/gp-connect-plans.yml
- group: operate
  href: https://artifacts.apis.io/gp-connect/rate-limits/gp-connect-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gp-connect-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gp-connect/finops/gp-connect-finops.yml
  title: ''
  type: FinOps
  url: finops/gp-connect-finops.yml
created: '2026-06-13'
description: GP Connect is a national NHS England interoperability programme that enables authorised clinical and patient-facing systems to securely access and update patient records held in GP principal clinical systems (EMIS Web, SystmOne, Vision). The programme exposes a suite of FHIR-based REST APIs spanning structured clinical record access (medications, allergies, immunisations, consultations, problems, investigations), unstructured document retrieval, appointment management, document sending, record updating, and patient-facing services for patients to view their own records, manage repeat prescriptions, and book appointments via the NHS App. Clinical system APIs are mediated through the Spine Security Proxy (SSP) over HSCN; patient-facing APIs use NHS login OpenID Connect at P9 identity verification. Access requires NHS England onboarding, an approved clinical use case, information governance compliance, and a clinical safety officer holding DCB0129 and DCB0160 certification. The
  service is funded by NHS England at no direct API cost to consuming organisations.
finops:
- has_sources: true
  method: generated
  name: GP Connect Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: gp-connect-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/gp-connect.png
jsonld:
- class_count: 0
  name: Gp Connect Context
  property_count: 0
  slug: gp-connect
layout: provider
modified: '2026-06-13'
name: GP Connect
nav: Providers
network: true
overview: 'GP Connect publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Appointment API, Documents API, FHIR API, and 6 more. Tagged areas include NHS, FHIR, Healthcare, GP Records, and Appointments.


  The GP Connect catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GP Connect''s developer surface includes support, developer portal, documentation, signup flow, authentication, getting-started guide, GitHub presence, and 16 more developer resources.'
plans:
- name: GP Connect Plans
  plan_count: 3
  slug: gp-connect-plans
random_paper: 6
rate_limits:
- limit_count: 3
  name: GP Connect Rate Limits
  slug: gp-connect-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: GP Connect API Rules
  rule_count: 49
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 3
  slug: gp-connect-rules
score:
  band: developing
  composite: 44.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 12.1
      score: 24.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.34
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.5
    catalog_earned_first_party: 0.0
    catalog_gap: 59.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 52.6
    developer_ergonomics: 58.1
    discoverability: 71.4
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 44.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 71.4
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gp-connect/gp-connect-2026-07-25T220156.png
security:
- kind: domain-security
  name: GP Connect Domain Security
  slug: gp-connect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: GP Connect Vulnerability Disclosure
  slug: gp-connect-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: gp-connect
tags:
- NHS
- FHIR
- Healthcare
- GP Records
- Appointments
- Prescriptions
- Interoperability
- United Kingdom
- Patient Records
- Electronic Health Records
- FHIR STU3
website: https://www.nhs.uk/
---
