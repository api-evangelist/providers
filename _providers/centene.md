---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 46.9
  scored_at: '2026-12-26'
api_count: 12
apis:
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The BatchResultsAckSubmitTransaction API from Centene — 1 operation(s) for batchresultsacksubmittransaction.
  name: Centene Batch Results Ack Submit Transaction API
  phrasing_intents:
  - id: BatchResultsAckSubmitTransaction
    intent: Submit a batch results acknowledgment
    question: How do I acknowledge the results of a batch of transactions?
  phrasing_ops: 1
  slug: centene-batchresultsacksubmittransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The BatchResultsRetrievalTransaction API from Centene — 1 operation(s) for batchresultsretrievaltransaction.
  name: Centene Batch Results Retrieval Transaction API
  phrasing_intents:
  - id: BatchResultsRetrievalTransaction
    intent: Read a batch results retrieval transaction
    question: Can I read the results of a batch transaction that was sent earlier?
  phrasing_ops: 1
  slug: centene-batchresultsretrievaltransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The BatchSubmitAckRetrievalTransaction API from Centene — 1 operation(s) for batchsubmitackretrievaltransaction.
  name: Centene Batch Submit Ack Retrieval Transaction API
  phrasing_intents:
  - id: BatchSubmitAckRetrievalTransaction
    intent: Submit an EDI batch and retrieve its acknowledgment
    question: How do I send an EDI batch and get back its acknowledgment?
  phrasing_ops: 1
  slug: centene-batchsubmitackretrievaltransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The BatchSubmitTransaction API from Centene — 1 operation(s) for batchsubmittransaction.
  name: Centene Batch Submit Transaction API
  phrasing_intents:
  - id: BatchSubmitTransaction
    intent: Submit a batch of EDI transactions
    question: How do I send a batch of EDI transactions for processing through the CORE web service?
  phrasing_ops: 1
  slug: centene-batchsubmittransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The CareTeam API from Centene — 2 operation(s) for careteam.
  name: Centene Care Team API
  phrasing_intents:
  - id: searchCareTeam
    intent: Find a patient's care team
    question: Which care team members are assigned to a patient?
  - id: readCareTeam
    intent: Get a care team
    question: What is the current state of a care team?
  phrasing_ops: 2
  slug: centene-careteam-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Communication API from Centene — 6 operation(s) for communication.
  name: Centene Communication API
  phrasing_intents:
  - id: Communication_GetCommunicationByUri
    intent: Look up a communication by its URI
    question: How do I fetch a communication record when I only have its URI?
  - id: Communication_PutMergeCommunicationByIdOrSysId
    intent: Merge a communication by ID or system ID
    question: How do I merge a communication record into another one by its ID?
  - id: Communication_PostInsertUpdateCommunication
    intent: Insert or update a communication
    question: How do I create a new communication record?
  - id: Communication_HeadCommunicationByUri
    intent: Check a communication by its URI without fetching it
    question: Can I check whether a communication exists by its URI without downloading it?
  - id: Communication_GetCommunicationById
    intent: Get a communication by ID
    question: How do I fetch a communication record by its ID?
  - id: Communication_HeadCommunicationById
    intent: Check if an internal communication exists
    question: Is a communication record with a given ID in the system?
  - id: Communication_GetCommunicationBySource
    intent: Get a communication by source system and ID
    question: How do I find a communication that came from a specific source system and source ID?
  - id: Communication_HeadCommunicationBySource
    intent: Check a communication by external source
    question: Can I check whether an external source generated a communication record?
  phrasing_ops: 11
  slug: centene-communication-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Condition API from Centene — 2 operation(s) for condition.
  name: Centene Condition API
  phrasing_intents:
  - id: searchCondition
    intent: Search a patient's conditions
    question: Which conditions has a patient been diagnosed with?
  - id: readCondition
    intent: Get a condition resource
    question: What is the current state of a condition resource?
  phrasing_ops: 2
  slug: centene-condition-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Coverage API from Centene — 2 operation(s) for coverage.
  name: Centene Coverage API
  phrasing_intents:
  - id: searchCoverage
    intent: Search patient coverage records
    question: How do I look up a patient's insurance coverage by policy number?
  - id: readCoverage
    intent: Read one coverage record
    question: What does a single patient coverage record contain?
  phrasing_ops: 2
  slug: centene-coverage-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: check local mapping
  name: Centene Custom Mapping API
  phrasing_intents:
  - id: custom-mapping
    intent: Get the local mapping file for PCES validations
    question: Where is the local mapping file used for PCES validations?
  phrasing_ops: 1
  slug: centene-custom-mapping-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The custom-query-validator API from Centene — 1 operation(s) for custom-query-validator.
  name: Centene Custom Query Validator API
  phrasing_intents:
  - id: providerCarrierEntitySearchCustomQueryValidatorUsingPOST
    intent: Validate a custom query for carrier entity search
    question: Can I check a custom query against the carrier entity search before running it?
  phrasing_ops: 1
  slug: centene-custom-query-validator-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Device API from Centene — 2 operation(s) for device.
  name: Centene Device API
  phrasing_intents:
  - id: searchDevice
    intent: Find medical devices attached to a patient
    question: Which medical devices are registered for a patient?
  - id: readDevice
    intent: Get a device resource
    question: What is the current state of a device?
  phrasing_ops: 2
  slug: centene-device-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The DiagnosticReport API from Centene — 2 operation(s) for diagnosticreport.
  name: Centene Diagnostic Report API
  phrasing_intents:
  - id: searchDiagnosticReport
    intent: Search diagnostic reports
    question: How do I find a patient's lab or imaging reports?
  - id: readDiagnosticReport
    intent: Get a diagnostic report
    question: How do I read one diagnostic report by its ID?
  phrasing_ops: 2
  slug: centene-diagnosticreport-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Encounter API from Centene — 2 operation(s) for encounter.
  name: Centene Encounter API
  phrasing_intents:
  - id: searchEncounter
    intent: Search encounters
    question: Which encounters did a patient have on a given date?
  - id: readEncounter
    intent: Get an encounter
    question: What is the current state of a specific encounter?
  phrasing_ops: 2
  slug: centene-encounter-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Endpoint API from Centene — 2 operation(s) for endpoint.
  name: Centene Endpoint API
  phrasing_intents:
  - id: readEndpoint
    intent: Get a healthcare provider endpoint
    question: How do I look up a single provider endpoint by ID?
  - id: searchEndpoint
    intent: Search provider endpoints
    question: Which healthcare provider endpoints exist for a given organization?
  phrasing_ops: 2
  slug: centene-endpoint-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The ExplanationOfBenefit API from Centene — 2 operation(s) for explanationofbenefit.
  name: Centene Explanation Of Benefit API
  phrasing_intents:
  - id: searchExplanationOfBenefit
    intent: Search Explanation of Benefit records
    question: Can I pull a patient's Explanation of Benefit for a service date?
  - id: readExplanationOfBenefit
    intent: Get one Explanation of Benefit
    question: Can I read a single Explanation of Benefit by ID?
  phrasing_ops: 2
  slug: centene-explanationofbenefit-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Extract API from Centene — 3 operation(s) for extract.
  name: Centene Extract API
  phrasing_intents:
  - id: ExecuteQueryAndStartExtractProcess
    intent: Start a large data extract
    question: How do I kick off a bulk extract of carrier entity data?
  - id: ExecuteScrollAndReturnNextScrollSet
    intent: Get the next batch of extract results
    question: How do I page through the results of a large extract?
  - id: clearExtract
    intent: Clear a large extract from cache
    question: How do I clear an extract from the cache so it stops?
  phrasing_ops: 3
  slug: centene-extract-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The FHIR-PDEX-Plan-Net-API API from Centene — 16 operation(s) for fhir-pdex-plan-net-api.
  name: Centene FHIR PDEX Plan Net API
  phrasing_intents:
  - id: EndpointSearch
    intent: Search technical endpoints
    question: Which technical endpoints are available for a given organization?
  - id: EndpointById
    intent: Get a technical endpoint
    question: What are the details of one endpoint?
  - id: HealthcareServiceSearch
    intent: Search healthcare services
    question: Which healthcare services are available in a given area?
  - id: HealthcareServiceById
    intent: Get a healthcare service
    question: What are the details of one healthcare service?
  - id: InsurancePlanSearch
    intent: Search insurance plans
    question: Which health plans cover a specific geographic area?
  - id: InsurancePlanById
    intent: Get an insurance plan
    question: What are the details of one insurance plan?
  - id: LocationSearch
    intent: Search locations
    question: Which locations are available in a given city or postal code?
  - id: LocationById
    intent: Get a location
    question: What are the details of one location?
  phrasing_ops: 16
  slug: centene-fhir-pdex-plan-net-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The GenericBatchReceiptConfirmationTransaction API from Centene — 1 operation(s) for genericbatchreceiptconfirmationtransaction.
  name: Centene Generic Batch Receipt Confirmation Transaction API
  phrasing_intents:
  - id: GenericBatchReceiptConfirmationTransaction
    intent: Confirm a batch of EDI transactions
    question: How do I confirm that a batch of EDI transactions was received?
  phrasing_ops: 1
  slug: centene-genericbatchreceiptconfirmationtransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The GenericBatchRetrievalTransaction API from Centene — 1 operation(s) for genericbatchretrievaltransaction.
  name: Centene Generic Batch Retrieval Transaction API
  phrasing_intents:
  - id: GenericBatchRetrievalTransaction
    intent: Retrieve a batch of transactions
    question: How do I fetch a batch of transactions from the EDI realtime service?
  phrasing_ops: 1
  slug: centene-genericbatchretrievaltransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The GenericBatchSubmissionTransaction API from Centene — 1 operation(s) for genericbatchsubmissiontransaction.
  name: Centene Generic Batch Submission Transaction API
  phrasing_intents:
  - id: GenericBatchSubmissionTransaction
    intent: Submit an EDI batch envelope
    question: How do I send a batch of EDI transactions to Centene?
  phrasing_ops: 1
  slug: centene-genericbatchsubmissiontransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Geo API from Centene — 1 operation(s) for geo.
  name: Centene Geo API
  phrasing_intents:
  - id: determineCounties
    intent: Find counties for an address
    question: Which counties cover a given address?
  phrasing_ops: 1
  slug: centene-geo-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Goal API from Centene — 2 operation(s) for goal.
  name: Centene Goal API
  phrasing_intents:
  - id: searchGoal
    intent: Search a patient's care goals
    question: What goals has a patient been given for their care plan?
  - id: readGoal
    intent: Get a care goal
    question: What is the current state of a specific care goal?
  phrasing_ops: 2
  slug: centene-goal-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Immunization API from Centene — 2 operation(s) for immunization.
  name: Centene Immunization API
  phrasing_intents:
  - id: searchImmunization
    intent: List a patient's immunization records
    question: What vaccines has a patient received?
  - id: readImmunization
    intent: Get one immunization record
    question: What are the details of a specific vaccine record?
  phrasing_ops: 2
  slug: centene-immunization-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The List API from Centene — 2 operation(s) for list.
  name: Centene List API
  phrasing_intents:
  - id: searchList
    intent: Search patient lists
    question: Can I find a patient list by its identifier?
  - id: readList
    intent: Read a patient list
    question: What is in a specific patient list?
  phrasing_ops: 2
  slug: centene-list-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Location API from Centene — 2 operation(s) for location.
  name: Centene Location API
  phrasing_intents:
  - id: searchLocation
    intent: Find healthcare locations by address or name
    question: How do I find clinics or hospitals near a zip code?
  - id: readLocation
    intent: Get a healthcare location
    question: What are the details of a specific clinic?
  phrasing_ops: 2
  slug: centene-location-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Medication API from Centene — 1 operation(s) for medication.
  name: Centene Medication API
  phrasing_intents:
  - id: readMedication
    intent: Get a medication order
    question: What is the current state of a medication order?
  phrasing_ops: 1
  slug: centene-medication-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The MedicationKnowledge API from Centene — 2 operation(s) for medicationknowledge.
  name: Centene Medication Knowledge API
  phrasing_intents:
  - id: searchMedicationKnowledge
    intent: Find drug formulary knowledge
    question: What tier is a particular drug on a formulary?
  - id: readMedicationKnowledge
    intent: Get one medication knowledge record
    question: What does a single medication knowledge record contain?
  phrasing_ops: 2
  slug: centene-medicationknowledge-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Member API from Centene — 1 operation(s) for member.
  name: Centene Member API
  phrasing_intents:
  - id: Member_PostSmsUserResponse
    intent: Send a member's SMS reply to the CCM queue
    question: How does a member's text reply get routed into the CCM queue?
  phrasing_ops: 1
  slug: centene-member-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The metadata API from Centene — 1 operation(s) for metadata.
  name: Centene Metadata API
  phrasing_intents:
  - id: getMetadata
    intent: Get the FHIR CapabilityStatement
    question: What FHIR resources and interactions does the patient access API support?
  phrasing_ops: 1
  slug: centene-metadata-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The network API from Centene — 1 operation(s) for network.
  name: Centene Network API
  phrasing_intents:
  - id: getNetwork
    intent: Get network data for a network code
    question: What network data is available for a given network code?
  phrasing_ops: 1
  slug: centene-network-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Observation API from Centene — 2 operation(s) for observation.
  name: Centene Observation API
  phrasing_intents:
  - id: searchObservation
    intent: Search patient observations
    question: How do I pull a patient's vital signs or lab results from FHIR?
  - id: readObservation
    intent: Get one observation
    question: How do I read a single observation by ID?
  phrasing_ops: 2
  slug: centene-observation-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Organization API from Centene — 2 operation(s) for organization.
  name: Centene Organization API
  phrasing_intents:
  - id: searchOrganization
    intent: Find healthcare organizations
    question: How do I find a hospital or clinic by name?
  - id: readOrganization
    intent: Get one organization
    question: What details are stored for a single organization?
  phrasing_ops: 2
  slug: centene-organization-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The OrganizationAffiliation API from Centene — 2 operation(s) for organizationaffiliation.
  name: Centene Organization Affiliation API
  phrasing_intents:
  - id: searchOrganizationAffiliation
    intent: Search organization affiliations
    question: Which healthcare providers are affiliated with a given hospital?
  - id: readOrganizationAffiliation
    intent: Get an organization affiliation
    question: What does a specific organization affiliation record say?
  phrasing_ops: 2
  slug: centene-organizationaffiliation-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Patient API from Centene — 2 operation(s) for patient.
  name: Centene Patient API
  phrasing_intents:
  - id: searchPatient
    intent: Find a patient by identifier or name
    question: How do I look up a patient by their medical record number?
  - id: readPatient
    intent: Get a patient's record
    question: How do I read a patient's full record by ID?
  phrasing_ops: 2
  slug: centene-patient-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Practitioners'' and their networks/locations related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538'
  name: Centene Practitioner API
  phrasing_intents:
  - id: GetPractitionerSearch
    intent: Search practitioners by NPI, phyId or Amisys number
    question: How do I find a practitioner by their NPI number?
  - id: GetPractitionerHealth
    intent: Check the practitioner lookup service health
    question: Is the practitioner lookup service up and responding?
  - id: GetPractitionerLocationSearch
    intent: Search practitioner locations
    question: How do I find a practitioner's office location by TIN or license number?
  - id: GetPractitionerVersion
    intent: Get the practitioner lookup service version
    question: Which version of the practitioner lookup service is deployed?
  - id: GetPractitioner
    intent: Get a practitioner's profile
    question: How do I get a provider's demographic profile by practitioner ID?
  - id: GetPractitionerAllLocations
    intent: List all locations for a practitioner
    question: What offices does a given practitioner have listed?
  - id: GetPractitionerLocationPrimary
    intent: Get a practitioner's primary location
    question: Which office is marked as a provider's primary location?
  - id: GetPractitionerLocation
    intent: Get one location of a practitioner
    question: How do I fetch a single office location for a provider?
  phrasing_ops: 8
  slug: centene-practitioner-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Practitioner API from Centene — 2 operation(s) for practitioner.
  name: Centene Practitioner API
  phrasing_intents:
  - id: searchPractitioner
    intent: Find practitioners by name or identifier
    question: How do I find a doctor by name in the provider directory?
  - id: readPractitioner
    intent: Get a practitioner's profile
    question: What details are stored for one specific practitioner?
  phrasing_ops: 2
  slug: centene-practitioner-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Practitioners'' date related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538096/'
  name: Centene Practitioner Date API
  phrasing_intents:
  - id: GetPractitionersByDate
    intent: Find active practitioners by date
    question: Which active practitioners were affiliated with a network on a given date?
  - id: GetPractitionerDateHealth
    intent: Check practitioner date service health
    question: Is the practitioner date lookup service up?
  - id: GetPractitionerDateVersion
    intent: Get practitioner date service version
    question: What version of the practitioner date service is deployed?
  phrasing_ops: 3
  slug: centene-practitioner-date-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Practitioners'' network related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538096/'
  name: Centene Practitioner Network API
  phrasing_intents:
  - id: GetPractitionerNetworkPlan
    intent: Look up practitioner networks
    question: How do I find each practice location where a provider network is in effect?
  - id: GetPractitionerNetworkBusinessUnitNetworkId
    intent: Look up practitioner networks by business unit network ID
    question: Can I find practitioners in a business unit network by network ID?
  - id: GetPractitionerNetworkBusinessUnitSearch
    intent: Search practitioners in a business unit network
    question: Can I search practitioners in a business unit network by name?
  - id: GetPractitionerNetworkCarrierNetworkId
    intent: Look up practitioner networks by carrier network ID
    question: Can I find practitioners in a carrier network by network ID?
  - id: GetPractitionerNetworkCarrierSearch
    intent: Search practitioners in a carrier network
    question: Can I search practitioners in a carrier network by name?
  - id: GetPractitionerNetworkHealth
    intent: Check the practitioner network service health
    question: Is the practitioner network service up?
  - id: GetPractitionerNetworkHealthPlanNetworkId
    intent: Look up practitioner networks by health plan network ID
    question: Can I find practitioners in a health plan network by network ID?
  - id: GetPractitionerNetworkHealthPlanSearch
    intent: Search practitioners in a health plan network
    question: Can I search practitioners in a health plan network by name?
  phrasing_ops: 19
  slug: centene-practitioner-network-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Practitioners'' related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538096/'
  name: Centene Practitioner Search API
  phrasing_intents:
  - id: SearchPractitioner
    intent: Find practitioners by name
    question: How do I find a doctor whose last name starts with a letter?
  - id: GetPracSearchHealth
    intent: Check the practitioner search service
    question: Is the practitioner search service up?
  - id: GetPracSearchHVersion
    intent: Get the practitioner search version
    question: Which version of the practitioner search service is running?
  phrasing_ops: 3
  slug: centene-practitioner-search-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Procedure API from Centene — 2 operation(s) for procedure.
  name: Centene Procedure API
  phrasing_intents:
  - id: searchProcedure
    intent: Search patient procedures
    question: What procedures has a patient had?
  - id: readProcedure
    intent: Get one procedure
    question: What is the current state of a procedure?
  phrasing_ops: 2
  slug: centene-procedure-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Provenance API from Centene — 1 operation(s) for provenance.
  name: Centene Provenance API
  phrasing_intents:
  - id: readProvenance
    intent: Read a provenance record
    question: How do I see who changed a FHIR resource and when?
  phrasing_ops: 1
  slug: centene-provenance-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Providers'' and their networks/locations related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538093/'
  name: Centene Provider API
  phrasing_intents:
  - id: GetProviderSearch
    intent: Search providers by NPI, TIN or other ID
    question: How do I find a provider by National Provider Identifier?
  - id: GetProviderHealth
    intent: Check the provider lookup service health
    question: Is the provider demographics lookup service up?
  - id: ProviderLocationSearch
    intent: Search providers by location affiliation
    question: How do I find providers affiliated with a Medicaid or Medicare plan?
  - id: GetProviderAffiliation
    intent: Look up a provider location by affiliation number
    question: How do I find the provider location tied to an affiliation number?
  - id: GetProviderVersion
    intent: Get the provider lookup service version
    question: What version of the provider demographics service is deployed?
  - id: GetProvider
    intent: Look up a provider by ID
    question: How do I get a provider's demographics by their provider ID?
  - id: GetProviderAllLocations
    intent: List all locations for a provider
    question: How do I find every location a provider has?
  - id: GetProviderLocationPrimary
    intent: Find a provider's primary location
    question: How do I find the primary location of a provider?
  phrasing_ops: 9
  slug: centene-provider-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Providers'' date related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538089/'
  name: Centene Provider Date API
  phrasing_intents:
  - id: GetProvidersByDate
    intent: Find active providers for a date
    question: Which active providers are in a network on a given date?
  - id: GetProviderDateHealth
    intent: Check the provider date service health
    question: Is the provider date lookup service up?
  - id: GetProviderDateVersion
    intent: Get the provider date service version
    question: What version of the provider date service is running?
  phrasing_ops: 3
  slug: centene-provider-date-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Providers'' network related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538089/'
  name: Centene Provider Network API
  phrasing_intents:
  - id: GetProviderNetworkPlan
    intent: Look up provider location networks
    question: Which provider location networks cover a given NPI or TIN?
  - id: GetProviderNetworkBusinessUnitNetworkId
    intent: Look up a provider network by business unit ID
    question: Can I see which provider location networks belong to a business unit?
  - id: GetProviderNetworkBusinessUnitSearch
    intent: Search provider location networks by name and business unit
    question: Can I find a provider's network by name within a business unit?
  - id: GetProviderNetworkCarrierNetworkId
    intent: Look up a provider network by carrier ID
    question: Can I see which provider location networks belong to a carrier?
  - id: GetProviderNetworkCarrierSearch
    intent: Search provider location networks by name and carrier
    question: Can I find a provider's network by name within a carrier?
  - id: GetProviderNetworkHealth
    intent: Check the provider network service health
    question: Is the provider network lookup service up?
  - id: GetProviderNetworkHealthPlanNetworkId
    intent: Look up a provider network by health plan ID
    question: Can I see which provider location networks belong to a health plan?
  - id: GetProviderNetworkHealthPlanSearch
    intent: Search provider location networks by name and health plan
    question: Can I find a provider's network by name within a health plan?
  phrasing_ops: 19
  slug: centene-provider-network-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: 'RESTful API endpoints for search Providers'' related information. More information can be found on the corresponding Alation page: https://alation.centene.com/table/538089/'
  name: Centene Provider Search API
  phrasing_intents:
  - id: SearchProvider
    intent: Search providers by name
    question: How do I find a provider whose name starts with a given word?
  - id: GetProviderSearchHealth
    intent: Check provider search health
    question: Is the provider search service up and responding?
  - id: GetProviderSearchVersion
    intent: Get the provider search version
    question: Which version of the provider search service is running?
  phrasing_ops: 3
  slug: centene-provider-search-api-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: query elasticsearch
  name: Centene Query API
  phrasing_intents:
  - id: query
    intent: Query Elasticsearch
    question: How do I search the carrier entity location index with a query?
  phrasing_ops: 1
  slug: centene-query-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The query v2 API from Centene — 1 operation(s) for query v2.
  name: Centene query v2 API
  phrasing_intents:
  - id: postQueryV2Networks
    intent: Search active networks by location
    question: Which health plans are active in a given ZIP code?
  phrasing_ops: 1
  slug: centene-query-v2-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The query-validator API from Centene — 1 operation(s) for query-validator.
  name: Centene Query Validator API
  phrasing_intents:
  - id: providerCarrierEntitySearchQueryValidatorUsingPOST
    intent: Validate a provider or carrier entity search
    question: Can I check a provider or carrier entity search before running it?
  phrasing_ops: 1
  slug: centene-query-validator-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The QuestionnaireResponse API from Centene — 2 operation(s) for questionnaireresponse.
  name: Centene Questionnaire Response API
  phrasing_intents:
  - id: searchQuestionnaireResponse
    intent: Find a patient's questionnaire responses
    question: Which questionnaire responses have I submitted for a patient?
  - id: readQuestionnaireResponse
    intent: Get one questionnaire response
    question: What are the answers in a specific questionnaire response?
  phrasing_ops: 2
  slug: centene-questionnaireresponse-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The RealTimeTransaction API from Centene — 1 operation(s) for realtimetransaction.
  name: Centene Real Time Transaction API
  phrasing_intents:
  - id: RealTimeTransaction
    intent: Send a real-time transaction envelope
    question: How do I send a real-time transaction envelope to the EDI service?
  phrasing_ops: 1
  slug: centene-realtimetransaction-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The SearchHealowMemberCG API from Centene — 4 operation(s) for searchhealowmembercg.
  name: Centene Search Healow Member CG API
  phrasing_intents:
  - id: SearchHealowMemberCG_HealowMemberCGDetails
    intent: Look up a Healow member's CG details
    question: How do I get a Healow member's care gap details from the CG API?
  - id: SearchHealowMemberCG_V41SearchHlMemberWithGapInCare
    intent: Find Healow members with a care gap
    question: Which Healow members have a gap in care?
  - id: SearchHealowMemberCG_V52SearchHlMembeGapInCareHCCSC
    intent: Find Healow members with a care gap (HCCSC)
    question: How do I find Healow members with a care gap using the HCCSC search?
  - id: SearchHealowMemberCG_SearchHlMemberWithCareGap
    intent: Find Healow members with a care gap (legacy)
    question: Can I still use the older search endpoint to find Healow members with a care gap?
  phrasing_ops: 4
  slug: centene-searchhealowmembercg-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Utilities API from Centene — 2 operation(s) for utilities.
  name: Centene Utilities API
  phrasing_intents:
  - id: Health
    intent: Check the service health
    question: Is the service up?
  - id: Version
    intent: Get the service version
    question: Which version of the service is running?
  phrasing_ops: 2
  slug: centene-utilities-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Allergy Intolerance API from Centene — 2 operation(s) for allergy intolerance.
  name: Centene Allergy Intolerance API
  phrasing_intents:
  - id: searchAllergyIntolerance
    intent: Search allergy and intolerance records
    question: Which allergies or intolerances does a patient have?
  - id: readAllergyIntolerance
    intent: Get one allergy or intolerance record
    question: What does a specific allergy or intolerance record say?
  phrasing_ops: 2
  slug: centene-allergy-intolerance-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Care plan API from Centene — 2 operation(s) for care plan.
  name: Centene Care plan API
  phrasing_intents:
  - id: searchCarePlan
    intent: Search care plans
    question: Which care plans are on file for a patient?
  - id: readCarePlan
    intent: Get a care plan
    question: What does a specific care plan contain?
  phrasing_ops: 2
  slug: centene-care-plan-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Healthcare Service API from Centene — 2 operation(s) for healthcare service.
  name: Centene Healthcare Service API
  phrasing_intents:
  - id: searchHealthcareService
    intent: Find healthcare services
    question: Which healthcare providers accept a given insurance coverage area?
  - id: readHealthcareService
    intent: Get a healthcare service
    question: What specialty and location does a specific healthcare service cover?
  phrasing_ops: 2
  slug: centene-healthcare-service-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Insurance Plan API from Centene — 2 operation(s) for insurance plan.
  name: Centene Insurance Plan API
  phrasing_intents:
  - id: searchInsurancePlan
    intent: Find insurance plans
    question: Which insurance plans cover a given area?
  - id: readInsurancePlan
    intent: Get an insurance plan
    question: What does a specific insurance plan cover?
  phrasing_ops: 2
  slug: centene-insurance-plan-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Medication Request API from Centene — 2 operation(s) for medication request.
  name: Centene Medication Request API
  phrasing_intents:
  - id: searchMedicationRequest
    intent: Search medication requests
    question: Which prescriptions has a patient been prescribed?
  - id: readMedicationRequest
    intent: Get a medication request
    question: What is the current state of a medication request?
  phrasing_ops: 2
  slug: centene-medication-request-api
