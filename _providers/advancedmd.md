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
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 0
  name: AdvancedMD Agentic Access
  operation_count: 81
  slug: advancedmd-agentic-access
  summary_line: 81 operations · 19 acting
api_count: 3
apis:
- description: Developer-portal helper API that mints JWT client assertions for testing the FHIR Bulk Data workflow. Documented as POST /v1/fhir-jwks/token with a grant_type=client_credentials&alg=rsa body, authoriz
  name: AdvancedMD FHIR Bulk JWKS API
  slug: advancedmd-fhir-bulk-jwks-api
- description: 'Public, unauthenticated service base URL publication required of ONC-certified API suppliers. GET https://providerapi.advancedmd.com/v1/r4/endpoints returns a FHIR Bundle of Endpoint and Organization '
  name: AdvancedMD FHIR Endpoint Directory
  slug: advancedmd-fhir-endpoint-directory
- description: AdvancedMD's proprietary partner API family, published in both XML-RPC and REST formats, which lets developers build companion applications that replicate functionality available in the AdvancedMD use
  name: AdvancedMD Connect APIs
  slug: advancedmd-connect-apis
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The Authentication API from AdvancedMD — 1 operation(s) for authentication.
  name: AdvancedMD Authentication API
  phrasing_intents:
  - id: postAuthenticate
    intent: Log in to AdvancedMD
    question: How do I authenticate a user against AdvancedMD?
  phrasing_ops: 1
  slug: advancedmd-authentication-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Cancel Bulk Data Export API from AdvancedMD — 1 operation(s) for cancel bulk data export.
  name: AdvancedMD Cancel Bulk Data Export API
  phrasing_intents:
  - id: deleteV1FhirBulkStatus
    intent: Cancel a bulk FHIR data export
    question: How do I cancel a bulk FHIR data export that is still running?
  phrasing_ops: 1
  slug: advancedmd-cancel-bulk-data-export-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The CareTeam API from AdvancedMD — 3 operation(s) for careteam.
  name: AdvancedMD Care Team API
  phrasing_intents:
  - id: getCareTeam
    intent: Search care teams for a patient
    question: Who is on a patient's care team?
  - id: getCareTeamById
    intent: Get a care team
    question: How do I look up one care team by id?
  - id: CareTeamSearchUsingPOST
    intent: Search care teams with a POST body
    question: Can I search care teams using a POST body?
  phrasing_ops: 3
  slug: advancedmd-careteam-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Check Data Export Status API from AdvancedMD — 1 operation(s) for check data export status.
  name: AdvancedMD Check Data Export Status API
  phrasing_intents:
  - id: getV1FhirBulkStatus
    intent: Check a FHIR bulk export job
    question: Has my FHIR data export finished?
  phrasing_ops: 1
  slug: advancedmd-check-data-export-status-api
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The Clinical API from AdvancedMD — 15 operation(s) for clinical.
  name: AdvancedMD Clinical API
  phrasing_intents:
  - id: getClinicalAllergies
    intent: Get a patient's allergies
    question: What allergies does a patient have on file?
  - id: getClinicalAssessments
    intent: Get a patient's clinical assessments
    question: What assessments were made for a patient?
  - id: getClinicalGoals
    intent: Get a patient's clinical goals
    question: What clinical goals are set for a patient?
  - id: getClinicalHealthconcerns
    intent: Get a patient's health concerns
    question: What health concerns does a patient have?
  - id: getClinicalImmunizations
    intent: Get a patient's immunizations
    question: What vaccines has a patient received?
  - id: getClinicalImplanteddevices
    intent: Get a patient's implanted devices
    question: What implanted devices does a patient have?
  - id: getClinicalMedications
    intent: Get a patient's medications
    question: What medications is a patient on?
  - id: getClinicalOrders
    intent: Get a patient's clinical orders
    question: What orders have been placed for a patient?
  phrasing_ops: 15
  slug: advancedmd-clinical-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Condition API from AdvancedMD — 3 operation(s) for condition.
  name: AdvancedMD Condition API
  phrasing_intents:
  - id: getCondition
    intent: Search a patient's conditions
    question: How do I find a patient's problem list items?
  - id: getConditionById
    intent: Get a condition by id
    question: How do I look up one condition by its id?
  - id: ConditionsSearchUsingPOST
    intent: Search conditions with a POST body
    question: Can I search conditions using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-condition-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Coverage API from AdvancedMD — 3 operation(s) for coverage.
  name: AdvancedMD Coverage API
  phrasing_intents:
  - id: getCoverage
    intent: Search coverage resources
    question: How do I find a patient's insurance coverage?
  - id: getCoverageById
    intent: Get a coverage record
    question: How do I look up one insurance coverage record by id?
  - id: CoverageSearchUsingPOST
    intent: Search coverage records with a POST body
    question: Can I send a coverage search as a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-coverage-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Device API from AdvancedMD — 3 operation(s) for device.
  name: AdvancedMD Device API
  phrasing_intents:
  - id: getDevice
    intent: Search devices
    question: How do I find devices used by a patient?
  - id: getDeviceById
    intent: Get a device
    question: How do I look up one device by id?
  - id: DeviceSearchUsingPOST
    intent: Search devices with a POST body
    question: Can I send device search criteria in a POST body?
  phrasing_ops: 3
  slug: advancedmd-device-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The DiagnosticReport API from AdvancedMD — 3 operation(s) for diagnosticreport.
  name: AdvancedMD Diagnostic Report API
  phrasing_intents:
  - id: getDiagnosticReport
    intent: Search diagnostic reports
    question: How do I find a patient's lab or imaging results?
  - id: getDiagnosticReportById
    intent: Get a diagnostic report
    question: How do I fetch one lab result by its ID?
  - id: DiagnosticReportsSearchUsingPOST
    intent: Search diagnostic reports with a POST body
    question: Can I search diagnostic reports using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-diagnosticreport-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Encounter API from AdvancedMD — 2 operation(s) for encounter.
  name: AdvancedMD Encounter API
  phrasing_intents:
  - id: getEncounter
    intent: Search encounters
    question: How do I find an encounter by date or status?
  - id: getEncounterById
    intent: Get an encounter
    question: How do I fetch one encounter by its id?
  phrasing_ops: 2
  slug: advancedmd-encounter-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Get FHIR Entity API from AdvancedMD — 1 operation(s) for get fhir entity.
  name: AdvancedMD Get FHIR Entity API
  phrasing_intents:
  - id: getV1FhirBulkFhirResourceByBatchIdByFhirEntity
    intent: Get one FHIR entity from a bulk export batch
    question: Can I fetch a single FHIR resource type from a bulk export batch?
  phrasing_ops: 1
  slug: advancedmd-get-fhir-entity-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Goal API from AdvancedMD — 3 operation(s) for goal.
  name: AdvancedMD Goal API
  phrasing_intents:
  - id: getGoal
    intent: Search a patient's care goals
    question: How do I find the care goals set for a patient?
  - id: getGoalById
    intent: Get one care goal
    question: How do I read a single goal by its id?
  - id: GoalSearchUsingPOST
    intent: Search goals with a POST body
    question: Can I send a goal search in a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-goal-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Immunization API from AdvancedMD — 3 operation(s) for immunization.
  name: AdvancedMD Immunization API
  phrasing_intents:
  - id: getImmunization
    intent: List immunizations for a patient
    question: Which vaccines has a patient received?
  - id: getImmunizationById
    intent: Get one immunization record
    question: What details are on a single vaccine record?
  - id: ImmunizationsSearchUsingPOST
    intent: Search immunizations with a POST body
    question: Can I search immunizations using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-immunization-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Location API from AdvancedMD — 2 operation(s) for location.
  name: AdvancedMD Location API
  phrasing_intents:
  - id: getLocation
    intent: Find a clinic or provider location
    question: How do I find a clinic by name or address?
  - id: getLocationById
    intent: Get a location by ID
    question: How do I look up one location by its ID?
  phrasing_ops: 2
  slug: advancedmd-location-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The MedicationDispense API from AdvancedMD — 3 operation(s) for medicationdispense.
  name: AdvancedMD Medication Dispense API
  phrasing_intents:
  - id: getMedicationDispense
    intent: Search medication dispenses
    question: Which medications have I been dispensed?
  - id: getMedicationDispenseById
    intent: Get a medication dispense
    question: What are the details of one medication dispense?
  - id: MedicationDispenseSearchUsingPOST
    intent: Search dispenses with a POST body
    question: Can I search dispenses using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-medicationdispense-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Observation API from AdvancedMD — 3 operation(s) for observation.
  name: AdvancedMD Observation API
  phrasing_intents:
  - id: getObservation
    intent: Search a patient's observations
    question: How do I pull a patient's lab results or vitals from the FHIR server?
  - id: getObservationById
    intent: Get one observation by id
    question: How do I fetch a single observation resource by its id?
  - id: ObservationsSearchUsingPOST
    intent: Search a patient's observations
    question: How do I pull a patient's vital signs from a US Core server?
  phrasing_ops: 3
  slug: advancedmd-observation-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Obtain Access Token API from AdvancedMD — 1 operation(s) for obtain access token.
  name: AdvancedMD Obtain Access Token API
  phrasing_intents:
  - id: postV1Oauth2Token
    intent: Request a backend services access token
    question: How does a trusted B2B partner get an access token for backend services?
  phrasing_ops: 1
  slug: advancedmd-obtain-access-token-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Organization API from AdvancedMD — 2 operation(s) for organization.
  name: AdvancedMD Organization API
  phrasing_intents:
  - id: getOrganization
    intent: Search organizations
    question: How do I find a healthcare organization by name?
  - id: getOrganizationById
    intent: Get an organization
    question: How do I look up one organization by id?
  phrasing_ops: 2
  slug: advancedmd-organization-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Patient API from AdvancedMD — 3 operation(s) for patient.
  name: AdvancedMD Patient API
  phrasing_intents:
  - id: getPatient
    intent: Search patients by name, birthdate or identifier
    question: How do I find a patient by name and birthdate?
  - id: getPatientById
    intent: Get a patient by ID
    question: How do I fetch one patient's record by its ID?
  - id: PatientsSearchUsingPOST
    intent: Search patients with a POST body
    question: Can I search patients using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-patient-api
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The Patient Demographics API from AdvancedMD — 1 operation(s) for patient demographics.
  name: AdvancedMD Patient Demographics API
  phrasing_intents:
  - id: getDemographicsPatientsByPatientid
    intent: Get a patient's demographics
    question: What demographic details are stored for a patient?
  phrasing_ops: 1
  slug: advancedmd-patient-demographics-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Practitioner API from AdvancedMD — 2 operation(s) for practitioner.
  name: AdvancedMD Practitioner API
  phrasing_intents:
  - id: getPractitioner
    intent: Search practitioners
    question: How do I look up a practitioner by NPI or name?
  - id: getPractitionerById
    intent: Get a practitioner
    question: How do I fetch one practitioner by id?
  phrasing_ops: 2
  slug: advancedmd-practitioner-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Procedure API from AdvancedMD — 3 operation(s) for procedure.
  name: AdvancedMD Procedure API
  phrasing_intents:
  - id: getProcedure
    intent: Search procedures
    question: Which procedures were performed on a patient?
  - id: getProcedureById
    intent: Get a procedure
    question: How do I look up one procedure by its id?
  - id: ProceduresSearchUsingPOST
    intent: Search procedures with a POST body
    question: Can I send a procedure search in a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-procedure-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The Provenance API from AdvancedMD — 1 operation(s) for provenance.
  name: AdvancedMD Provenance API
  phrasing_intents:
  - id: getProvenanceById
    intent: Get a provenance record
    question: How do I look up who changed a resource and when?
  phrasing_ops: 1
  slug: advancedmd-provenance-api
