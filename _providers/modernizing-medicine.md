---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ModMed Agentic Access
  operation_count: 125
  slug: modernizing-medicine-agentic-access
  summary_line: 125 operations · 20 acting
api_count: 4
apis:
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Appoitments and Slots Details
  name: ModMed Appointments and Slots API
  phrasing_intents:
  - id: getFhirV2AppointmentById
    intent: Get one appointment by ID
    question: How do I look up a single appointment by its ID?
  - id: putFhirV2AppointmentById
    intent: Update an appointment
    question: How do I change the date or status of an existing appointment?
  - id: getFhirV2Appointment
    intent: List appointments for a practice
    question: Which appointments are booked for a practice today?
  - id: postFhirV2Appointment
    intent: Create an appointment
    question: How do I book a new appointment for a patient?
  - id: getFhirV2Slot
    intent: Find open slots for an appointment type
    question: Which time slots are open for a new patient appointment?
  phrasing_ops: 5
  slug: modernizing-medicine-appointments-and-slots-api
- baseURL: https://sso.ema.md
  baseurl_source: contract
  description: SMART-on-FHIR OAuth 2.0 endpoints.
  name: ModMed Authentication API
  phrasing_intents:
  - id: getAuthRealmsFhirProtocolOpenidConnectAuth
    intent: Start the SMART authorization code flow
    question: How do I begin a SMART App Launch authorization code flow?
  - id: postAuthRealmsFhirProtocolOpenidConnectToken
    intent: Exchange an authorization code for tokens
    question: How do I exchange a SMART authorization code for tokens?
  - id: postWsOauth2Grant
    intent: Get a legacy password grant token
    question: How do I get an access token with a username and password?
  - id: postAuthRealmsEmaFhirProtocolOpenidConnectToken
    intent: Get an EMA client credentials token
    question: How do I get an access token for my EMA application?
  phrasing_ops: 4
  slug: modernizing-medicine-authentication-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  conformant_ops: 0
  description: Capability Statement
  name: ModMed Capability Statement API
  phrasing_intents:
  - id: getMetadata
    intent: Get the FHIR CapabilityStatement
    question: Which FHIR resources and interactions does the server support?
  - id: getFhirV2Metadata
    intent: Get the FHIR v2 CapabilityStatement
    question: What does the FHIR v2 server support?
  phrasing_ops: 2
  slug: modernizing-medicine-capability-statement-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The CareTeam FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-careteam'
  name: ModMed Care Team API
  phrasing_intents:
  - id: getCareTeamById
    intent: Read a Certified Care Team
    question: Can I look up a care team by its ID?
  - id: getCareTeam
    intent: Search care teams
    question: Which care teams are active for a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-careteam-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Charges/Financial details
  name: ModMed Charges/Financial API
  phrasing_intents:
  - id: getFhirV2Account
    intent: Look up a patient's account
    question: How do I find the account record for a patient?
  - id: getFhirV2ChargeItemCHG|{id}
    intent: Get one charge item
    question: How do I read a single charge item by its id?
  - id: getFhirV2ChargeItemINBOUND|{id}
    intent: Get one inbound charge
    question: How do I view a charge that was imported from another system?
  - id: getFhirV2ChargeItemINBOUND
    intent: List inbound charges
    question: Which charges were imported into the practice from another system?
  - id: getFhirV2ChargeItem
    intent: List a practice's charge items
    question: Which charges have been created for a patient?
  - id: postFhirV2ChargeItem
    intent: Submit charges into the practice management system
    question: How do I bill a patient from an external billing system?
  - id: getFhirV2RelatedPersonById
    intent: Get a patient's related person
    question: How do I look up a patient's family member or caregiver?
  phrasing_ops: 7
  slug: modernizing-medicine-charges-financial-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Clinical Data/Clipboard details
  name: ModMed Clinical Data/Clipboard API
  phrasing_intents:
  - id: getFhirV2AllergyIntoleranceById
    intent: Get one allergy intolerance
    question: How do I look up a single allergy intolerance by its ID?
  - id: putFhirV2AllergyIntoleranceById
    intent: Update an allergy intolerance
    question: Can I edit an existing allergy intolerance record?
  - id: getFhirV2AllergyIntolerance
    intent: Search allergy intolerances
    question: Which allergy intolerances does a patient have?
  - id: postFhirV2AllergyIntolerance
    intent: Create an allergy intolerance
    question: How do I record a new allergy intolerance for a patient?
  - id: getFhirV2ConditionById
    intent: Get one condition
    question: How do I look up a single condition by its ID?
  - id: putFhirV2ConditionById
    intent: Update a condition
    question: Can I edit an existing condition record?
  - id: getFhirV2Condition
    intent: Search conditions
    question: Which conditions are on a patient's problem list?
  - id: postFhirV2Condition
    intent: Create a condition
    question: How do I record a new condition on a patient?
  phrasing_ops: 18
  slug: modernizing-medicine-clinical-data-clipboard-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Condition FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-condition'
  name: ModMed Condition API
  phrasing_intents:
  - id: getConditionById
    intent: Read a condition
    question: How do I read one condition by its ID?
  - id: getCondition
    intent: Search conditions
    question: How do I find a patient's conditions by code?
  phrasing_ops: 2
  slug: modernizing-medicine-condition-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Coverage FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-coverage'
  name: ModMed Coverage API
  phrasing_intents:
  - id: getCoverageById
    intent: Get one patient coverage record
    question: What does a single patient coverage record contain?
  - id: getCoverage
    intent: Search patient coverage records
    question: Which patient coverages match a patient ID?
  phrasing_ops: 2
  slug: modernizing-medicine-coverage-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Device FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-implantable-device'
  name: ModMed Device API
  phrasing_intents:
  - id: getDeviceById
    intent: Look up a certified device
    question: How do I look up a certified device in Modernizing Medicine?
  - id: getDevice
    intent: Search certified devices
    question: Which certified devices are of a given type?
  phrasing_ops: 2
  slug: modernizing-medicine-device-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The DiagnosticReport FHIR resource type
  name: ModMed Diagnostic Report API
  phrasing_intents:
  - id: getDiagnosticReportById
    intent: Read a diagnostic report
    question: How do I fetch one lab or imaging report by its id?
  - id: getDiagnosticReport
    intent: Search diagnostic reports
    question: Which pathology reports were issued to a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-diagnosticreport-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Documents details
  name: ModMed Documents API
  phrasing_intents:
  - id: getFhirV2DocumentReferenceById
    intent: Get a document reference by ID
    question: Can I fetch one uploaded document by its ID?
  - id: getFhirV2DocumentReference
    intent: Search a patient's uploaded documents
    question: How do I pull all documents uploaded for a patient?
  - id: postFhirV2DocumentReference
    intent: Upload a document from an S3 URL to EMA
    question: How do I upload a document from an S3 URL into EMA?
  phrasing_ops: 3
  slug: modernizing-medicine-documents-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Encounter FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-encounter'
  name: ModMed Encounter API
  phrasing_intents:
  - id: getEncounterById
    intent: Get one encounter
    question: How do I look up a single encounter by ID?
  - id: getEncounter
    intent: Search encounters
    question: How do I find encounters for a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-encounter-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Encounters/Visits details
  name: ModMed Encounters/Visits API
  phrasing_intents:
  - id: getFhirV2EncounterById
    intent: Get one patient encounter
    question: How do I look up a single patient encounter by ID?
  - id: getFhirV2Encounter
    intent: List encounters for a practice
    question: How do I list all encounters for a practice?
  phrasing_ops: 2
  slug: modernizing-medicine-encounters-visits-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  conformant_ops: 0
  description: The Endpoint FHIR resource type
  name: ModMed Endpoint API
  phrasing_intents:
  - id: getEndpointById
    intent: Look up a FHIR endpoint
    question: How do I read one FHIR endpoint by its ID?
  - id: getEndpoint
    intent: Find FHIR endpoints by name or organization
    question: Which FHIR endpoints are registered for a practice?
  phrasing_ops: 2
  slug: modernizing-medicine-endpoint-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Goal FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-goal'
  name: ModMed Goal API
  phrasing_intents:
  - id: getGoalById
    intent: Read a patient goal
    question: What is the status of a specific patient goal?
  - id: getGoal
    intent: Search patient goals
    question: Which patient goals are still active?
  phrasing_ops: 2
  slug: modernizing-medicine-goal-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Group FHIR resource type
  name: ModMed Group API
  phrasing_intents:
  - id: getGroup$export
    intent: Export all groups
    question: How do I export every group in the practice?
  - id: getGroupById$export
    intent: Export a group
    question: How do I export one group?
  - id: getGroupById
    intent: Read a group
    question: How do I read a single group?
  phrasing_ops: 3
  slug: modernizing-medicine-group-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Immunization FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-immunization'
  name: ModMed Immunization API
  phrasing_intents:
  - id: getImmunizationById
    intent: Get one immunization record
    question: How do I look up a single vaccine administration record by ID?
  - id: getImmunization
    intent: Search immunization records
    question: How do I find a patient's vaccine records by date?
  phrasing_ops: 2
  slug: modernizing-medicine-immunization-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Insurance Details
  name: ModMed Insurance API
  phrasing_intents:
  - id: getFhirV2CoverageById
    intent: Look up a patient's insurance coverage
    question: How do I find the details of a patient's insurance coverage by ID?
  - id: putFhirV2CoverageById
    intent: Update an insurance coverage record
    question: How do I change the details of an existing insurance coverage?
  - id: getFhirV2Coverage
    intent: Search insurance coverage records
    question: Which insurance coverages belong to a patient?
  - id: postFhirV2Coverage
    intent: Create an insurance coverage record
    question: How do I add a new insurance coverage for a patient?
  - id: getFhirV2InsurancePlanById
    intent: Look up an insurance plan
    question: How do I get the details of a particular insurance plan?
  - id: getFhirV2InsurancePlan
    intent: List insurance plans for a firm
    question: What insurance plans does a practice offer?
  - id: getFhirV2OrganizationById
    intent: Look up a payer or provider organization
    question: How do I find the details of a payer or provider organization by ID?
  - id: getFhirV2Organization
    intent: Search referring institutions and providers
    question: Which referring institutions or providers match a name?
  phrasing_ops: 9
  slug: modernizing-medicine-insurance-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Location FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-location'
  name: ModMed Location API
  phrasing_intents:
  - id: getLocationById
    intent: Get one certified location
    question: How do I look up a single certified location by ID?
  - id: getLocation
    intent: Search certified locations
    question: Which certified locations are in a given city or postal code?
  phrasing_ops: 2
  slug: modernizing-medicine-location-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Locations/Facilities details
  name: ModMed Locations/Facilities API
  phrasing_intents:
  - id: getFhirV2LocationById
    intent: Get one practice location
    question: How do I look up a single practice location by its ID?
  - id: getFhirV2Location
    intent: List practice locations
    question: Which practice locations does Modernizing Medicine serve?
  phrasing_ops: 2
  slug: modernizing-medicine-locations-facilities-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Medication FHIR resource type<br/>Base profile: http://hl7.org/fhir/StructureDefinition/Medication'
  name: ModMed Medication API
  phrasing_intents:
  - id: getMedicationById
    intent: Get a medication by ID
    question: How do I look up a medication by its ID?
  phrasing_ops: 1
  slug: modernizing-medicine-medication-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The MedicationDispense API from ModMed — 2 operation(s) for medicationdispense.
  name: ModMed Medication Dispense API
  phrasing_intents:
  - id: getMedicationDispenseById
    intent: Read a medication dispensing record
    question: How do I look up how much of a drug was dispensed to a patient?
  - id: getMedicationDispense
    intent: Search medication dispense records
    question: Which medications have been dispensed to a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-medicationdispense-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Observation FHIR resource type
  name: ModMed Observation API
  phrasing_intents:
  - id: getObservationById
    intent: Get one observation
    question: How do I fetch a single observation by its ID?
  - id: getObservation
    intent: Search observations
    question: How do I find a patient's vital signs?
  phrasing_ops: 2
  slug: modernizing-medicine-observation-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The OperationDefinition FHIR resource type<br/>Base profile: http://hl7.org/fhir/StructureDefinition/OperationDefinition'
  name: ModMed Operation Definition API
  phrasing_intents:
  - id: getOperationDefinitionById
    intent: Read a FHIR operation definition
    question: How do I fetch the details of a FHIR operation definition by its id?
  phrasing_ops: 1
  slug: modernizing-medicine-operationdefinition-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Organization FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-organization'
  name: ModMed Organization API
  phrasing_intents:
  - id: getOrganizationById
    intent: Look up a certified organization
    question: How do I look up a certified organization by ID?
  - id: getOrganization
    intent: Search certified organizations
    question: Which certified organizations match a name or address?
  phrasing_ops: 2
  slug: modernizing-medicine-organization-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Patient FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-patient'
  name: ModMed Patient API
  phrasing_intents:
  - id: getPatient$export
    intent: Export all patients as FHIR Bundle
    question: How do I export every patient in the practice as a FHIR Bundle?
  - id: getPatientById$export
    intent: Export one patient as a FHIR Bundle
    question: How do I export a single patient's record as a FHIR Bundle?
  - id: getPatientById
    intent: Read a patient record
    question: How do I read a patient's demographics and clinical record?
  - id: getPatient
    intent: Search Patient resources
    question: How do I find a patient by birthdate?
  - id: getFhirV2PatientById
    intent: Read a patient by its MMI ID
    question: How do I read a patient record using its Modernizing Medicine ID?
  - id: putFhirV2PatientById
    intent: Update a Patient resource
    question: How do I correct the address on a patient's record?
  - id: getFhirV2Patient
    intent: Search patients via the v2 FHIR API
    question: How do I search patients using the v2 FHIR endpoint?
  - id: postFhirV2Patient
    intent: Create a patient record
    question: How do I create a new patient record through the v2 FHIR API?
  phrasing_ops: 8
  slug: modernizing-medicine-patient-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Practitioner FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-practitioner'
  name: ModMed Practitioner API
  phrasing_intents:
  - id: getPractitionerById
    intent: Get a practitioner by ID
    question: How do I look up one practitioner's record by its ID?
  - id: getPractitioner
    intent: Search practitioners
    question: How do I find a practitioner by email address?
  phrasing_ops: 2
  slug: modernizing-medicine-practitioner-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Procedure FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-procedure'
  name: ModMed Procedure API
  phrasing_intents:
  - id: getProcedureById
    intent: Get a procedure
    question: How do I look up one procedure by ID?
  - id: getProcedure
    intent: Search procedures
    question: Which procedures did a patient have?
  phrasing_ops: 2
  slug: modernizing-medicine-procedure-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The Provenance FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-provenance'
  name: ModMed Provenance API
  phrasing_intents:
  - id: getProvenanceById
    intent: Get a provenance record
    question: How do I read the provenance of a specific resource?
  - id: getProvenance
    intent: Search provenance records
    question: Who changed a particular resource and when?
  phrasing_ops: 2
  slug: modernizing-medicine-provenance-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Providers details
  name: ModMed Providers and Referring Providers API
  phrasing_intents:
  - id: getFhirV2PractitionerById
    intent: Get a provider by ID
    question: How do I look up a provider's details when I have their ID?
  - id: getFhirV2Practitioner
    intent: Search providers
    question: How do I find a referring provider by name or email?
  - id: postFhirV2Practitioner
    intent: Create a referring provider
    question: How do I add a new referring provider to the system?
  phrasing_ops: 3
  slug: modernizing-medicine-providers-and-referring-providers-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Questionnaire API from ModMed — 2 operation(s) for questionnaire.
  name: ModMed Questionnaire API
  phrasing_intents:
  - id: getQuestionnaireById
    intent: Get a questionnaire by ID
    question: How do I fetch one questionnaire definition by its ID?
  - id: getQuestionnaire
    intent: Search questionnaires by code
    question: How do I find questionnaires that have a particular code?
  phrasing_ops: 2
  slug: modernizing-medicine-questionnaire-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The QuestionnaireResponse API from ModMed — 2 operation(s) for questionnaireresponse.
  name: ModMed Questionnaire Response API
  phrasing_intents:
  - id: getQuestionnaireResponseById
    intent: Get one questionnaire response
    question: How do I fetch a completed patient questionnaire response by ID?
  - id: getQuestionnaireResponse
    intent: Search questionnaire responses
    question: Which questionnaire responses exist for a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-questionnaireresponse-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The RelatedPerson API from ModMed — 2 operation(s) for relatedperson.
  name: ModMed Related Person API
  phrasing_intents:
  - id: getRelatedPersonById
    intent: Get a related person
    question: How do I look up one patient's family member or caregiver?
  - id: getRelatedPerson
    intent: Find a related person
    question: Who is a patient's caregiver or family member?
  phrasing_ops: 2
  slug: modernizing-medicine-relatedperson-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The ServiceRequest FHIR resource type<br/>Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-servicerequest'
  name: ModMed Service Request API
  phrasing_intents:
  - id: getServiceRequestById
    intent: Get one service request
    question: How do I fetch a single service request by ID?
  - id: getServiceRequest
    intent: Search service requests
    question: Which service requests has a patient had?
  phrasing_ops: 2
  slug: modernizing-medicine-servicerequest-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The Specimen API from ModMed — 2 operation(s) for specimen.
  name: ModMed Specimen API
  phrasing_intents:
  - id: getSpecimenById
    intent: Get a specimen
    question: How do I read one specimen by its ID?
  - id: getSpecimen
    intent: Search specimens
    question: Which specimens belong to a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-specimen-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Tasks/Recalls Details
  name: ModMed Tasks/Recalls API
  phrasing_intents:
  - id: getFhirV2TaskById
    intent: Get a recall task by ID
    question: How do I look up one recall task by its ID?
  - id: getFhirV2Task
    intent: Search recall tasks
    question: Which recall tasks are assigned to a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-tasks-recalls-api