- baseURL: https://iopc-pa.api.centene.com/iopc/pa
  baseurl_source: declared
  description: The Practitioner Role API from Centene — 2 operation(s) for practitioner role.
  name: Centene Practitioner Role API
  phrasing_intents:
  - id: searchPractitionerRole
    intent: Find practitioners who provide a specialty
    question: Which practitioners in a network offer a given specialty?
  - id: readPractitionerRole
    intent: Get a practitioner role
    question: What does a specific practitioner role record contain?
  phrasing_ops: 2
  slug: centene-practitioner-role-api
artifact_total: 70
asyncapis:
- description: ''
  name: Centene Webhooks
  slug: centene-webhooks
common:
- group: other
  href: https://artifacts.apis.io/centene/capabilities/centene-capability-edges.yml
  title: Centene Business Capability Map
  type: CapabilityMap
  url: capabilities/centene-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-fhir-patient-access-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-fhir-patient-access-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/centene/skills/centene-member-record-access.md
  title: ''
  type: AgentSkill
  url: skills/centene-member-record-access.md
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-fhir-provider-directory-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-fhir-provider-directory-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/centene/skills/centene-find-in-network-provider.md
  title: ''
  type: AgentSkill
  url: skills/centene-find-in-network-provider.md
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-provider-rtr-fhir-pdex-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-provider-rtr-fhir-pdex-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/centene/skills/centene-payer-to-payer-pdex.md
  title: ''
  type: AgentSkill
  url: skills/centene-payer-to-payer-pdex.md
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-provider-rtr-demographics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-provider-rtr-demographics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-pces-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-pces-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-pces-extract-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-pces-extract-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-provider-search-suggest-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-provider-search-suggest-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-product-mapping-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-product-mapping-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-edi-core-realtime-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-edi-core-realtime-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-ccm-communication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-ccm-communication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-ccm-sms-userresponse-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-ccm-sms-userresponse-overlay.yaml
- group: other
  href: https://artifacts.apis.io/centene/overlays/centene-healow-health-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/centene-healow-health-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/centene/scopes/centene-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/centene-scopes.yml