- baseURL: https://providerapi.advancedmd.com/v1/r4
  baseurl_source: declared
  description: The RelatedPerson API from AdvancedMD — 3 operation(s) for relatedperson.
  name: AdvancedMD Related Person API
  phrasing_intents:
  - id: getRelatedPerson
    intent: Search related persons for a patient
    question: How do I find the people related to a patient?
  - id: getRelatedPersonById
    intent: Get a related person
    question: How do I look up one related person by id?
  - id: RelatedPersonSearchUsingPOST
    intent: Search related persons with a POST body
    question: Can I POST a related person search body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-relatedperson-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: contract
  description: The Start Bulk Data Export API from AdvancedMD — 1 operation(s) for start bulk data export.
  name: AdvancedMD Start Bulk Data Export API
  phrasing_intents:
  - id: getV1R4GroupByGroupId$export
    intent: Start a FHIR bulk data export
    question: How do I export all FHIR resources for a group?
  phrasing_ops: 1
  slug: advancedmd-start-bulk-data-export-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Allergy Intolerance API from AdvancedMD — 3 operation(s) for allergy intolerance.
  name: AdvancedMD Allergy Intolerance API
  phrasing_intents:
  - id: getAllergyIntolerance
    intent: Search allergy intolerances
    question: Which allergies and intolerances does a patient have?
  - id: getAllergyIntoleranceById
    intent: Get an allergy intolerance
    question: How do I look up one allergy intolerance by ID?
  - id: AllergyIntolerancesSearchUsingPOST
    intent: Search allergies with a POST body
    question: Can I search allergies using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-allergy-intolerance-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Care plan API from AdvancedMD — 3 operation(s) for care plan.
  name: AdvancedMD Care plan API
  phrasing_intents:
  - id: getCarePlan
    intent: Search care plans
    question: Which care plans exist for a patient?
  - id: getCarePlanById
    intent: Get a care plan by ID
    question: How do I fetch one care plan by its ID?
  - id: CarePlansSearchUsingPOST
    intent: Search care plans with a POST body
    question: Can I send care plan search criteria in a POST body?
  phrasing_ops: 3
  slug: advancedmd-care-plan-api