- baseURL: https://stage.ema-api.com/ema-dev/firm/apiportal/ema
  baseurl_source: declared
  description: Transcription details
  name: ModMed Transcription API
  phrasing_intents:
  - id: postFhirV2Composition
    intent: Create a clinical composition
    question: How do I create a composition resource to record a clinical note?
  phrasing_ops: 1
  slug: modernizing-medicine-transcription-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: The ValueSet FHIR resource type
  name: ModMed Value Set API
  phrasing_intents:
  - id: getValueSetById
    intent: Get a certified value set by ID
    question: How do I fetch a specific certified value set by its ID?
  - id: getValueSet
    intent: Search certified value sets
    question: Which certified value sets are published by a given publisher?
  phrasing_ops: 2
  slug: modernizing-medicine-valueset-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The AllergyIntolerance FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-allergyintolerance'
  name: ModMed Allergy Intolerance API
  phrasing_intents:
  - id: getAllergyIntoleranceById
    intent: Get one allergy intolerance
    question: How do I read a single allergy intolerance record?
  - id: getAllergyIntolerance
    intent: Search allergy intolerances
    question: Which allergies and intolerances does a patient have?
  phrasing_ops: 2
  slug: modernizing-medicine-allergy-intolerance-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The CarePlan FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-careplan'
  name: ModMed Care plan API
  phrasing_intents:
  - id: getCarePlanById
    intent: Get one care plan
    question: How do I read a single care plan by its ID?
  - id: getCarePlan
    intent: Search care plans
    question: How do I find care plans for a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-care-plan-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The DocumentReference FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-documentreference'
  name: ModMed Document Reference API
  phrasing_intents:
  - id: getDocumentReferenceById
    intent: Get one document reference
    question: Can I fetch a single document reference by its ID?
  - id: getDocumentReference
    intent: Search document references
    question: Which documents belong to a patient?
  phrasing_ops: 2
  slug: modernizing-medicine-document-reference-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The MedicationRequest FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-medicationrequest'
  name: ModMed Medication Request API
  phrasing_intents:
  - id: getMedicationRequestById
    intent: Get one medication request
    question: Can I fetch a single medication request by its ID?
  - id: getMedicationRequest
    intent: Search medication requests
    question: Which prescriptions were written for a patient on a given date?
  phrasing_ops: 2
  slug: modernizing-medicine-medication-request-api
