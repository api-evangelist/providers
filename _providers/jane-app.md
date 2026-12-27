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
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Jane Agentic Access
  operation_count: 43
  slug: jane-app-agentic-access
  summary_line: 43 operations · 14 acting
api_count: 1
apis:
- description: 'Retrieve, list, and free-text search patient records for the practitioner''s accessible patients within a clinic. Free-text search is a POST-body endpoint so PII does not leak into query strings. Part '
  name: Jane Patients API
  slug: jane-patients-api
- description: Retrieve and list one-on-one appointment bookings for a clinic, with filtering by patient, staff member, location, treatment, and time window. Part of the Jane Developer Platform REST API.
  name: Jane Appointments API
  slug: jane-appointments-api
- description: Read clinic reference and scheduling data — locations, staff members, disciplines, treatments, and company details — that underpin booking and practice configuration. Part of the Jane Developer Platfo
  name: Jane Practice and Scheduling API
  slug: jane-scheduling-api
- description: Create, read, update, and list clinical medical-record data for a patient — observations, care plans and care plan activities, and medications (including full medication change history). Part of the J
  name: Jane Medical Records API
  slug: jane-medical-records-api
- description: 'Upload document files (PDF, JPEG, PNG up to 50 MB) to receive a document ID that can be referenced in other API calls, and retrieve a previously uploaded document. Part of the Jane Developer Platform '
  name: Jane Documents API
  slug: jane-documents-api
- description: Register, list, retrieve, and deregister webhook subscriptions so partners receive signed event notifications for a clinic. The signing secret is returned only once at registration. Part of the Jane D
  name: Jane Webhooks API
  slug: jane-webhooks-api