- baseURL: https://ptapi.advancedmd.com/pt-api
  baseurl_source: contract
  description: The CCDA API from AdvancedMD — 1 operation(s) for ccda.
  name: AdvancedMD CCDA API
  phrasing_intents:
  - id: getClinicalEpisodesummaries
    intent: Get a patient's clinical episode summaries
    question: Can I pull a patient's clinical summaries as C-CDA XML?
  phrasing_ops: 1
  slug: advancedmd-ccda-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Document Reference API from AdvancedMD — 4 operation(s) for document reference.
  name: AdvancedMD Document Reference API
  phrasing_intents:
  - id: getDocumentReference
    intent: Search a patient's document references
    question: How do I find a patient's scanned documents and clinical notes?
  - id: getDocumentReferenceById
    intent: Get a document reference by id
    question: How do I fetch one document reference by its id?
  - id: DocumentReferenceFetchDocref
    intent: Fetch document references for a patient
    question: How do I get references to a patient's documents?
  - id: DocumentReferencesSearchUsingPOST
    intent: Search a patient's document references
    question: How do I find a patient's medical records documents?
  phrasing_ops: 4
  slug: advancedmd-document-reference-api
- baseURL: https://providerapi.advancedmd.com
  baseurl_source: declared
  description: The Medication Request API from AdvancedMD — 3 operation(s) for medication request.
  name: AdvancedMD Medication Request API
  phrasing_intents:
  - id: getMedicationRequest
    intent: Search a patient's medication orders
    question: Which medications have been prescribed to a patient?
  - id: getMedicationRequestById
    intent: Get a medication order by id
    question: How do I look up one medication order by its id?
  - id: MedicationRequestSearchUsingPOST
    intent: Search medication orders with a POST body
    question: Can I search medication orders using a POST body instead of query parameters?
  phrasing_ops: 3
  slug: advancedmd-medication-request-api