- baseURL: https://fhirmp.mmi.prod.fhir.ema-api.com/fhir/r4
  baseurl_source: contract
  description: 'The PractitionerRole FHIR resource type Base profile: http://hl7.org/fhir/us/core/StructureDefinition/us-core-practitionerrole'
  name: ModMed Practitioner Role API
  phrasing_intents:
  - id: getPractitionerRoleById
    intent: Get one practitioner role
    question: How do I look up a single practitioner role by ID?
  - id: getPractitionerRole
    intent: Search practitioner roles
    question: Which practitioners are active in a given location?
  phrasing_ops: 2
  slug: modernizing-medicine-practitioner-role-api
artifact_total: 99
collections:
- collection_type: open
  name: ModMed Certified Allergy Intolerance API
  slug: open-modernizing-medicine-allergyintolerance-api
- collection_type: open
  name: EMA Proprietary Appointments and Slots API
  slug: open-modernizing-medicine-appointments-and-slots-api
- collection_type: open
  name: Modernizing Medicine Authentication API
  slug: open-modernizing-medicine-authentication-api
- collection_type: open
  name: Modernizing Medicine Capability Statement API
  slug: open-modernizing-medicine-capability-statement-api
- collection_type: open
  name: ModMed Certified Care Plan API
  slug: open-modernizing-medicine-careplan-api