- description: Create, read, update, delete, and list Jane Extensions, and browse the catalog of approved extensions available to clinics. This is the management surface for the partner integrations built on the Jan
  name: Jane Extensions API
  slug: jane-extensions-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Appointments API from Jane — 2 operation(s) for appointments.
  name: Jane Appointments API
  phrasing_intents:
  - id: getAnAppointment
    intent: Get an appointment
    question: What are the details of a booked appointment?
  - id: listAppointmentsVersioned
    intent: List one-on-one appointments
    question: Which one-on-one appointments are booked?
  phrasing_ops: 2
  slug: jane-app-appointments-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Catalog API from Jane — 2 operation(s) for catalog.
  name: Jane Catalog API
  phrasing_intents:
  - id: getCatalogExtension
    intent: Get one catalog extension
    question: How do I look up a single extension in the catalog?
  - id: getCatalogExtensions
    intent: List all catalog extensions
    question: Which extensions are available in the catalog?
  phrasing_ops: 2
  slug: jane-app-catalog-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Company API from Jane — 1 operation(s) for company.
  name: Jane Company API
  phrasing_intents:
  - id: getCompany
    intent: Get company details
    question: What are the details of the company?
  phrasing_ops: 1
  slug: jane-app-company-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Disciplines API from Jane — 2 operation(s) for disciplines.
  name: Jane Disciplines API
  phrasing_intents:
  - id: getDiscipline
    intent: Get a discipline
    question: How do I look up a single discipline by its ID?
  - id: listDisciplinesVersioned
    intent: List disciplines
    question: Which disciplines are set up in my clinic?
  phrasing_ops: 2
  slug: jane-app-disciplines-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The DocumentUploads API from Jane — 2 operation(s) for documentuploads.
  name: Jane Document Uploads API
  phrasing_intents:
  - id: getDocumentUploads
    intent: Get an uploaded document
    question: How do I retrieve a document I uploaded earlier?
  - id: postDocumentUploads
    intent: Upload a document
    question: How do I upload a PDF or image file to get a document ID?
  phrasing_ops: 2
  slug: jane-app-documentuploads-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Extensions API from Jane — 2 operation(s) for extensions.
  name: Jane Extensions API
  phrasing_intents:
  - id: createExtension
    intent: Install a new extension
    question: How do I install a new extension?
  - id: getExtensions
    intent: List installed extensions
    question: Which extensions are installed on my clinic?
  - id: deleteExtension
    intent: Delete an extension
    question: How do I remove an extension?
  - id: getExtension
    intent: Get an extension
    question: What is configured on a specific extension?
  - id: updateExtension
    intent: Update an extension
    question: How do I change an extension's configuration?
  phrasing_ops: 5
  slug: jane-app-extensions-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Locations API from Jane — 2 operation(s) for locations.
  name: Jane Locations API
  phrasing_intents:
  - id: getLocation
    intent: Get a location by ID
    question: How do I look up a location's details from its ID?
  - id: getLocations
    intent: List locations
    question: Which clinics are in my practice?
  phrasing_ops: 2
  slug: jane-app-locations-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Medications API from Jane — 3 operation(s) for medications.
  name: Jane Medications API
  phrasing_intents:
  - id: createMedication
    intent: Add a medication to a patient's record
    question: How do I add a new medication to a patient's record?
  - id: listMedications
    intent: List a patient's medications
    question: What medications are on a patient's record?
  - id: getMedication
    intent: Get one medication
    question: How do I look up a single medication by its ID?
  - id: updateMedication
    intent: Edit a medication
    question: Can I change the dose of an existing medication?
  - id: getMedicationHistory
    intent: Get a medication's change history
    question: Who changed a medication and why?
  phrasing_ops: 5
  slug: jane-app-medications-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Observations API from Jane — 2 operation(s) for observations.
  name: Jane Observations API
  phrasing_intents:
  - id: createObservation
    intent: Add an observation to a patient's record
    question: How do I record a new vital sign or lab result for a patient?
  - id: listObservations
    intent: List a patient's observations
    question: What vital signs or lab results have been recorded for a patient?
  - id: getObservation
    intent: Get an observation
    question: What values are recorded in a specific observation?
  - id: updateObservation
    intent: Update an observation
    question: Can I correct a value in an existing observation?
  phrasing_ops: 4
  slug: jane-app-observations-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Patients API from Jane — 3 operation(s) for patients.
  name: Jane Patients API
  phrasing_intents:
  - id: getPatient
    intent: Get a patient's record
    question: How do I look up one patient's full record by ID?
  - id: getPatients
    intent: List patients with structured filters
    question: How do I list patients created after a certain date?
  - id: searchPatients
    intent: Search patients by free text
    question: How do I search patients by name, email or phone number without exposing PII in the URL?
  phrasing_ops: 3
  slug: jane-app-patients-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Treatments API from Jane — 2 operation(s) for treatments.
  name: Jane Treatments API
  phrasing_intents:
  - id: getTreatment
    intent: Get a treatment
    question: How do I look up one treatment by its ID?
  - id: listTreatmentsVersioned
    intent: List treatments
    question: Which treatments are offered by a particular staff member?
  phrasing_ops: 2
  slug: jane-app-treatments-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: spec
  description: The Webhooks API from Jane — 2 operation(s) for webhooks.
  name: Jane Webhooks API
  phrasing_intents:
  - id: deleteWebhook
    intent: Deregister a webhook subscription
    question: How do I stop a partner from receiving events for a webhook?
  - id: getWebhook
    intent: Get a webhook subscription
    question: How do I look up one webhook subscription by ID?
  - id: getWebhooks
    intent: List webhook subscriptions
    question: Which webhooks has my partner registered for the current clinic?
  - id: postWebhooks
    intent: Register a webhook subscription
    question: How do I start receiving webhook events for a topic?
  phrasing_ops: 4
  slug: jane-app-webhooks-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: declared
  description: The Care Plans API from Jane, for care plans.
  name: Jane Care Plans API
  phrasing_intents:
  - id: createCarePlan
    intent: Create a care plan
    question: How do I create a care plan for a patient?
  - id: listCarePlans
    intent: List a patient's care plans
    question: Which care plans exist for a patient's treatment plan?
  - id: createCarePlanActivity
    intent: Add an activity to a care plan
    question: How do I add an activity to a care plan?
  - id: getCarePlan
    intent: Get a care plan
    question: What are the details of a care plan?
  - id: updateCarePlan
    intent: Update a care plan
    question: How do I edit an existing care plan?
  - id: getCarePlanActivity
    intent: Get an activity on a care plan
    question: What does a specific care plan activity record?
  - id: updateCarePlanActivity
    intent: Update a care plan activity
    question: How do I edit an activity on a care plan?
  phrasing_ops: 7
  slug: jane-app-care-plans-api