artifact_total: 48
collections:
- collection_type: open
  name: AdvancedMD Application Access APIs
  slug: open-advancedmd-application-access-apis-swagger
- collection_type: open
  name: FHIR Bulk API
  slug: open-advancedmd-fhir-bulk-api
- collection_type: open
  name: FHIR Single API - US Core 6.1.0
  slug: open-advancedmd-fhir-single-api
common:
- group: other
  href: https://artifacts.apis.io/advancedmd/capabilities/advancedmd-capability-edges.yml
  title: AdvancedMD Business Capability Map
  type: CapabilityMap
  url: capabilities/advancedmd-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/overlays/advancedmd-fhir-single-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advancedmd-fhir-single-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/advancedmd/overlays/advancedmd-fhir-bulk-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advancedmd-fhir-bulk-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/advancedmd/overlays/advancedmd-application-access-apis-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/advancedmd-application-access-apis-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/advancedmd/agentic-access/advancedmd-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/advancedmd-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/advancedmd/security/advancedmd-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advancedmd-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/advancedmd/authentication/advancedmd-authentication.yml
  title: ''
  type: Authentication
  url: authentication/advancedmd-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.advancedmd.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fhir.advancedmd.com/
- group: start
  title: ''
  type: Portal
  url: https://developer.advancedmd.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.advancedmd.com/group-practice/developer-solutions/