- collection_type: open
  name: ModMed Certified Care Team API
  slug: open-modernizing-medicine-careteam-api
- collection_type: open
  name: EMA Proprietary Charges/Financial API
  slug: open-modernizing-medicine-charges-financial-api
- collection_type: open
  name: EMA Proprietary Clinical Data/Clipboard API
  slug: open-modernizing-medicine-clinical-data-clipboard-api
- collection_type: open
  name: ModMed Certified Condition API
  slug: open-modernizing-medicine-condition-api
- collection_type: open
  name: ModMed Certified Coverage API
  slug: open-modernizing-medicine-coverage-api
- collection_type: open
  name: ModMed Certified Device API
  slug: open-modernizing-medicine-device-api
- collection_type: open
  name: ModMed Certified Diagnostic Report API
  slug: open-modernizing-medicine-diagnosticreport-api
- collection_type: open
  name: ModMed Certified Document Reference API
  slug: open-modernizing-medicine-documentreference-api
- collection_type: open
  name: EMA Proprietary Documents API
  slug: open-modernizing-medicine-documents-api
- collection_type: open
  name: ModMed Certified Encounter API
  slug: open-modernizing-medicine-encounter-api
- collection_type: open
  name: EMA Proprietary Encounters/Visits API
  slug: open-modernizing-medicine-encounters-visits-api