- baseURL: https://jdpdocsdemo.jane.qa
  baseurl_source: declared
  description: The Staff Members API from Jane, for staff members.
  name: Jane Staff Members API
  phrasing_intents:
  - id: getAStaffMember
    intent: Get a staff member
    question: How do I look up a staff member by ID?
  - id: listStaffMembersVersioned
    intent: List staff members
    question: Who are the staff members at my clinic?
  phrasing_ops: 2
  slug: jane-app-staff-members-api
artifact_total: 77
asyncapis:
- description: ''
  name: Jane App Webhooks
  slug: jane-app-webhooks
collections:
- collection_type: open
  name: JDP API
  slug: open-jane-app-jdp
common:
- group: commercial
  href: https://artifacts.apis.io/jane-app/finops/jane-app-finops.yml
  title: ''
  type: FinOps
  url: finops/jane-app-finops.yml
- group: design
  href: https://artifacts.apis.io/jane-app/rules/jane-app-rules.yml
  title: ''
  type: Spectral
  url: rules/jane-app-rules.yml
- group: design
  href: https://artifacts.apis.io/jane-app/json-ld/jane-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jane-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/jane-app/vocabulary/jane-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jane-app-vocabulary.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.jane.app/docs/getting-started
- group: other
  href: https://artifacts.apis.io/jane-app/hosts/jane-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jane-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/jane-app/vendors/jane-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jane-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://jane.app/sign-in
- group: commercial
  href: https://artifacts.apis.io/jane-app/plans/jane-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jane-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/jane-app/capabilities/jane-app-capability-edges.yml
  title: Jane Business Capability Map
  type: CapabilityMap
  url: capabilities/jane-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/jane-app/mcp/jane-app-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/jane-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jane-app/security/jane-app-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jane-app-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jane-app/security/jane-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jane-app-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/jane-app/agentic-access/jane-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jane-app-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/jane-app/authentication/jane-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jane-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jane-app/scopes/jane-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jane-app-scopes.yml
- group: docs
  href: https://artifacts.apis.io/jane-app/openapi/_original/jane-app-jdp-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/jane-app-jdp-openapi.yml
- group: design
  href: https://artifacts.apis.io/jane-app/conventions/jane-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jane-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/jane-app/lifecycle/jane-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jane-app-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://jane.statuspage.io/
- group: design
  href: https://artifacts.apis.io/jane-app/errors/jane-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jane-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jane-app/conformance/jane-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jane-app-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://jane.app/security-and-trust
- group: agent
  href: https://artifacts.apis.io/jane-app/well-known/jane-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jane-app-well-known.yml
- group: design
  href: https://artifacts.apis.io/jane-app/data-model/jane-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jane-app-data-model.yml
- group: other
  href: https://artifacts.apis.io/jane-app/overlays/jane-app-jdp-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jane-app-jdp-overlay.yaml
- group: design
  href: https://artifacts.apis.io/jane-app/asyncapi/jane-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jane-app-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/jane-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: Support
  url: https://jane.app/contact
- group: company
  title: ''
  type: Website
  url: https://jane.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.jane.app/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.jane.app/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.jane.app/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.jane.app/docs/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/janeapp
- group: commercial
  title: ''
  type: Pricing
  url: https://jane.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://jane.app/blog
- group: auth
  title: ''
  type: Security
  url: https://jane.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jane.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jane.app/terms
