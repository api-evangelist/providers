---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Varian Medical Systems Agentic Access
  operation_count: 16
  slug: varian-medical-systems-agentic-access
  summary_line: 16 operations
api_count: 1
apis:
- description: The legacy ARIA Access API provides SOAP and REST access to core ARIA entities including patients, appointments, prescriptions, treatment plans, orders, and administrative data. Deployed on-premise wi
  name: ARIA Access API
  slug: aria-access-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  description: Cancer diagnoses and clinical conditions
  name: Varian Medical Systems Condition API
  slug: varian-medical-systems-condition-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  description: Pathology, imaging, and treatment reports
  name: Varian Medical Systems DiagnosticReport API
  slug: varian-medical-systems-diagnosticreport-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  description: Treatment goals and objectives
  name: Varian Medical Systems Goal API
  slug: varian-medical-systems-goal-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  conformant_ops: 1
  description: FHIR server capability and metadata
  name: Varian Medical Systems Metadata API
  slug: varian-medical-systems-metadata-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  description: Labs, vitals, and clinical measurements
  name: Varian Medical Systems Observation API
  slug: varian-medical-systems-observation-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  description: Oncology patient demographics and identifiers
  name: Varian Medical Systems Patient API
  slug: varian-medical-systems-patient-api
- baseURL: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4
  baseurl_source: declared
  description: Radiation therapy and other clinical procedures
  name: Varian Medical Systems Procedure API
  slug: varian-medical-systems-procedure-api
- baseURL: https://localhost:55051/Gateway/Service.svc
  baseurl_source: declared
  description: Patient allergy and intolerance records
  name: Varian Medical Systems Allergy Intolerance API
  slug: varian-medical-systems-allergy-intolerance-api
- baseURL: https://localhost:55051/Gateway/Service.svc
  baseurl_source: declared
  description: Oncology treatment and care plans
  name: Varian Medical Systems Care plan API
  slug: varian-medical-systems-care-plan-api
- baseURL: https://localhost:55051/Gateway/Service.svc
  baseurl_source: declared
  description: Clinical document management
  name: Varian Medical Systems Document Reference API
  slug: varian-medical-systems-document-reference-api
- baseURL: https://localhost:55051/Gateway/Service.svc
  baseurl_source: declared
  description: Chemotherapy and medication prescriptions
  name: Varian Medical Systems Medication Request API
  slug: varian-medical-systems-medication-request-api
artifact_total: 38
collections:
- collection_type: open
  name: Varian ARIA FHIR API
  slug: open-varian-aria-fhir
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance API
  slug: open-varian-medical-systems-allergyintolerance-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance CarePlan API
  slug: open-varian-medical-systems-careplan-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance Condition API
  slug: open-varian-medical-systems-condition-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance DiagnosticReport API
  slug: open-varian-medical-systems-diagnosticreport-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance DocumentReference API
  slug: open-varian-medical-systems-documentreference-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance Goal API
  slug: open-varian-medical-systems-goal-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance MedicationRequest API
  slug: open-varian-medical-systems-medicationrequest-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance Metadata API
  slug: open-varian-medical-systems-metadata-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance Observation API
  slug: open-varian-medical-systems-observation-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance Patient API
  slug: open-varian-medical-systems-patient-api
- collection_type: open
  name: Varian ARIA FHIR AllergyIntolerance Procedure API
  slug: open-varian-medical-systems-procedure-api
common:
- group: commercial
  href: https://artifacts.apis.io/varian-medical-systems/plans/varian-medical-systems-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/varian-medical-systems-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/varian-medical-systems/rate-limits/varian-medical-systems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/varian-medical-systems-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/varian-medical-systems/finops/varian-medical-systems-finops.yml
  title: ''
  type: FinOps
  url: finops/varian-medical-systems-finops.yml
- group: other
  title: Siemens Healthineers
  type: ParentCompany
  url: https://apis.io/providers/siemens-healthineers/
- group: agent
  href: https://artifacts.apis.io/varian-medical-systems/agentic-access/varian-medical-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/varian-medical-systems-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/varian-medical-systems/security/varian-medical-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/varian-medical-systems-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/varian-medical-systems/authentication/varian-medical-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/varian-medical-systems-authentication.yml
- group: auth
  href: https://artifacts.apis.io/varian-medical-systems/scopes/varian-medical-systems-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/varian-medical-systems-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/varian-medical-systems
- group: start
  title: ARIA FHIR Developer Portal
  type: Portal
  url: https://varian.dynamicfhir.com/varian/basepractice/r4
- group: docs
  title: ARIA FHIR API Documentation
  type: Documentation
  url: https://varian.dynamicfhir.com/varian/basepractice/r4/Home/ApiDocumentation
