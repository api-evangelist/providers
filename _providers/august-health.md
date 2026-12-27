---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: August Health Agentic Access
  operation_count: 61
  slug: august-health-agentic-access
  summary_line: 61 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Admission Agreements (v1) API from August Health — 3 operation(s) for admission agreements (v1).
  name: August Health Admission Agreements (v1) API
  phrasing_intents:
  - id: getLatestAdmissionAgreementV1
    intent: Get a resident's latest admission agreement
    question: What admission agreement did a resident last sign?
  - id: getAdmissionAgreementV1
    intent: Get an admission agreement by snapshot ID
    question: Can I fetch an admission agreement using its snapshot ID?
  - id: getAdmissionAgreementPdfV1
    intent: Download an admission agreement as a PDF
    question: How do I download a resident's admission agreement as a PDF?
  phrasing_ops: 3
  slug: august-health-admission-agreements-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Assessments (v1) API from August Health — 2 operation(s) for assessments (v1).
  name: August Health Assessments (v1) API
  phrasing_intents:
  - id: getLatestAssessmentV1
    intent: Get the latest internal assessment
    question: What is the most recent completed internal assessment for a person?
  - id: getAssessmentV1
    intent: Get an assessment by snapshot ID
    question: How do I fetch a specific assessment snapshot?
  phrasing_ops: 2
  slug: august-health-assessments-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Billing (v1) API from August Health — 7 operation(s) for billing (v1).
  name: August Health Billing (v1) API
  phrasing_intents:
  - id: recordChargesV1
    intent: Record one-time charges or credits for residents
    question: How do I add a one-time charge or credit to a resident's ledger?
  - id: recordDepositV1
    intent: Record a collected deposit
    question: How do I record a deposit of collected payments from a facility?
  - id: listFacilityBillingSummariesV1
    intent: List billing summaries for all residents in a facility
    question: What is each resident's current balance and latest statement at a facility?
  - id: searchStatementsV1
    intent: Search a resident's private pay statements
    question: How do I find a resident's private pay statement for a billing period?
  - id: getStatementPdfV1
    intent: Download a resident's statement as a PDF
    question: How do I get the PDF of an issued statement for a resident?
  - id: getBillingSummaryV1
    intent: Get a resident's billing summary
    question: What is a resident's current balance and payer contacts?
  - id: listResidentBillingTransactionsV1
    intent: List a resident's billing transactions
    question: What payments and charges has a resident had?
  phrasing_ops: 7
  slug: august-health-billing-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Care (v1) API from August Health — 4 operation(s) for care (v1).
  name: August Health Care (v1) API
  phrasing_intents:
  - id: listRoutineAdministrationsV1
    intent: List a person's routine meds for a shift
    question: What medications were charted for a person on a shift?
  - id: bulkChartRoutineAdministrationsV1
    intent: Chart a batch of routine administrations for a person
    question: How do I chart several routine medications for a person at once?
  - id: listPrnCareCategoriesV1
    intent: List PRN care categories at a facility
    question: What PRN (as-needed) care categories are available at a facility?
  - id: listFacilityRoutineAdministrationsV1
    intent: List a facility's scheduled administrations for a shift
    question: Which residents at a facility had scheduled medications on a shift?
  phrasing_ops: 4
  slug: august-health-care-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Census (v1) API from August Health — 2 operation(s) for census (v1).
  name: August Health Census (v1) API
  phrasing_intents:
  - id: listCensusV1
    intent: List census residents in a facility
    question: Who are the residents in a care facility, by census?
  - id: getCensusPersonV1
    intent: Get one census resident
    question: What demographic info is on file for a specific census resident?
  phrasing_ops: 2
  slug: august-health-census-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Contacts (v1) API from August Health — 3 operation(s) for contacts (v1).
  name: August Health Contacts (v1) API
  phrasing_intents:
  - id: createContactV1
    intent: Add a contact to a person
    question: How do I add a doctor or family member as a contact for a patient?
  - id: listContactsV1
    intent: List a person's contacts
    question: Who are the contacts on file for a patient?
  - id: getContactV1
    intent: Get a contact
    question: What are the details of one specific contact?
  - id: setResponsiblePersonV1
    intent: Make a contact the responsible person
    question: How do I designate a contact as the responsible person for a patient?
  phrasing_ops: 4
  slug: august-health-contacts-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Facilities (v1) API from August Health — 2 operation(s) for facilities (v1).
  name: August Health Facilities (v1) API
  phrasing_intents:
  - id: listFacilitiesV1
    intent: List facilities in an organization
    question: Which facilities does the current user have access to in an organization?
  - id: listRoomsV1
    intent: List rooms and beds in a facility
    question: What rooms and beds are configured at a facility?
  phrasing_ops: 2
  slug: august-health-facilities-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Immunizations (v1) API from August Health — 2 operation(s) for immunizations (v1).
  name: August Health Immunizations (v1) API
  phrasing_intents:
  - id: listImmunizationsV1
    intent: List a resident's immunizations
    question: What vaccines has a resident received?
  - id: getImmunizationV1
    intent: Get one immunization
    question: How do I look up a single vaccine on a resident's record?
  phrasing_ops: 2
  slug: august-health-immunizations-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Incidents (v1) API from August Health — 3 operation(s) for incidents (v1).
  name: August Health Incidents (v1) API
  phrasing_intents:
  - id: listFacilityIncidentsV1
    intent: List incidents and notes for a facility
    question: What incidents and notes have been logged for all residents at a facility?
  - id: createIncidentV1
    intent: Log an incident for a resident
    question: How do I log a new incident for a resident?
  - id: listPersonIncidentsV1
    intent: List incidents and notes for a person
    question: What incidents and notes have been created for a person at a facility?
  - id: getIncidentV1
    intent: Get an incident
    question: How do I read one incident for a resident?
  - id: updateIncidentV1
    intent: Update an incident
    question: Can I edit an incident that was already logged?
  phrasing_ops: 5
  slug: august-health-incidents-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Med Passes (v1) API from August Health — 1 operation(s) for med passes (v1).
  name: August Health Med Passes (v1) API
  phrasing_intents:
  - id: listMedPassesV1
    intent: List a facility's medical passes
    question: Which medical passes are issued to a facility?
  phrasing_ops: 1
  slug: august-health-med-passes-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Medication Administrations (v1) API from August Health — 2 operation(s) for medication administrations (v1).
  name: August Health Medication Administrations (v1) API
  phrasing_intents:
  - id: listFacilityMedicationAdministrationsV1
    intent: List medication administrations for a facility
    question: How do I see all medication administrations for every resident at a facility on a med pass date?
  - id: listPersonMedicationAdministrationsV1
    intent: List medication administrations for a resident
    question: What medications were given to a specific resident on a med pass date?
  phrasing_ops: 2
  slug: august-health-medication-administrations-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Medication Orders (v1) API from August Health — 2 operation(s) for medication orders (v1).
  name: August Health Medication Orders (v1) API
  phrasing_intents:
  - id: listFacilityMedicationOrdersV1
    intent: List medication orders for all residents
    question: What medications have been ordered for every resident at a facility?
  - id: listPersonMedicationOrdersV1
    intent: List medication orders for one person
    question: What medications has a specific resident been prescribed?
  phrasing_ops: 2
  slug: august-health-medication-orders-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Occupancy (v1) API from August Health — 4 operation(s) for occupancy (v1).
  name: August Health Occupancy (v1) API
  phrasing_intents:
  - id: getFacilityAdmissionHistoryV1
    intent: List admission and discharge history for a facility
    question: What admission and discharge history exists for every resident in a facility?
  - id: getFacilityBedAssignmentHistoryV1
    intent: List bed assignment history for a facility
    question: Which beds have been assigned to residents across a facility?
  - id: getAdmissionHistoryV1
    intent: Get one resident's admission and discharge history
    question: When did a specific resident get admitted and discharged at a facility?
  - id: listBedAssignmentsV1
    intent: List one resident's bed assignment history
    question: Which beds has a specific resident been assigned to?
  phrasing_ops: 4
  slug: august-health-occupancy-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Organizations (v1) API from August Health — 1 operation(s) for organizations (v1).
  name: August Health Organizations (v1) API
  phrasing_intents:
  - id: listOrganizationsV1
    intent: List organizations I can see
    question: Which organizations are visible to my user?
  phrasing_ops: 1
  slug: august-health-organizations-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Residents (v1) API from August Health — 6 operation(s) for residents (v1).
  name: August Health Residents (v1) API
  phrasing_intents:
  - id: createPersonV1
    intent: Admit a resident to a facility
    question: How do I admit a new resident to a facility?
  - id: listPeopleV1
    intent: List residents in a facility
    question: Which residents are in a particular facility?
  - id: getPersonV1
    intent: Get a resident's profile
    question: What are the details of one resident in a facility?
  - id: patchPersonV1
    intent: Update a resident's profile
    question: How do I update a resident's address or allergies?
  - id: getPersonProfilePhotoV1
    intent: Get a resident's profile photo
    question: What does a resident look like?
  - id: createResidentBiographyV1
    intent: Add a resident biography
    question: How do I write a biography for a resident?
  - id: extractResidentBiographyV1
    intent: Extract a resident biography from text
    question: Can I turn a free-text biography into structured resident data?
  - id: getLatestResidentBiographyV1
    intent: Get the latest resident biography
    question: What is the most recent biography on file for a resident?
  phrasing_ops: 8
  slug: august-health-residents-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Shifts (v1) API from August Health — 1 operation(s) for shifts (v1).
  name: August Health Shifts (v1) API
  phrasing_intents:
  - id: listShiftsV1
    intent: List shifts at a facility
    question: What shifts are scheduled at a facility?
  phrasing_ops: 1
  slug: august-health-shifts-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Tasks (v1) API from August Health — 1 operation(s) for tasks (v1).
  name: August Health Tasks (v1) API
  phrasing_intents:
  - id: listTasksV1
    intent: List a person's tasks
    question: What tasks are assigned to a person at a facility?
  phrasing_ops: 1
  slug: august-health-tasks-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Tokens (v1) API from August Health — 1 operation(s) for tokens (v1).
  name: August Health Tokens (v1) API
  phrasing_intents:
  - id: createTokenV1
    intent: Create an API token for programmatic access
    question: How do I get a programmatic API token for my August Health account?
  phrasing_ops: 1
  slug: august-health-tokens-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Users (v1) API from August Health — 1 operation(s) for users (v1).
  name: August Health Users (v1) API
  phrasing_intents:
  - id: listUsersV1
    intent: List staff users in an organization
    question: Who are the staff members in my organization?
  phrasing_ops: 1
  slug: august-health-users-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Visitor Logs (v1) API from August Health — 2 operation(s) for visitor logs (v1).
  name: August Health Visitor Logs (v1) API
  phrasing_intents:
  - id: listVisitorLogsV1
    intent: List a resident's visitor log entries
    question: Who visited a resident at a facility and when?
  - id: createVisitorLogV1
    intent: Record a visitor's sign-in
    question: How do I record a visitor's visit at a senior living facility?
  - id: deleteVisitorLogV1
    intent: Delete a visitor log entry
    question: Can I remove a visitor log entry without deleting the resident's record?
  phrasing_ops: 3
  slug: august-health-visitor-logs-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Vitals (v1) API from August Health — 2 operation(s) for vitals (v1).
  name: August Health Vitals (v1) API
  phrasing_intents:
  - id: createVitalV1
    intent: Record a resident's vital measurement
    question: How do I record a blood pressure or temperature reading for a resident?
  - id: listVitalsV1
    intent: List a resident's vital measurements
    question: What vital signs has a resident taken, newest first?
  - id: getVitalV1
    intent: Get one resident vital measurement
    question: What were the values on a specific vital reading for a resident?
  - id: updateVitalV1
    intent: Update a resident vital measurement
    question: Can I correct the recorded time on a vital reading?
  phrasing_ops: 4
  slug: august-health-vitals-v1-api