- group: build
  title: ''
  type: Integrations
  url: https://jane.app/integrations
- group: agent
  href: https://artifacts.apis.io/jane-app/llms/jane-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jane-app-llms.txt
- group: commercial
  href: https://artifacts.apis.io/jane-app/terms/jane-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jane-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jane-app/privacy/jane-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jane-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jane-app/compliance/jane-app-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jane-app-compliance.yml
- group: other
  href: https://artifacts.apis.io/jane-app/eligibility/jane-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jane-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jane-app/ai-preferences/jane-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jane-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jane-app/data-license/jane-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jane-app-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/janeapp/riffer
created: '2026-07-24'
description: 'Jane is a cloud-based practice management platform for health and wellness clinics, headquartered in North Vancouver, Canada, with regional data residency across Canada, the USA, the United Kingdom, and Australia. Jane combines online booking, scheduling, charting and clinical documentation (including AI-assisted notes), insurance billing, payments, patient intake, a patient mobile app, and telehealth in a single system used by interdisciplinary clinics — physiotherapy, massage therapy, chiropractic, counselling, midwifery, and more. The Jane Developer Platform (developers.jane.app) exposes a documented REST API that lets approved Technology Partners build "Jane Extensions" — practitioner-authorized integrations that read and write clinic data. Authentication is OAuth 2.0 with PKCE over OpenID Connect (Keycloak realms), using RS256 JWT bearer access tokens and granular scopes (e.g. observations:read). The API is date-versioned in the URL path and is per-clinic (https://<clinic>/api/YYYY-MM-DD/),
  covering patients, appointments, locations, staff, disciplines, treatments, medical records (observations, care plans, medications), document uploads, webhooks, and extension management. Jane is not FHIR/HL7-based: it is a proprietary REST practice-management API rather than a SMART-on-FHIR EHR interoperability surface.'
finops:
- has_sources: true
  method: derived
  name: Jane Finops
  primary_unit: account
  service_category: ''
  slug: jane-app-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: appointment
  property_count: 16
  slug: jane-app-appointment
- name: AppointmentsResponse
  property_count: 5
  slug: jane-app-appointments-response
- name: CarePlanActivity
  property_count: 6
  slug: jane-app-care-plan-activity
- name: CarePlan
  property_count: 12
  slug: jane-app-care-plan
- name: CarePlansResponse
  property_count: 5
  slug: jane-app-care-plans-response
- name: CatalogExtension
  property_count: 16
  slug: jane-app-catalog-extension
- name: CatalogExtensionsResponse
  property_count: 5
  slug: jane-app-catalog-extensions-response
- name: CompanyDetails
  property_count: 21
  slug: jane-app-company
- name: Create Care Plan Activity Request
  property_count: 1
  slug: jane-app-create-care-plan-activity-request
- name: Create Medication Request
  property_count: 1
  slug: jane-app-create-medication-request
- name: Create Observation Request
  property_count: 1
  slug: jane-app-create-observation-request
- name: Discipline
  property_count: 6
  slug: jane-app-discipline
- name: DisciplinesResponse
  property_count: 5
  slug: jane-app-disciplines-response
- name: Document Uploads Request
  property_count: 1
  slug: jane-app-document-uploads-request
- name: Document Uploads Response
  property_count: 3
  slug: jane-app-document-uploads-response
- name: ExtensionDeleteResponse
  property_count: 1
  slug: jane-app-extension-delete-response
- name: ExtensionRequest
  property_count: 1
  slug: jane-app-extension-request
- name: Extension
  property_count: 16
  slug: jane-app-extension
- name: ExtensionsResponse
  property_count: 1
  slug: jane-app-extensions-response
- name: Location
  property_count: 16
  slug: jane-app-location
- name: Locations
  property_count: 5
  slug: jane-app-locations
- name: Medication History Response
  property_count: 1
  slug: jane-app-medication-history-response
- name: Medication
  property_count: 21
  slug: jane-app-medication