- group: auth
  href: https://artifacts.apis.io/centene/authentication/centene-authentication.yml
  title: ''
  type: Authentication
  url: authentication/centene-authentication.yml
- group: auth
  href: https://artifacts.apis.io/centene/security/centene-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centene-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/centene-corporation
- group: company
  title: ''
  type: Website
  url: https://www.centene.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partners.centene.com/
- group: other
  title: ''
  type: API Catalog
  url: https://partners.centene.com/apis
- group: other
  title: ''
  type: Application Developer
  url: https://partners.centene.com/applicationDeveloper
- group: other
  title: ''
  type: Interoperability
  url: https://www.superiorhealthplan.com/members/medicaid/resources/interoperability-and-patient-access/interoperability-for-developers.html
- group: agent
  href: https://artifacts.apis.io/centene/well-known/centene-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/centene-well-known.yml
- group: other
  href: https://artifacts.apis.io/centene/well-known/centene-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/centene-openid-configuration.json
- group: design
  href: https://artifacts.apis.io/centene/conformance/centene-conformance.yml
  title: ''
  type: Conformance
  url: conformance/centene-conformance.yml
- group: auth
  href: https://artifacts.apis.io/centene/conformance/centene-conformance.yml
  title: ''
  type: Compliance
  url: conformance/centene-conformance.yml