- collection_type: open
  name: ModMed Certified Endpoint API
  slug: open-modernizing-medicine-endpoint-api
- collection_type: open
  name: ModMed Certified Goal API
  slug: open-modernizing-medicine-goal-api
- collection_type: open
  name: ModMed Certified Group API
  slug: open-modernizing-medicine-group-api
- collection_type: open
  name: ModMed Certified Immunization API
  slug: open-modernizing-medicine-immunization-api
- collection_type: open
  name: EMA Proprietary Insurance API
  slug: open-modernizing-medicine-insurance-api
- collection_type: open
  name: ModMed Certified Location API
  slug: open-modernizing-medicine-location-api
- collection_type: open
  name: EMA Proprietary Locations/Facilities API
  slug: open-modernizing-medicine-locations-facilities-api
- collection_type: open
  name: ModMed Certified Medication API
  slug: open-modernizing-medicine-medication-api
- collection_type: open
  name: ModMed Certified Medication Dispense API
  slug: open-modernizing-medicine-medicationdispense-api
- collection_type: open
  name: ModMed Certified Medication Request API
  slug: open-modernizing-medicine-medicationrequest-api
- collection_type: open
  name: ModMed Certified Observation API
  slug: open-modernizing-medicine-observation-api
- collection_type: open
  name: ModMed Certified Operation Definition API
  slug: open-modernizing-medicine-operationdefinition-api
