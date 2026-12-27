---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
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
  score: 38.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Tebra Agentic Access
  operation_count: 34
  slug: tebra-agentic-access
  summary_line: 34 operations
api_count: 2
apis:
- description: SOAP operations for patient records - GetPatient, GetPatients, GetAllPatients, CreatePatient, UpdatePatient, UpdatePatientsExternalID, and UpdatePrimaryPatientCase. Part of the former Kareo Integratio
  name: Tebra Patients API
  slug: tebra-patients-api
- description: SOAP operations for scheduling - GetAppointment, GetAppointments, CreateAppointment, UpdateAppointment, UpdateAppointmentStatus, DeleteAppointment, plus GetAppointmentReasons and CreateAppointmentReas
  name: Tebra Appointments API
  slug: tebra-appointments-api
- description: SOAP reference-data operations - GetProviders, GetPractices, GetServiceLocations, and GetProcedureCodes - used to resolve the providers, practices, locations, and procedure codes referenced by patient
  name: Tebra Providers and Practices API
  slug: tebra-providers-practices-api
- description: SOAP revenue-cycle operations covering charges, encounters, payments, and transactions - GetCharges, GetEncounterDetails, CreateEncounter, UpdateEncounterStatus, GetPayments, CreatePayment, and GetTra
  name: Tebra Billing and Claims API
  slug: tebra-billing-claims-api
- description: SOAP operations for attaching and removing documents on practice records - CreateDocument and DeleteDocument - along with external-vendor utilities GetExternalVendors, RegisterExternalVendor, GetCusto
  name: Tebra Documents SOAP API
  slug: tebra-documents-soap-api
- baseURL: https://api.tebra.com/clinical/v1/api
  baseurl_source: declared
  description: USCDI-aligned clinical data classes for the authenticated patient. Base host (api.tebra.com) is the host documented in Tebra's own "General API Documentation" (Oct 2023) PDF and matches this spec's se
  name: Tebra Clinical API
  phrasing_intents:
  - id: getAllergyIntolerance
    intent: List a patient's medication allergies and intolerances
    question: What medications is this patient allergic to?
  - id: getCarePlan
    intent: Get a patient's care plan
    question: What care plan has been set up for this patient?
  - id: getProblemList
    intent: List a patient's problem-list conditions
    question: What conditions are on this patient's problem list?
  - id: getDevice
    intent: List a patient's implantable devices
    question: What implantable devices does this patient have?
  - id: getDiagnosticReport
    intent: Get a patient's diagnostic reports
    question: What diagnostic reports exist for this patient?
  - id: getEncounter
    intent: List a patient's encounters
    question: What encounters has this patient had?
  - id: getGoal
    intent: Get a patient's care goals
    question: What care goals has this patient been given?
  - id: getImmunization
    intent: List a patient's immunizations
    question: Which vaccines has this patient received?
  phrasing_ops: 12
  slug: tebra-clinical-api
- baseURL: https://api.tebra.com/clinical/v1/api
  baseurl_source: declared
  description: Binary clinical summary documents (e.g. C-CDA). Base host (api.tebra.com) matches the Oct 2023 "General API Documentation" PDF and this spec's servers[], but as of 2026-08-14 it returns NXDOMAIN on pu
  name: Tebra Documents API
  phrasing_intents:
  - id: getBinarySummary
    intent: Get a patient's clinical summary document
    question: Can I download a patient's clinical summary as a C-CDA document?
  phrasing_ops: 1
  slug: tebra-documents-api