- group: other
  href: https://artifacts.apis.io/centene/conformance/centene-provider-directory-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: conformance/centene-provider-directory-capabilitystatement.json
- group: design
  href: https://artifacts.apis.io/centene/errors/centene-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/centene-problem-types.yml
- group: design
  href: https://artifacts.apis.io/centene/lifecycle/centene-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/centene-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/centene/conventions/centene-conventions.yml
  title: ''
  type: Conventions
  url: conventions/centene-conventions.yml
- group: design
  href: https://artifacts.apis.io/centene/data-model/centene-data-model.yml
  title: ''
  type: DataModel
  url: data-model/centene-data-model.yml
- group: start
  href: https://artifacts.apis.io/centene/sandbox/centene-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/centene-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/centene/llms/centene-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/centene-llms.txt
- group: build
  href: https://artifacts.apis.io/centene/packages/centene-packages.yml
  title: ''
  type: Packages
  url: packages/centene-packages.yml
- group: agent
  href: https://artifacts.apis.io/centene/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/centene/security/centene-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/centene-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/centene/security/centene-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/centene-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/centene/security/centene-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/centene-trust-center.yml
- group: operate
  href: https://artifacts.apis.io/centene/rate-limits/centene-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/centene-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/centene/plans/centene-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/centene-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/centene/finops/centene-finops.yml
  title: ''
  type: FinOps
  url: finops/centene-finops.yml