- group: docs
  title: ''
  type: APIReference
  url: https://fhir.advancedmd.com/fhir/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://fhir.advancedmd.com/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://fhir.advancedmd.com/fhir/launch-and-authorization
- group: other
  href: https://artifacts.apis.io/advancedmd/fhir/advancedmd-fhir-r4-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: fhir/advancedmd-fhir-r4-capabilitystatement.json
- group: other
  href: https://artifacts.apis.io/advancedmd/fhir/advancedmd-smart-configuration.json
  title: ''
  type: SMARTConfiguration
  url: fhir/advancedmd-smart-configuration.json
- group: other
  href: https://artifacts.apis.io/advancedmd/fhir/advancedmd-openid-configuration.json
  title: ''
  type: OpenIDConfiguration
  url: fhir/advancedmd-openid-configuration.json
- group: operate
  title: ''
  type: FAQ
  url: https://fhir.advancedmd.com/faq-s
- group: start
  title: ''
  type: SignUp
  url: https://www.advancedmd.com/api-connection-request/
- group: start
  title: ''
  type: Login
  url: https://login.advancedmd.com/
- group: operate
  title: ''
  type: Support
  url: https://www.advancedmd.com/support/interoperability/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.advancedmd.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.advancedmd.com/software-pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.advancedmd.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.advancedmd.com/blog/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AdvancedMD
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fhir.advancedmd.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.advancedmd.com/privacy-notice/
- group: auth
  title: ''
  type: Security
  url: https://www.advancedmd.com/medical-office-software/security/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.advancedmd.com/support/
- group: auth
  title: ''
  type: Compliance
  url: https://www.advancedmd.com/ai-information
- group: design
  href: https://artifacts.apis.io/advancedmd/conformance/advancedmd-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advancedmd-conformance.yml
- group: auth
  href: https://artifacts.apis.io/advancedmd/scopes/advancedmd-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/advancedmd-scopes.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/conventions/advancedmd-conventions.yml
  title: ''
  type: Conventions
  url: conventions/advancedmd-conventions.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/conventions/advancedmd-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/advancedmd-conventions.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/errors/advancedmd-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/advancedmd-problem-types.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/lifecycle/advancedmd-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/advancedmd-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/advancedmd/rate-limits/advancedmd-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/advancedmd-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/advancedmd/plans/advancedmd-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/advancedmd-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/advancedmd/sandbox/advancedmd-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/advancedmd-sandbox.yml
- group: design
  href: https://artifacts.apis.io/advancedmd/data-model/advancedmd-data-model.yml
  title: ''
  type: DataModel
  url: data-model/advancedmd-data-model.yml
- group: agent
  href: https://artifacts.apis.io/advancedmd/well-known/advancedmd-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advancedmd-well-known.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/well-known/advancedmd-jwks.json
  title: ''
  type: JSONWebKeySet
  url: well-known/advancedmd-jwks.json
- group: build
  href: https://artifacts.apis.io/advancedmd/packages/advancedmd-packages.yml
  title: ''
  type: Packages
  url: packages/advancedmd-packages.yml
- group: agent
  href: https://artifacts.apis.io/advancedmd/llms/advancedmd-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advancedmd-llms.txt
- group: agent
  href: https://artifacts.apis.io/advancedmd/mcp/advancedmd-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/advancedmd-mcp.yml
- group: build
  href: https://artifacts.apis.io/advancedmd/mcp/advancedmd-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/advancedmd-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/advancedmd/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/advancedmd/terms/advancedmd-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/advancedmd-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/privacy/advancedmd-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/advancedmd-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/compliance/advancedmd-compliance.yml
  title: ''
  type: Attestations
  url: compliance/advancedmd-compliance.yml