- baseURL: https://api.augusthealth.com
  baseurl_source: declared
  description: The Webhooks (v1) API from August Health — 1 operation(s) for webhooks (v1).
  name: August Health Webhooks (v1) API
  phrasing_intents:
  - id: createWebhooksPortalAccessUrlV1
    intent: Get a link to the webhooks portal
    question: How do I get a temporary link to the webhooks application portal?
  phrasing_ops: 1
  slug: august-health-webhooks-v1-api
artifact_total: 75
asyncapis:
- description: Event surface for the August Health EHR platform. Consumers subscribe via the webhooks application portal and receive HTTP POST callbacks. Each delivery carries the envelope { eventType, eventId, even
  name: August Health Webhooks
  slug: august-health-events-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/august-health/capabilities/august-health-capability-edges.yml
  title: August Health Business Capability Map
  type: CapabilityMap
  url: capabilities/august-health-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/august-health/agentic-access/august-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/august-health-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/august-health/rules/august-health-rules.yml
  title: ''
  type: Spectral
  url: rules/august-health-rules.yml
- group: design
  href: https://artifacts.apis.io/august-health/json-ld/august-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/august-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/august-health/vocabulary/august-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/august-health-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/august-health/security/august-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/august-health-trust-center.yml
- group: other
  href: https://artifacts.apis.io/august-health/hosts/august-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/august-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/august-health/vendors/august-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/august-health-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.augusthealth.com/category/news
- group: company
  title: ''
  type: Website
  url: https://augusthealth.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.augusthealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.augusthealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.augusthealth.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.augusthealth.com/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.augusthealth.com/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@augusthealth.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/augusthealth
- group: start
  title: ''
  type: Login
  url: https://app.augusthealth.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.augusthealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.augusthealth.com/privacy-policy
- group: build
  title: ''
  type: Integrations
  url: https://www.augusthealth.com/integrations
- group: operate
  title: ''
  type: StatusPage
  url: https://status.augusthealth.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.augusthealth.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.augusthealth.com/
- group: auth
  href: https://artifacts.apis.io/august-health/authentication/august-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/august-health-authentication.yml
- group: design
  href: https://artifacts.apis.io/august-health/conventions/august-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/august-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/august-health/conventions/august-health-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/august-health-conventions.yml
- group: operate
  href: https://artifacts.apis.io/august-health/rate-limits/august-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/august-health-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/august-health/errors/august-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/august-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/august-health/lifecycle/august-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/august-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/august-health/conformance/august-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/august-health-conformance.yml
- group: docs
  href: https://artifacts.apis.io/august-health/asyncapi/august-health-events-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/august-health-events-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/august-health/asyncapi/august-health-events-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/august-health-events-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/august-health/mcp/august-health-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/august-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/august-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/august-health/data-model/august-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/august-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/august-health/llms/august-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/august-health-llms.txt
- group: auth
  href: https://artifacts.apis.io/august-health/security/august-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/august-health-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/august-health/terms/august-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/august-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/august-health/privacy/august-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/august-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/august-health/compliance/august-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/august-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/august-health/eligibility/august-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/august-health-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/august-health/data-license/august-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/august-health-data-license.yml
created: '2026-07-17'
description: August Health is an AI-enabled electronic health record (EHR) platform purpose-built for senior living and eldercare communities, spanning Move-Ins, EHR, eMAR, Care Track, Billing & Payments, and Insights. It publishes a RESTful v1 API and a developer portal (developer.augusthealth.com) that lets integration partners read and write resident, clinical, medication, billing, and census data, plus a webhook event surface for resident-lifecycle and billing events. Auth is bearer-JWT with named permissions; the platform is SOC 2 (AICPA) and HIPAA certified. August Health is backed by General Catalyst and Matrix Partners.
image: https://files.readme.io/1aa624066285820f9957c79e0fe44d8330186bc54681b372c14ed43fc2b25b60-small-AugustHealth_-_PrimaryLogoMark_-_RGB_-_FullColorAlt.png
json_schemas:
- name: com.august.api.integrations.models.admission_agreements.v1.AdmissionAgreement
  property_count: 7
  slug: august-health-com-august-api-integrations-models-admission-agreements-v1-admission-agreement
- name: com.august.api.integrations.models.admissions.v1.GetAdmissionHistoryResponse
  property_count: 2
  slug: august-health-com-august-api-integrations-models-admissions-v1-get-admission-history-response
- name: com.august.api.integrations.models.assessments.v1.Assessment
  property_count: 9
  slug: august-health-com-august-api-integrations-models-assessments-v1-assessment
- name: com.august.api.integrations.models.bed_assignments.v1.ListBedAssignmentsResponse
  property_count: 2
  slug: august-health-com-august-api-integrations-models-bed-assignments-v1-list-bed-assignments-response
- name: com.august.api.integrations.models.billing_callback.v1.RecordDepositRequest
  property_count: 6
  slug: august-health-com-august-api-integrations-models-billing-callback-v1-record-deposit-request
- name: com.august.api.integrations.models.billing_callback.v1.RecordDepositResponse
  property_count: 3
  slug: august-health-com-august-api-integrations-models-billing-callback-v1-record-deposit-response
- name: com.august.api.integrations.models.billing_summary.v1.ExternalBillingSummary
  property_count: 11
  slug: august-health-com-august-api-integrations-models-billing-summary-v1-external-billing-summary
- name: com.august.api.integrations.models.billing_transactions.v1.ExternalBillingTransaction
  property_count: 26
  slug: august-health-com-august-api-integrations-models-billing-transactions-v1-external-billing-transaction
- name: com.august.api.integrations.models.care.v1.RoutineAdministration
  property_count: 21
  slug: august-health-com-august-api-integrations-models-care-v1-routine-administration
- name: com.august.api.integrations.models.census.v1.CensusPerson
  property_count: 24
  slug: august-health-com-august-api-integrations-models-census-v1-census-person
- name: com.august.api.integrations.models.common.ApiResponseMetadata
  property_count: 3
  slug: august-health-com-august-api-integrations-models-common-api-response-metadata
- name: com.august.api.integrations.models.contacts.v1.Contact
  property_count: 9
  slug: august-health-com-august-api-integrations-models-contacts-v1-contact
- name: com.august.api.integrations.models.contacts.v1.CreateContactRequest
  property_count: 7
  slug: august-health-com-august-api-integrations-models-contacts-v1-create-contact-request
- name: com.august.api.integrations.models.facilities.v1.Facility
  property_count: 2
  slug: august-health-com-august-api-integrations-models-facilities-v1-facility
- name: com.august.api.integrations.models.immunizations.v1.Immunization
  property_count: 10
  slug: august-health-com-august-api-integrations-models-immunizations-v1-immunization
- name: com.august.api.integrations.models.incidents.v1.CreateIncidentOrNoteRequest.CreateIncidentRequest
  property_count: 6
  slug: august-health-com-august-api-integrations-models-incidents-v1-create-incident-or-note-request-create-incident-request
- name: com.august.api.integrations.models.incidents.v1.CreateIncidentOrNoteRequest.CreateNoteRequest
  property_count: 6
  slug: august-health-com-august-api-integrations-models-incidents-v1-create-incident-or-note-request-create-note-request
- name: com.august.api.integrations.models.incidents.v1.IncidentOrNote
  property_count: 9
  slug: august-health-com-august-api-integrations-models-incidents-v1-incident-or-note
- name: com.august.api.integrations.models.incidents.v1.PatchIncidentOrNoteRequest.PatchIncidentRequest
  property_count: 6
  slug: august-health-com-august-api-integrations-models-incidents-v1-patch-incident-or-note-request-patch-incident-request
- name: com.august.api.integrations.models.incidents.v1.PatchIncidentOrNoteRequest.PatchNoteRequest
  property_count: 6
  slug: august-health-com-august-api-integrations-models-incidents-v1-patch-incident-or-note-request-patch-note-request
- name: com.august.api.integrations.models.med_passes.v1.MedPass
  property_count: 4
  slug: august-health-com-august-api-integrations-models-med-passes-v1-med-pass
- name: com.august.api.integrations.models.medication_administrations.v1.MedicationAdministration
  property_count: 20
  slug: august-health-com-august-api-integrations-models-medication-administrations-v1-medication-administration
- name: com.august.api.integrations.models.medication_orders.v1.MedicationOrder
  property_count: 21
  slug: august-health-com-august-api-integrations-models-medication-orders-v1-medication-order
- name: com.august.api.integrations.models.organizations.v1.Organization
  property_count: 2
  slug: august-health-com-august-api-integrations-models-organizations-v1-organization
- name: com.august.api.integrations.models.people.v1.CreatePersonRequest
  property_count: 27
  slug: august-health-com-august-api-integrations-models-people-v1-create-person-request
- name: com.august.api.integrations.models.people.v1.Person
  property_count: 41
  slug: august-health-com-august-api-integrations-models-people-v1-person
- name: com.august.api.integrations.models.rooms.v1.Room
  property_count: 8
  slug: august-health-com-august-api-integrations-models-rooms-v1-room
- name: com.august.api.integrations.models.shifts.v1.Shift
  property_count: 4
  slug: august-health-com-august-api-integrations-models-shifts-v1-shift
- name: com.august.api.integrations.models.statements.v1.StatementSearchResult
  property_count: 8
  slug: august-health-com-august-api-integrations-models-statements-v1-statement-search-result
- name: com.august.api.integrations.models.tasks.v1.Task
  property_count: 14
  slug: august-health-com-august-api-integrations-models-tasks-v1-task
- name: com.august.api.integrations.models.tokens.v1.CreateTokenRequest.CreateTokenWithRefreshCredentials
  property_count: 1
  slug: august-health-com-august-api-integrations-models-tokens-v1-create-token-request-create-token-with-refresh-credentials
- name: com.august.api.integrations.models.tokens.v1.CreateTokenRequest.CreateTokenWithUserCredentials
  property_count: 1
  slug: august-health-com-august-api-integrations-models-tokens-v1-create-token-request-create-token-with-user-credentials
- name: com.august.api.integrations.models.tokens.v1.CreateTokenResponse
  property_count: 4
  slug: august-health-com-august-api-integrations-models-tokens-v1-create-token-response
- name: com.august.api.integrations.models.users.v1.ListUsersResponseItem
  property_count: 5
  slug: august-health-com-august-api-integrations-models-users-v1-list-users-response-item
- name: com.august.api.integrations.models.visitor_logs.v1.CreateVisitorLogRequest
  property_count: 8
  slug: august-health-com-august-api-integrations-models-visitor-logs-v1-create-visitor-log-request
- name: com.august.api.integrations.models.visitor_logs.v1.VisitorLogResponse
  property_count: 10
  slug: august-health-com-august-api-integrations-models-visitor-logs-v1-visitor-log-response
- name: com.august.api.integrations.models.vitals.v1.CreateVitalRequest
  property_count: 2
  slug: august-health-com-august-api-integrations-models-vitals-v1-create-vital-request
- name: com.august.api.integrations.models.vitals.v1.PatchVitalRequest
  property_count: 2
  slug: august-health-com-august-api-integrations-models-vitals-v1-patch-vital-request
- name: com.august.api.integrations.models.vitals.v1.VitalResponse
  property_count: 4
  slug: august-health-com-august-api-integrations-models-vitals-v1-vital-response
- name: com.august.api.integrations.models.webhooks.v1.CreateWebhookPortalAccessResponse
  property_count: 1
  slug: august-health-com-august-api-integrations-models-webhooks-v1-create-webhook-portal-access-response
- name: com.august.api.integrations.models.webhooks.v1.CreateWebhooksPortalUrlRequest
  property_count: 1
  slug: august-health-com-august-api-integrations-models-webhooks-v1-create-webhooks-portal-url-request
jsonld:
- class_count: 120
  name: August Health Context
  property_count: 236
  slug: august-health-context
layout: provider
modified: '2026-07-18'
name: August Health
nav: Providers
network: true
overview: 'August Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Admission Agreements (v1) API, Assessments (v1) API, Billing (v1) API, and 19 more. Tagged areas include Company, Healthcare, Electronic Health Records, Senior Living, and Elder Care.


  The August Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  August Health''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, and 37 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 1
  name: August Health Rate Limits
  slug: august-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: August Health API Rules
  rule_count: 14
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 2
  slug: august-health-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 58.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.16
  coverage:
    artifact_dirs: 37
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 78.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 22
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/august-health/august-health-2026-07-25T201720.png
security:
- kind: authentication
  name: August Health Authentication
  slug: august-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: August Health Domain Security
  slug: august-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: August Health Trust Center
  slug: august-health-trust-center
  summary_line: SOC 2, HIPAA, AICPA
skill_count: 4
skills:
- name: Keep a community's resident roster in sync
  slug: august-health-census-sync
  url: https://artifacts.apis.io/august-health/skills/august-health-census-sync.md
- name: Build a dining / point-of-sale integration
  slug: august-health-dining-integration
  url: https://artifacts.apis.io/august-health/skills/august-health-dining-integration.md
- name: Retrieve clinical data and write visit notes as an external provider
  slug: august-health-external-provider
  url: https://artifacts.apis.io/august-health/skills/august-health-external-provider.md
- name: Record a batch of collected payments as a deposit
  slug: august-health-record-deposit
  url: https://artifacts.apis.io/august-health/skills/august-health-record-deposit.md
slug: august-health
tags:
- Company
- Healthcare
- Electronic Health Records
- Senior Living
- Elder Care
- eMAR
- Billing
- Webhook
website: https://augusthealth.com
---