- group: docs
  title: ''
  type: Documentation
  url: https://partners.centene.com/apis
- group: docs
  title: ''
  type: APIReference
  url: https://iopc-pd.api.centene.com/iopc/pd/fhir/providerdirectory/metadata
- group: start
  title: ''
  type: GettingStarted
  url: https://partners.centene.com/applicationDeveloper
- group: start
  title: ''
  type: SignUp
  url: https://partners.centene.com/applicationDeveloper-form
- group: operate
  title: ''
  type: Support
  url: https://partners.centene.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://partners.centene.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://partners.centene.com/policy
- group: company
  title: ''
  type: Blog
  url: https://www.centene.com/news.html
- group: agent
  href: https://artifacts.apis.io/centene/mcp/centene-mcp.yml
  title: ''
  type: MCPServerCandidate
  url: mcp/centene-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/centene/terms/centene-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centene-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centene/privacy/centene-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centene-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centene/compliance/centene-compliance.yml
  title: ''
  type: Attestations
  url: compliance/centene-compliance.yml
- group: other
  href: https://artifacts.apis.io/centene/eligibility/centene-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centene-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/centene/data-license/centene-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/centene-data-license.yml
created: '2024-01-15'
description: 'Centene Corporation is a Fortune 500 managed care organization delivering government-sponsored healthcare to roughly one in fifteen Americans through Medicaid, Medicare Advantage, TRICARE and Health Insurance Marketplace plans, operating under brands including Ambetter Health, Wellcare, Superior HealthPlan and Fidelis Care. Its public API surface exists to satisfy the 21st Century Cures Act and the CMS Interoperability and Patient Access Rule: HL7 FHIR R4 APIs for member record access (US Core 6.1.0, CARIN Blue Button 2.0.0, Da Vinci US Drug Formulary 2.0.1) and for provider directory (Da Vinci PDEX Plan Net 1.2.0), plus payer-to-payer PDEX exchange. Centene publishes twenty APIs through a partner portal at partners.centene.com, whose catalogue and OpenAPI documents are served anonymously; the FHIR Provider Directory is callable in production with no credential at all. Member data uses SMART on FHIR 2.0.0 standalone launch against a Ping Identity authorization server branded
  EntryKey ID; partner surfaces use OAuth client credentials with a per-API audience. Beyond the mandated interoperability estate Centene also publishes X12 / CAQH CORE EDI transaction, provider-search, product-mapping and care-management APIs.'