- baseURL: https://api.tebra.com/clinical/v1/api
  baseurl_source: declared
  description: Core patient demographic record. Base host (api.tebra.com) matches the Oct 2023 "General API Documentation" PDF and this spec's servers[], but as of 2026-08-14 it returns NXDOMAIN on public DNS resolv
  name: Tebra Patient API
  phrasing_intents:
  - id: getPatient
    intent: Get the patient record for my API key
    question: Which patient record is tied to my API key?
  - id: getPatient
    intent: Find a patient by ID or name
    question: How do I look up a patient by their ID?
  phrasing_ops: 2
  slug: tebra-patient-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The CareTeam API from Tebra — 1 operation(s) for careteam.
  name: Tebra Care Team API
  phrasing_intents:
  - id: getCareTeam
    intent: Get a patient's care team
    question: Who are the clinicians on a patient's care team?
  phrasing_ops: 1
  slug: tebra-careteam-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Condition API from Tebra — 1 operation(s) for condition.
  name: Tebra Condition API
  phrasing_intents:
  - id: getCondition
    intent: Get a patient's problems and diagnoses
    question: What problems and diagnoses are on a patient's problem list?
  phrasing_ops: 1
  slug: tebra-condition-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Device API from Tebra — 1 operation(s) for device.
  name: Tebra Device API
  phrasing_intents:
  - id: getDevice
    intent: Get a patient's implantable device information
    question: What UDI information is recorded for a patient's implantable device?
  phrasing_ops: 1
  slug: tebra-device-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The DiagnosticReport API from Tebra — 1 operation(s) for diagnosticreport.
  name: Tebra Diagnostic Report API
  phrasing_intents:
  - id: getDiagnosticReport
    intent: Get a patient's lab and imaging results
    question: How do I pull a patient's lab test results from Tebra?
  phrasing_ops: 1
  slug: tebra-diagnosticreport-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Encounter API from Tebra — 1 operation(s) for encounter.
  name: Tebra Encounter API
  phrasing_intents:
  - id: getEncounter
    intent: Get a patient's encounter
    question: What did a patient's doctor visit look like?
  phrasing_ops: 1
  slug: tebra-encounter-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Goal API from Tebra — 1 operation(s) for goal.
  name: Tebra Goal API
  phrasing_intents:
  - id: getGoal
    intent: Get a patient's clinical goals
    question: What goals has a patient set for their care?
  phrasing_ops: 1
  slug: tebra-goal-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Immunization API from Tebra — 1 operation(s) for immunization.
  name: Tebra Immunization API
  phrasing_intents:
  - id: getImmunization
    intent: Get a patient's immunization history
    question: What vaccines has a patient received?
  phrasing_ops: 1
  slug: tebra-immunization-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Location API from Tebra — 1 operation(s) for location.
  name: Tebra Location API
  phrasing_intents:
  - id: getLocation
    intent: Find a location by name
    question: How do I find a location by name?
  phrasing_ops: 1
  slug: tebra-location-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Medication API from Tebra — 1 operation(s) for medication.
  name: Tebra Medication API
  phrasing_intents:
  - id: getMedication
    intent: Get a patient's medications
    question: What medications is a patient currently taking?
  phrasing_ops: 1
  slug: tebra-medication-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Observation API from Tebra — 1 operation(s) for observation.
  name: Tebra Observation API
  phrasing_intents:
  - id: getObservation
    intent: Get a patient's vital signs and smoking status
    question: What blood pressure and heart rate did my patient record?
  phrasing_ops: 1
  slug: tebra-observation-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Organization API from Tebra — 1 operation(s) for organization.
  name: Tebra Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Look up a practice or provider organization
    question: Which practice or provider organization is linked to a patient?
  phrasing_ops: 1
  slug: tebra-organization-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Practitioner API from Tebra — 1 operation(s) for practitioner.
  name: Tebra Practitioner API
  phrasing_intents:
  - id: getPractitioner
    intent: Look up a practitioner by name or NPI
    question: How do I get a practitioner's demographics by name?
  phrasing_ops: 1
  slug: tebra-practitioner-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Procedure API from Tebra — 1 operation(s) for procedure.
  name: Tebra Procedure API
  phrasing_intents:
  - id: getProcedure
    intent: Get a patient's procedures
    question: What procedures has a patient had?
  phrasing_ops: 1
  slug: tebra-procedure-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Provenance API from Tebra — 1 operation(s) for provenance.
  name: Tebra Provenance API
  phrasing_intents:
  - id: getProvenance
    intent: Get provenance for a patient's EHI
    question: Who authored and when was a patient's clinical data last changed?
  phrasing_ops: 1
  slug: tebra-provenance-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Allergy Intolerance API from Tebra — 1 operation(s) for allergy intolerance.
  name: Tebra Allergy Intolerance API
  phrasing_intents:
  - id: getAllergyIntolerance
    intent: Get a patient's allergies and intolerances
    question: What allergies and intolerances does a patient have?
  phrasing_ops: 1
  slug: tebra-allergy-intolerance-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Care plan API from Tebra — 1 operation(s) for care plan.
  name: Tebra Care plan API
  phrasing_intents:
  - id: getCarePlan
    intent: Get a patient's care plan
    question: What treatment plan is on file for a patient?
  phrasing_ops: 1
  slug: tebra-care-plan-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Document Reference API from Tebra — 1 operation(s) for document reference.
  name: Tebra Document Reference API
  phrasing_intents:
  - id: getDocumentReference
    intent: Get a patient's clinical documents
    question: Can I pull a patient's discharge summary from Tebra?
  phrasing_ops: 1
  slug: tebra-document-reference-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Medication Request API from Tebra — 1 operation(s) for medication request.
  name: Tebra Medication Request API
  phrasing_intents:
  - id: getMedicationRequest
    intent: Get a patient's medication history
    question: What medications has a patient been prescribed?
  phrasing_ops: 1
  slug: tebra-medication-request-api