- collection_type: open
  name: ModMed Certified Organization API
  slug: open-modernizing-medicine-organization-api
- collection_type: open
  name: Modernizing Medicine Patient API
  slug: open-modernizing-medicine-patient-api
- collection_type: open
  name: ModMed Certified Practitioner API
  slug: open-modernizing-medicine-practitioner-api
- collection_type: open
  name: ModMed Certified Practitioner Role API
  slug: open-modernizing-medicine-practitionerrole-api
- collection_type: open
  name: ModMed Certified Procedure API
  slug: open-modernizing-medicine-procedure-api
- collection_type: open
  name: ModMed Certified Provenance API
  slug: open-modernizing-medicine-provenance-api
- collection_type: open
  name: EMA Proprietary Providers and Referring Providers API
  slug: open-modernizing-medicine-providers-and-referring-providers-api
- collection_type: open
  name: ModMed Certified Questionnaire API
  slug: open-modernizing-medicine-questionnaire-api
- collection_type: open
  name: ModMed Certified Questionnaire Response API
  slug: open-modernizing-medicine-questionnaireresponse-api
- collection_type: open
  name: ModMed Certified Related Person API
  slug: open-modernizing-medicine-relatedperson-api
- collection_type: open
  name: ModMed Certified Service Request API
  slug: open-modernizing-medicine-servicerequest-api