finops:
- has_sources: true
  method: generated
  name: Centene Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: centene-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/centene.png
layout: provider
modified: '2026-09-07'
name: Centene
nav: Providers
network: true
overview: 'Centene publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 58 APIs, including Batch Results Ack Submit Transaction API, Batch Results Retrieval Transaction API, Batch Submit Ack Retrieval Transaction API, and 55 more. Tagged areas include Healthcare, Insurance, Managed Care, FHIR, and HL7.


  The Centene catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Centene''s developer surface includes authentication, sandbox, documentation, API reference, getting-started guide, signup flow, support, and 51 more developer resources.'
plans:
- name: Centene Plans Pricing
  plan_count: 1
  slug: centene-plans-pricing
press:
- date: ''
  title: Centene Signs Definitive Agreement to Acquire Apixio
  url: https://www.prnewswire.com/news-releases/centene-signs-definitive-agreement-to-acquire-apixio-301168433.html
- date: ''
  title: Healthcare Innovation and Thought Leadership
  url: https://www.centene.com/why-were-different/corporate-sustainability/empowering-health/innovation-thought-leadership.html
- date: ''
  title: CENTENE CORPORATION REPORTS 2025 RESULTS ...
  url: https://www.prnewswire.com/news-releases/centene-corporation-reports-2025-results-and-announces-2026-guidance-302680998.html