- baseURL: https://fhir.prd.cloud.tebra.com/fhir-request
  baseurl_source: declared
  description: The Practitioner Role API from Tebra — 1 operation(s) for practitioner role.
  name: Tebra Practitioner Role API
  phrasing_intents:
  - id: getPractitionerRole
    intent: Find a practitioner's role
    question: What role does a particular doctor hold?
  phrasing_ops: 1
  slug: tebra-practitioner-role-api
artifact_total: 41
collections:
- collection_type: open
  name: Tebra Data Clinical API
  slug: open-tebra-clinical-api
- collection_type: open
  name: Tebra Data Clinical Documents API
  slug: open-tebra-documents-api
- collection_type: open
  name: Tebra Data Clinical Patient API
  slug: open-tebra-patient-api
common:
- group: other
  href: https://artifacts.apis.io/tebra/capabilities/tebra-capability-edges.yml
  title: Tebra Business Capability Map
  type: CapabilityMap
  url: capabilities/tebra-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tebra/overlays/tebra-fhir-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tebra-fhir-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tebra/mcp/tebra-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tebra-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tebra/skills/tebra-read-patient-clinical-data.md
  title: ''
  type: AgentSkill
  url: skills/tebra-read-patient-clinical-data.md
- group: auth
  href: https://artifacts.apis.io/tebra/scopes/tebra-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/tebra-scopes.yml
- group: agent
  href: https://artifacts.apis.io/tebra/agentic-access/tebra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tebra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tebra/security/tebra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tebra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tebra/security/tebra-trust-center.yml
  title: ''
  type: Compliance
  url: security/tebra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tebra/security/tebra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tebra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tebra/authentication/tebra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tebra-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tebra
- group: company
  title: ''
  type: Website
  url: https://www.tebra.com
- group: docs
  title: ''
  type: Documentation
  url: https://helpme.tebra.com/Tebra_PM/12_API_and_Integration
- group: operate
  title: ''
  type: Support
  url: https://helpme.tebra.com
- group: company
  title: ''
  type: Blog
  url: https://www.tebra.com/theintake
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tebra.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tebra.com/tebra-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tebra.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tebra.com
- group: commercial
  href: https://artifacts.apis.io/tebra/plans/tebra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tebra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tebra/rate-limits/tebra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tebra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tebra/finops/tebra-finops.yml
  title: ''
  type: FinOps
  url: finops/tebra-finops.yml
- group: design
  href: https://artifacts.apis.io/tebra/conformance/tebra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tebra-conformance.yml
- group: design
  href: https://artifacts.apis.io/tebra/lifecycle/tebra-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tebra-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tebra/errors/tebra-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tebra-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tebra/conventions/tebra-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tebra-conventions.yml