- group: other
  title: FHIR Capability Statement
  type: CapabilityStatement
  url: https://varian.dynamicfhir.com/fhir/varian/basepractice/r4/metadata
- group: docs
  title: ARIA API Overview
  type: Documentation
  url: https://www.gatewayscripts.com/post/webinars-revisited-a-review-of-aria-apis
- group: other
  title: ARIA Oncology Information System
  type: Product
  url: https://cancercare.siemens-healthineers.com/products/software/digital-oncology/oncology-management-systems/aria-oncology-information-system
- group: company
  title: Varian Website
  type: Website
  url: https://www.varian.com
- group: company
  title: Siemens Healthineers Cancer Care
  type: Website
  url: https://cancercare.siemens-healthineers.com
- group: other
  title: HL7 FHIR Standard
  type: Standards
  url: https://hl7.org/fhir/R4/
- group: other
  title: DICOM Standard
  type: Standards
  url: https://www.dicomstandard.org
created: '2026-05-03'
description: Varian Medical Systems is a leading manufacturer of medical devices and software for treating cancer with radiotherapy, radiosurgery, proton therapy, and brachytherapy. Acquired by Siemens Healthineers in 2021, Varian provides the ARIA Oncology Information System (OIS) and developer APIs enabling integration with clinical workflows, EHR systems, and the broader healthcare ecosystem using HL7, DICOM, and FHIR standards.
examples:
- key_count: 2
  name: Varian Search Conditions Example
  slug: varian-search-conditions-example
- key_count: 2
  name: Varian Search Patients Example
  slug: varian-search-patients-example
finops:
- has_sources: true
  method: generated
  name: Varian Medical Systems Finops
  primary_unit: ''
  service_category: Healthcare
  slug: varian-medical-systems-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/varian-medical-systems.png
json_schemas:
- name: Varian ARIA Patient
  property_count: 10
  slug: varian-patient
json_structures:
- name: Varian Patient Structure
  property_count: 0
  slug: varian-patient-structure
jsonld:
- class_count: 15
  name: Varian Medical Systems Context
  property_count: 20
  slug: varian-medical-systems-context
layout: provider
modified: '2026-05-19'
name: Varian Medical Systems
nav: Providers
network: true
overview: 'Varian Medical Systems publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Condition API, DiagnosticReport API, Goal API, and 9 more. Tagged areas include Healthcare, Oncology, Medical Devices, FHIR, and Radiation Oncology.


  The Varian Medical Systems catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Varian Medical Systems'' developer surface includes authentication, developer portal, documentation, and 15 more developer resources.'
plans:
- name: Varian Medical Systems Plans Pricing
  plan_count: 1
  slug: varian-medical-systems-plans-pricing
press:
- date: ''
  title: Telix Pharmaceuticals Enters Strategic Collaboration with ...
  url: https://telixpharma.com/news-views/telix-pharmaceuticals-enters-strategic-collaboration-with-varian-medical-systems-for-advanced-prostate-imaging/
- date: ''
  title: Varian Medical Systems Invests in COTA, Inc. to Help Drive ...
  url: https://www.prnewswire.com/news-releases/varian-medical-systems-invests-in-cota-inc-to-help-drive-faster-more-accurate-data-driven-cancer-care-301169528.html
- date: ''
  title: Siemens Healthineers completes acquisition of Varian ...
  url: https://www.siemens-healthineers.com/press/releases/varian-closing
- date: ''
  title: Varian Medical Systems
  url: https://www.itnonline.com/company/varian-medical-systems-0
- date: ''
  title: AI-Enabled Radiation Therapy System & 1,000th Patient
  url: https://siteman.wustl.edu/ai-enabled-radiation-therapy-system-at-siteman/
random_paper: 2
rate_limits:
- limit_count: 1
  name: Varian Medical Systems Rate Limits
  slug: varian-medical-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Varian Medical Systems — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: varian-medical-systems-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Varian Medical Systems — varian rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 5
  slug: varian-rules
scopes:
- name: Varian Medical Systems Scopes
  scope_count: 11
  slug: varian-medical-systems-scopes
  summary_line: 11 scopes · authorizationCode
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.61
      facet: regulatory
      mean: 12.1
      score: 22.8
      weight: 0.15
    base: 32.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 65.9
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/varian-medical-systems/varian-medical-systems-2026-06-20T200814.png
security:
- kind: authentication
  name: Varian Medical Systems Authentication
  slug: varian-medical-systems-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Varian Medical Systems Domain Security
  slug: varian-medical-systems-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: varian-medical-systems
tags:
- Healthcare
- Oncology
- Medical Devices
- FHIR
- Radiation Oncology
- Health IT
- Fortune 1000
website: https://www.varian.com
---