- date: ''
  title: CENTENE CORPORATION WITHDRAWS 2025 GUIDANCE
  url: https://investors.centene.com/2025-07-01-CENTENE-CORPORATION-WITHDRAWS-2025-GUIDANCE
- date: ''
  title: Apixio Acquisition by Centene Corporation
  url: https://www.triple-tree.com/experience/apixio-centene-corporation/
random_paper: 18
rate_limits:
- limit_count: 0
  name: Centene Rate Limits
  slug: centene-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Centene API Rules
  rule_count: 49
  severity_counts:
    error: 31
    hint: 0
    info: 6
    warn: 12
  slug: centene-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.6
      facet: regulatory
      mean: 12.1
      score: 49.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.53
  coverage:
    artifact_dirs: 39
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 55.1
    developer_ergonomics: 29.7
    discoverability: 71.4
    operational_transparency: 16.7
  previous_composite: 44.5
  provenance:
    conformance: first-party
    contracts:
      callable: 15.8
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: us-core
    - jurisdiction: US
      standard: uscdi
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 49.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/centene/centene-2026-06-20T174122.png
security:
- kind: authentication
  name: Centene Authentication
  slug: centene-authentication
  summary_line: oauth2/openIdConnect/http/apiKey/none · 5 schemes
- kind: domain-security
  name: Centene Domain Security
  slug: centene-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Centene Vulnerability Disclosure
  slug: centene-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Centene Trust Center
  slug: centene-trust-center
  summary_line: ISO/IEC 27001, HIPAA Privacy and Security Rules, HITECH Act
skill_count: 3
skills:
- name: centene-find-in-network-provider
  slug: centene-find-in-network-provider
  url: https://artifacts.apis.io/centene/skills/centene-find-in-network-provider.md
- name: centene-member-record-access
  slug: centene-member-record-access
  url: https://artifacts.apis.io/centene/skills/centene-member-record-access.md
- name: centene-payer-to-payer-pdex
  slug: centene-payer-to-payer-pdex
  url: https://artifacts.apis.io/centene/skills/centene-payer-to-payer-pdex.md
slug: centene
tags:
- Healthcare
- Insurance
- Managed Care
- FHIR
- HL7
- CMS Interoperability
- Patient Access
- Provider Directory
- Payers
- Medicaid
- Medicare
- Interoperability
- SMART on FHIR
- PDEX
- CARIN Blue Button
- US Core
- Formulary
- X12
- EDI
- Fortune 500
- Health Insurance
website: https://www.centene.com
---