- group: other
  href: https://artifacts.apis.io/advancedmd/eligibility/advancedmd-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/advancedmd-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/advancedmd/data-license/advancedmd-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/advancedmd-data-license.yml
created: '2026-07-27'
description: AdvancedMD is a cloud practice-management, medical-billing and electronic health record (EHR) software company founded in 1999 and headquartered in South Jordan, Utah, serving independent ambulatory practices, mental-health and physical-medicine clinics, med spas and medical-billing services across the United States. A standalone company again since Francisco Partners acquired it from Global Payments in December 2024, AdvancedMD operates two clearly separated developer surfaces. The first is a public, no-cost HL7 FHIR R4 (4.0.1) read-only API estate published for ONC (g)(10) Cures Act certification at fhir.advancedmd.com, aligned to the US Core 6.1.0 Implementation Guide, authorized with SMART-on-FHIR OAuth 2.0 and covering both single-patient access and FHIR Bulk Data Access group export. The second is a gated proprietary Connect API estate (REST and XML-RPC) plus an ODBC data-access driver, which require a signed Certified API Developer Agreement with licensing and support
  fees before sandbox or production credentials are issued.
finops:
- has_sources: true
  method: derived
  name: AdvancedMD Finops
  primary_unit: provider
  service_category: ''
  slug: advancedmd-finops
  template: false
image: https://www.advancedmd.com/wp-content/uploads/2025/06/cropped-bird_solid_5121-300x300.png
layout: provider
modified: '2026-08-15'
name: AdvancedMD
nav: Providers
network: true
overview: 'AdvancedMD publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Authentication API, Cancel Bulk Data Export API, Care Team API, and 30 more. Tagged areas include Healthcare, United States, Electronic Health Records, Practice Management, and Medical Billing.


  The AdvancedMD catalog on APIs.io includes 1 Spectral governance ruleset.


  AdvancedMD''s developer surface includes authentication, developer portal, documentation, API reference, getting-started guide, FAQ, signup flow, and 46 more developer resources.'
plans:
- name: AdvancedMD Plans Pricing
  plan_count: 15
  slug: advancedmd-plans-pricing
- name: AdvancedMD Price Estimates
  plan_count: 0
  slug: advancedmd-price-estimates
random_paper: 31
rate_limits:
- limit_count: 0
  name: AdvancedMD Rate Limits
  slug: advancedmd-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: AdvancedMD API Rules
  rule_count: 47
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 9
  slug: advancedmd-rules
scopes:
- name: AdvancedMD Scopes
  scope_count: 128
  slug: advancedmd-scopes
  summary_line: 128 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.73
      facet: regulatory
      mean: 12.1
      score: 50.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.42
  coverage:
    artifact_dirs: 39
    catalog_earned: 54.5
    catalog_earned_first_party: 12.0
    catalog_gap: 60.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 31.8
    contract_quality: 59.6
    developer_ergonomics: 32.0
    discoverability: 69.6
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 50.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/advancedmd/advancedmd-2026-08-07T160939.png
security:
- kind: authentication
  name: AdvancedMD Authentication
  slug: advancedmd-authentication
  summary_line: oauth2/openIdConnect/apiKey/http · 7 schemes
- kind: domain-security
  name: AdvancedMD Domain Security
  slug: advancedmd-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Pull a patient's clinical record with the Application Access APIs
  slug: advancedmd-application-access-clinical-pull
  url: https://artifacts.apis.io/advancedmd/skills/advancedmd-application-access-clinical-pull.md
- name: Export a patient group with FHIR Bulk Data
  slug: advancedmd-bulk-group-export
  url: https://artifacts.apis.io/advancedmd/skills/advancedmd-bulk-group-export.md
- name: Launch a SMART app and read a patient's record
  slug: advancedmd-smart-patient-launch
  url: https://artifacts.apis.io/advancedmd/skills/advancedmd-smart-patient-launch.md
slug: advancedmd
tags:
- Healthcare
- United States
- Electronic Health Records
- Practice Management
- Medical Billing
- FHIR
- HL7
- SMART on FHIR
- US Core
- Interoperability
- Revenue Cycle Management
- Scheduling
website: https://www.advancedmd.com/
---