- group: design
  href: https://artifacts.apis.io/tebra/data-model/tebra-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tebra-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tebra/llms/tebra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tebra-llms.txt
- group: build
  href: https://artifacts.apis.io/tebra/packages/tebra-packages.yml
  title: ''
  type: Packages
  url: packages/tebra-packages.yml
- group: commercial
  href: https://artifacts.apis.io/tebra/terms/tebra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tebra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tebra/privacy/tebra-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tebra-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tebra/compliance/tebra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/tebra-compliance.yml
- group: other
  href: https://artifacts.apis.io/tebra/eligibility/tebra-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tebra-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/tebra/ai-preferences/tebra-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/tebra-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/tebra/data-license/tebra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tebra-data-license.yml
created: '2026-07-10'
description: Tebra is a healthcare technology company providing an all-in-one operating system for independent medical practices - EHR, practice management, medical billing, patient engagement, and practice growth. Tebra was formed from the 2021 merger of Kareo (practice management and billing) and PatientPop (practice growth), and its developer surface reflects that lineage. Three documented API surfaces exist. The Tebra SOAP Practice Management API - the former Kareo Integration API, still served at webservice.kareo.com - covers patients, appointments, providers, practices, charges, encounters, payments, and transactions, and is partner / administrator gated. The Tebra Clinical Data API is a REST patient-access API documented under tebra.com/macra (ONC / 21st Century Cures Act) with an API Key the patient generates from the Tebra Patient Portal; its documented host (api.tebra.com) no longer resolves in DNS as of this review. Tebra has since published a SMART on FHIR API (R4, US Core STU3
  3.1.1, USCDI v1) at fhir.prd.cloud.tebra.com, built on the SmileCDR platform, offering no-charge patient read (GET) access to USCDI clinical resources over 2-legged or 3-legged OAuth 2.0.
finops:
- has_sources: true
  method: derived
  name: Tebra Finops
  primary_unit: provider
  service_category: ''
  slug: tebra-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tebra.png
layout: provider
modified: '2026-08-14'
name: Tebra
nav: Providers
network: true
overview: 'Tebra publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Clinical API, Documents API, Patient API, and 24 more. Tagged areas include Healthcare, Practice Management, Electronic Health Records, Medical Billing, and Patient Engagement.


  The Tebra catalog on APIs.io includes 1 Spectral governance ruleset.


  Tebra''s developer surface includes authentication, documentation, support, engineering blog, pricing, and 30 more developer resources.'
plans:
- name: Tebra Plans Pricing
  plan_count: 7
  slug: tebra-plans-pricing
- name: Tebra Price Estimates
  plan_count: 0
  slug: tebra-price-estimates
random_paper: 6
rate_limits:
- limit_count: 3
  name: Tebra Rate Limits
  slug: tebra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Tebra API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 10
  slug: tebra-rules
scopes:
- name: Tebra Scopes
  scope_count: 27
  slug: tebra-scopes
  summary_line: 27 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 60.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.86
      facet: regulatory
      mean: 12.1
      score: 44.5
      weight: 0.15
    base: 55.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.08
  coverage:
    artifact_dirs: 39
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 13.6
    contract_quality: 57.0
    developer_ergonomics: 54.1
    discoverability: 66.1
    operational_transparency: 31.0
  previous_composite: 60.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 90.9
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    - jurisdiction: US
      standard: uscdi
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 44.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/tebra/tebra-2026-08-17T082258.png
security:
- kind: authentication
  name: Tebra Authentication
  slug: tebra-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Tebra Domain Security
  slug: tebra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Tebra Trust Center
  slug: tebra-trust-center
  summary_line: PCI DSS, HIPAA
skill_count: 1
skills:
- name: tebra-read-patient-clinical-data
  slug: tebra-read-patient-clinical-data
  url: https://artifacts.apis.io/tebra/skills/tebra-read-patient-clinical-data.md
slug: tebra
tags:
- Healthcare
- Practice Management
- Electronic Health Records
- Medical Billing
- Patient Engagement
- Kareo
- Patient Pop
website: https://www.tebra.com
---