- name: MedicationsResponse
  property_count: 2
  slug: jane-app-medications-response
- name: Observation
  property_count: 11
  slug: jane-app-observation
- name: ObservationsResponse
  property_count: 5
  slug: jane-app-observations-response
- name: PatientRecord
  property_count: 27
  slug: jane-app-patient-2
- name: PatientsList
  property_count: 5
  slug: jane-app-patients
- name: PatientsSearchRequest
  property_count: 3
  slug: jane-app-patients-search-request
- name: PatientsSearchResponse
  property_count: 4
  slug: jane-app-patients-search-response
- name: StaffMember
  property_count: 12
  slug: jane-app-staff-member-2
- name: StaffMembersResponse
  property_count: 5
  slug: jane-app-staff-members-response
- name: Treatment
  property_count: 15
  slug: jane-app-treatment
- name: TreatmentsResponse
  property_count: 5
  slug: jane-app-treatments-response
- name: Update Care Plan Activity Request
  property_count: 1
  slug: jane-app-update-care-plan-activity-request
- name: Update Care Plan Request
  property_count: 1
  slug: jane-app-update-care-plan-request
- name: Update Medication Request
  property_count: 1
  slug: jane-app-update-medication-request
- name: Update Observation Request
  property_count: 1
  slug: jane-app-update-observation-request
- name: Create Webhook Subscription Response
  property_count: 8
  slug: jane-app-webhook-subscription-create-response
- name: Create Webhook Subscription Request
  property_count: 2
  slug: jane-app-webhook-subscription-create
- name: Webhook Subscription
  property_count: 7
  slug: jane-app-webhook-subscription-response
jsonld:
- class_count: 57
  name: Jane App Context
  property_count: 162
  slug: jane-app-context
layout: provider
modified: '2026-09-16'
name: Jane
nav: Providers
network: true
overview: 'Jane publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Appointments API, Catalog API, Company API, and 18 more. Tagged areas include Healthcare, Canada, Practice Management, Electronic Health Records, and Scheduling.


  The Jane catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Jane''s developer surface includes authentication, support, documentation, API reference, getting-started guide, pricing, engineering blog, and 42 more developer resources.'
plans:
- name: Jane Plans Pricing
  plan_count: 7
  slug: jane-app-plans-pricing
- name: Jane Price Estimates
  plan_count: 0
  slug: jane-app-price-estimates
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Jane API Rules
  rule_count: 72
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 14
  slug: jane-app-rules
scopes:
- name: Jane Scopes
  scope_count: 30
  slug: jane-app-scopes
  summary_line: 30 scopes · authorizationCode
score:
  band: exemplar
  composite: 67.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.06
      facet: regulatory
      mean: 12.1
      score: 32.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.65
  coverage:
    artifact_dirs: 46
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 35.6
    contract_quality: 74.8
    developer_ergonomics: 51.6
    discoverability: 64.3
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 67.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jane-app/jane-app-2026-07-25T223058.png
security:
- kind: authentication
  name: Jane Authentication
  slug: jane-app-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Jane Domain Security
  slug: jane-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Jane Trust Center
  slug: jane-app-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 3
skills:
- name: Read a patient and their appointments
  slug: jane-app-read-patient-appointments
  url: https://artifacts.apis.io/jane-app/skills/jane-app-read-patient-appointments.md
- name: Record a clinical observation and care plan
  slug: jane-app-record-clinical-observation
  url: https://artifacts.apis.io/jane-app/skills/jane-app-record-clinical-observation.md
- name: Subscribe to appointment webhooks
  slug: jane-app-subscribe-appointment-webhooks
  url: https://artifacts.apis.io/jane-app/skills/jane-app-subscribe-appointment-webhooks.md
slug: jane-app
tags:
- Healthcare
- Canada
- Practice Management
- Electronic Health Records
- Scheduling
- Clinical Documentation
- Telehealth
- Health and Wellness
- REST API
- OAuth
- Webhook
- Authentication
website: https://jane.app/
---