- collection_type: open
  name: ModMed Certified Specimen API
  slug: open-modernizing-medicine-specimen-api
- collection_type: open
  name: EMA Proprietary Tasks/Recalls API
  slug: open-modernizing-medicine-tasks-recalls-api
- collection_type: open
  name: EMA Proprietary Transcription API
  slug: open-modernizing-medicine-transcription-api
- collection_type: open
  name: ModMed Certified Value Set API
  slug: open-modernizing-medicine-valueset-api
common:
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/capabilities/modernizing-medicine-capability-edges.yml
  title: ModMed Business Capability Map
  type: CapabilityMap
  url: capabilities/modernizing-medicine-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.modmed.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.api.modmed.com/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.api.modmed.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://portal.api.modmed.com/reference/getting-started-2
- group: start
  title: ''
  type: GettingStarted
  url: https://portal.api.modmed.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://www.modmed.com/synapsys/developers/
- group: operate
  title: ''
  type: Support
  url: https://www.modmed.com/support/
- group: company
  title: ''
  type: Blog
  url: https://www.modmed.com/resources/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modmed.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modmed.com/privacy-policy/
- group: other
  title: ''
  type: Marketplace
  url: https://modmed.my.site.com/synapsysmarketplace/s/
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/authentication/modernizing-medicine-authentication.yml
  title: ''
  type: Authentication
  url: authentication/modernizing-medicine-authentication.yml
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/scopes/modernizing-medicine-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/modernizing-medicine-scopes.yml
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/conventions/modernizing-medicine-conventions.yml
  title: ''
  type: Conventions
  url: conventions/modernizing-medicine-conventions.yml
- group: operate
  href: https://artifacts.apis.io/modernizing-medicine/rate-limits/modernizing-medicine-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/modernizing-medicine-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/errors/modernizing-medicine-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/modernizing-medicine-problem-types.yml
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/lifecycle/modernizing-medicine-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/modernizing-medicine-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://portal.api.modmed.com/reference/authentication-1
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/conformance/modernizing-medicine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/modernizing-medicine-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.modmed.com/onc-certification/
- group: design
  href: https://artifacts.apis.io/modernizing-medicine/data-model/modernizing-medicine-data-model.yml
  title: ''
  type: DataModel
  url: data-model/modernizing-medicine-data-model.yml
- group: start
  href: https://artifacts.apis.io/modernizing-medicine/sandbox/modernizing-medicine-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/modernizing-medicine-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/well-known/modernizing-medicine-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/modernizing-medicine-well-known.yml
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/well-known/modernizing-medicine-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/modernizing-medicine-security.txt
- group: other
  title: ''
  type: APICatalog
  url: https://mm-fhir-endpoint-display.prod.fhir.ema-api.com/
- group: auth
  title: ''
  type: Security
  url: https://www.modmed.com/security/
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/security/modernizing-medicine-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/modernizing-medicine-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/modernizing-medicine/security/modernizing-medicine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modernizing-medicine-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/agentic-access/modernizing-medicine-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/modernizing-medicine-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/mcp/modernizing-medicine-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/modernizing-medicine-mcp.yml
- group: build
  href: https://artifacts.apis.io/modernizing-medicine/mcp/modernizing-medicine-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/modernizing-medicine-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/modernizing-medicine/llms/modernizing-medicine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/modernizing-medicine-llms.txt
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/overlays/modernizing-medicine-ema-proprietary-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modernizing-medicine-ema-proprietary-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/overlays/modernizing-medicine-certified-fhir-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/modernizing-medicine-certified-fhir-api-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/modernizing-medicine/terms/modernizing-medicine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modernizing-medicine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/privacy/modernizing-medicine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modernizing-medicine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/compliance/modernizing-medicine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/modernizing-medicine-compliance.yml
- group: other
  href: https://artifacts.apis.io/modernizing-medicine/eligibility/modernizing-medicine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modernizing-medicine-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modernizing-medicine/ai-preferences/modernizing-medicine-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modernizing-medicine-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/modernizing-medicine/data-license/modernizing-medicine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/modernizing-medicine-data-license.yml
created: '2026-08-04'
description: 'ModMed (Modernizing Medicine, Inc., Boca Raton FL) builds specialty-specific cloud healthcare software — the EMA electronic health record, ModMed Practice Management, gGastro for gastroenterology, analytics, revenue cycle management and telehealth — for allergy, dermatology, ENT, gastroenterology, OBGYN, ophthalmology, orthopedics, pain management, plastic surgery, podiatry and urology practices. It publishes two public APIs from one developer portal at portal.api.modmed.com: the EMA Proprietary API, a FHIR R4-style read/write interface under /fhir/v2 covering patients, appointments, slots, coverage, charges, documents and clinical data for synapSYS Marketplace vendors; and the ModMed Certified FHIR API, an ONC-certified HL7 FHIR R4 / US Core read-and-search interface with SMART on FHIR app launch and Bulk FHIR NDJSON export across EMA, ModMed PM, ModMed GI and gGastro. Customer FHIR service base URLs are published publicly as required by the 21st Century Cures Act.'
image: https://www.modmed.com/wp-content/uploads/2024/12/cropped-mm-favicon_512-270x270.png
layout: provider
mcp_servers:
- description: ModMed serves an MCP endpoint on its API portal host as part of the ReadMe documentation platform. It is a DOCUMENTATION-plane server — its tools search the ModMed API docs and can proxy requests to t
  name: ModMed MCP Server
  slug: modmed-api-portal-docs
modified: '2026-08-04'
name: ModMed
nav: Providers
network: true
overview: 'ModMed publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including Appointments and Slots API, Authentication API, Capability Statement API, and 40 more. Tagged areas include Company, Healthcare, Electronic Health Records, Practice Management, and FHIR.


  The ModMed catalog on APIs.io includes 1 Spectral governance ruleset.


  ModMed''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, authentication, and 35 more developer resources.'
random_paper: 25
rate_limits:
- limit_count: 2
  name: ModMed Rate Limits
  slug: modernizing-medicine-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ModMed API Rules
  rule_count: 63
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 13
  slug: modernizing-medicine-rules
scopes:
- name: ModMed Scopes
  scope_count: 76
  slug: modernizing-medicine-scopes
  summary_line: 76 scopes · authorizationCode
score:
  band: strong
  composite: 60.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.19
      facet: regulatory
      mean: 12.1
      score: 53.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.19
  coverage:
    artifact_dirs: 35
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 54.8
    developer_ergonomics: 64.5
    discoverability: 90.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 43
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 53.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/modernizing-medicine/modernizing-medicine-2026-08-07T184015.png
security:
- kind: authentication
  name: ModMed Authentication
  slug: modernizing-medicine-authentication
  summary_line: apiKey/http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: ModMed Domain Security
  slug: modernizing-medicine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ModMed Vulnerability Disclosure
  slug: modernizing-medicine-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: Run a ModMed Bulk FHIR export
  slug: modernizing-medicine-bulk-fhir-export
  url: https://artifacts.apis.io/modernizing-medicine/skills/modernizing-medicine-bulk-fhir-export.md
- name: Schedule a ModMed appointment
  slug: modernizing-medicine-schedule-appointment
  url: https://artifacts.apis.io/modernizing-medicine/skills/modernizing-medicine-schedule-appointment.md
- name: Launch a SMART on FHIR app against ModMed
  slug: modernizing-medicine-smart-app-launch
  url: https://artifacts.apis.io/modernizing-medicine/skills/modernizing-medicine-smart-app-launch.md
- name: Submit charges into ModMed Practice Management
  slug: modernizing-medicine-submit-charges
  url: https://artifacts.apis.io/modernizing-medicine/skills/modernizing-medicine-submit-charges.md
- name: Sync a ModMed patient and their insurance coverage
  slug: modernizing-medicine-sync-patient-and-coverage
  url: https://artifacts.apis.io/modernizing-medicine/skills/modernizing-medicine-sync-patient-and-coverage.md
slug: modernizing-medicine
tags:
- Company
- Healthcare
- Electronic Health Records
- Practice Management
- FHIR
- Health IT
- Interoperability
- Medical Billing
- SMART on FHIR
- Telehealth
website: https://www.modmed.com/
---
