---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 3
  name: Orion Health Agentic Access
  operation_count: 91
  slug: orion-health-agentic-access
  summary_line: 91 operations · 22 acting · 3 human-in-the-loop
api_count: 4
apis:
- description: Medical platform which allows the development of applications for different healthcare scenarios
  name: Orion Health
  slug: orion-health
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Clinical and population health alerts
  name: Orion Health Alerts API
  phrasing_intents:
  - id: listAlerts
    intent: List population health alerts
    question: What care gap or risk change alerts are waiting on a clinician?
  - id: updateAlert
    intent: Update a population health alert
    question: How do I mark a care gap alert as resolved?
  phrasing_ops: 2
  slug: orion-alerts-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Population health analytics and reporting
  name: Orion Health Analytics API
  phrasing_intents:
  - id: getCohortAnalytics
    intent: Get analytics for a patient cohort
    question: What are the demographics and utilization numbers for a specific patient cohort?
  - id: getPopulationSummary
    intent: Get a population health summary
    question: What are the top conditions and risk distribution for my patient population?
  - id: getUtilizationAnalytics
    intent: Get healthcare utilization analytics
    question: How many ED visits and hospital admissions did a cohort have?
  phrasing_ops: 3
  slug: orion-analytics-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Audit log access for compliance
  name: Orion Health Audit API
  phrasing_intents:
  - id: searchAuditLogs
    intent: Search audit logs for data access events
    question: Who accessed a patient's records in the HIE network?
  phrasing_ops: 1
  slug: orion-audit-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Care program management and enrollment
  name: Orion Health Care Programs API
  phrasing_intents:
  - id: listCarePrograms
    intent: List care programs
    question: What care programs are configured for our organization?
  - id: getCareProgram
    intent: Get a care program
    question: What are the details of a specific care program?
  - id: listProgramEnrollments
    intent: List patients enrolled in a care program
    question: Which patients are enrolled in a care program?
  - id: enrollPatient
    intent: Enroll a patient in a care program
    question: How do I add a patient to a care program?
  phrasing_ops: 4
  slug: orion-care-programs-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Patient cohort definition and analysis
  name: Orion Health Cohorts API
  phrasing_intents:
  - id: listCohorts
    intent: List patient cohorts
    question: Which patient cohorts are defined for population analytics?
  - id: createCohort
    intent: Define a patient cohort
    question: How do I define a new cohort of patients with a specific diagnosis?
  - id: getCohort
    intent: Get a cohort's criteria
    question: What membership criteria define a particular cohort?
  - id: updateCohort
    intent: Update a cohort's criteria
    question: How do I change the criteria of an existing cohort?
  - id: deleteCohort
    intent: Delete a cohort
    question: How do I delete a cohort definition?
  - id: getCohortAnalytics
    intent: Get analytics for a cohort
    question: What are the demographics and utilization statistics for a cohort?
  phrasing_ops: 6
  slug: orion-cohorts-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Communication point configuration and management
  name: Orion Health Communication Points API
  phrasing_intents:
  - id: listCommunicationPoints
    intent: List communication points
    question: Which input and output connectors are configured in Rhapsody?
  - id: getCommunicationPoint
    intent: Get a communication point's configuration
    question: What are the configuration settings of a specific communication point?
  - id: startCommunicationPoint
    intent: Start a communication point
    question: How do I restart a communication point that was stopped?
  - id: stopCommunicationPoint
    intent: Stop a communication point
    question: Can I stop a communication point temporarily?
  phrasing_ops: 4
  slug: orion-communication-points-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Condition resources (diagnoses, problems)
  name: Orion Health Condition API
  phrasing_intents:
  - id: searchConditions
    intent: Search a patient's conditions
    question: How do I find a patient's diagnosis or problem list?
  - id: getCondition
    intent: Get a condition
    question: How do I read one diagnosis by its ID?
  phrasing_ops: 2
  slug: orion-condition-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Engine configuration management
  name: Orion Health Configuration API
  phrasing_intents:
  - id: getEngineConfiguration
    intent: Get the Rhapsody engine configuration
    question: What are the current Rhapsody engine configuration settings?
  - id: listComponents
    intent: List installed Rhapsody components
    question: Which filters, communication point types and custom modules are installed?
  phrasing_ops: 2
  slug: orion-configuration-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Patient consent management for data sharing
  name: Orion Health Consent API
  phrasing_intents:
  - id: searchConsents
    intent: Search patient consent directives
    question: Which organizations have a patient consented to share their health data with?
  - id: createConsent
    intent: Record a patient consent directive
    question: How do I record a patient's consent to share their health data?
  - id: getConsent
    intent: Get a consent directive
    question: What does a specific consent directive say?
  - id: updateConsent
    intent: Update a consent directive
    question: Can I change the organizations a consent covers?
  - id: revokeConsent
    intent: Revoke a consent directive
    question: How do I stop data sharing under a patient's consent?
  phrasing_ops: 5
  slug: orion-consent-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on DiagnosticReport resources
  name: Orion Health DiagnosticReport API
  phrasing_intents:
  - id: searchDiagnosticReports
    intent: Search diagnostic reports
    question: How do I pull a patient's lab or radiology reports?
  - id: getDiagnosticReport
    intent: Read a diagnostic report
    question: How do I fetch one diagnostic report by its ID?
  phrasing_ops: 2
  slug: orion-diagnosticreport-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Clinical document exchange and retrieval
  name: Orion Health Documents API
  phrasing_intents:
  - id: locatePatientRecords
    intent: Locate a patient's records across organizations
    question: Which organizations hold records for a patient?
  - id: searchDocuments
    intent: Search clinical documents
    question: What documents exist for a patient in a given date range?
  - id: submitDocument
    intent: Submit a clinical document to the HIE
    question: How do I share a clinical document with other organizations?
  - id: getDocument
    intent: Retrieve a clinical document
    question: How do I download a clinical document by its ID?
  phrasing_ops: 4
  slug: orion-documents-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Encounter resources
  name: Orion Health Encounter API
  phrasing_intents:
  - id: searchEncounters
    intent: Search patient encounters
    question: How do I find all the encounters a patient had in a date range?
  - id: getEncounter
    intent: Get an encounter by ID
    question: How do I read one encounter by its ID?
  phrasing_ops: 2
  slug: orion-encounter-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Immunization resources
  name: Orion Health Immunization API
  phrasing_intents:
  - id: searchImmunizations
    intent: Search immunizations
    question: Which vaccines has a patient received?
  - id: getImmunization
    intent: Read an immunization
    question: How do I look up one vaccine record by ID?
  phrasing_ops: 2
  slug: orion-immunization-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Lookup table management for data mapping
  name: Orion Health Lookup Tables API
  phrasing_intents:
  - id: listLookupTables
    intent: List lookup tables
    question: Which lookup tables are available for mapping data in Rhapsody routes?
  - id: getLookupTable
    intent: Get a lookup table's contents
    question: How do I see the rows and columns of a lookup table?
  - id: updateLookupTable
    intent: Replace a lookup table's contents
    question: How do I overwrite all rows in a lookup table?
  - id: lookupValue
    intent: Look up a value in a lookup table
    question: How do I find a mapped value in a lookup table by key?
  phrasing_ops: 4
  slug: orion-lookup-tables-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Message queue monitoring and management
  name: Orion Health Message Queues API
  phrasing_intents:
  - id: listQueues
    intent: List message queues
    question: Which message queues are in my Rhapsody engine?
  - id: getQueue
    intent: Get a message queue's status
    question: How many messages are waiting in a queue?
  - id: listQueueMessages
    intent: List messages in a queue
    question: What messages are sitting in a queue right now?
  phrasing_ops: 3
  slug: orion-message-queues-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Message search, inspection, and reprocessing
  name: Orion Health Messages API
  phrasing_intents:
  - id: listQueueMessages
    intent: List messages in a queue
    question: What messages are sitting in a particular queue?
  - id: getMessage
    intent: Get a message's details
    question: What is the full content and processing history of one message?
  - id: searchMessages
    intent: Search messages across routes and queues
    question: Can I search all messages for a patient's HL7 messages?
  - id: reprocessMessage
    intent: Reprocess a held or errored message
    question: How do I resend a message that got stuck in a queue?
  phrasing_ops: 4
  slug: orion-messages-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Server capability and metadata operations
  name: Orion Health Metadata API
  phrasing_intents:
  - id: getCapabilityStatement
    intent: Get the FHIR server capability statement
    question: Which FHIR resources and search parameters does the server support?
  phrasing_ops: 1
  slug: orion-metadata-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: System health and performance monitoring
  name: Orion Health Monitoring API
  phrasing_intents:
  - id: getRouteStatistics
    intent: Get processing statistics for a route
    question: How many messages has a route processed and what is its error rate?
  - id: getMonitoringDashboard
    intent: Get the Rhapsody monitoring dashboard
    question: What is the overall health of the Rhapsody engine right now?
  - id: getHealthStatus
    intent: Get the health status of Rhapsody
    question: Is the Rhapsody engine healthy overall?
  - id: listMonitoringAlerts
    intent: List active monitoring alerts
    question: What alerts are currently raised on Rhapsody?
  - id: acknowledgeAlert
    intent: Acknowledge a monitoring alert
    question: How do I mark a raised alert as reviewed?
  phrasing_ops: 5
  slug: orion-monitoring-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Admission, discharge, and transfer notifications
  name: Orion Health Notifications API
  phrasing_intents:
  - id: listNotifications
    intent: List ADT notifications
    question: What admission, discharge and transfer notifications have been sent for a patient?
  - id: listNotificationSubscriptions
    intent: List ADT notification subscriptions
    question: Which ADT notifications am I currently subscribed to?
  - id: createNotificationSubscription
    intent: Subscribe to ADT notifications
    question: How do I get notified when a patient is admitted to a hospital?
  phrasing_ops: 3
  slug: orion-notifications-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Observation resources (vitals, labs, etc.)
  name: Orion Health Observation API
  phrasing_intents:
  - id: searchObservations
    intent: Search a patient's observations
    question: How do I pull a patient's vital signs and lab results from Orion Health?
  - id: createObservation
    intent: Record a new observation
    question: How do I record a new vital sign or lab result for a patient?
  - id: getObservation
    intent: Read an observation by ID
    question: How do I fetch one observation by its logical ID?
  phrasing_ops: 3
  slug: orion-observation-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Patient resources
  name: Orion Health Patient API
  phrasing_intents:
  - id: searchPatients
    intent: Search patients by name, birthdate or identifier
    question: How do I find a patient by their medical record number?
  - id: createPatient
    intent: Create a new patient record
    question: How do I add a new patient to the system?
  - id: getPatient
    intent: Read a patient record by ID
    question: How do I look up one patient's record?
  - id: updatePatient
    intent: Update an existing patient record
    question: How do I change a patient's address or phone number?
  - id: getPatientHistory
    intent: Get the version history of a patient record
    question: How do I see the change history of a patient record?
  phrasing_ops: 5
  slug: orion-patient-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Patient identity matching and cross-referencing (MPI)
  name: Orion Health Patient Identity API
  phrasing_intents:
  - id: matchPatient
    intent: Match a patient across organizations
    question: How do I find an existing patient record across the HIE network using demographics?
  - id: getPatientIdentifiers
    intent: Get a patient's cross-reference identifiers
    question: Which organizations hold identifiers for a patient I already matched?
  - id: locatePatientRecords
    intent: Locate a patient's clinical records across organizations
    question: Which organizations hold clinical records for a patient I matched?
  phrasing_ops: 3
  slug: orion-patient-identity-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on Procedure resources
  name: Orion Health Procedure API
  phrasing_intents:
  - id: searchProcedures
    intent: Search a patient's procedures
    question: Which procedures have been performed on a patient?
  - id: getProcedure
    intent: Read a procedure by ID
    question: How do I look up one procedure by its ID?
  phrasing_ops: 2
  slug: orion-procedure-api
- baseURL: https://api.orionhealth.com/hie
  baseurl_source: contract
  description: Provider and organization directory lookups
  name: Orion Health Provider Directory API
  phrasing_intents:
  - id: searchProviders
    intent: Search the provider directory
    question: Which doctors or clinics in a city accept patients from my practice?
  - id: getProvider
    intent: Get a provider's details
    question: What are the details of a specific provider in the directory?
  phrasing_ops: 2
  slug: orion-provider-directory-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Healthcare quality measure tracking
  name: Orion Health Quality Measures API
  phrasing_intents:
  - id: listQualityMeasures
    intent: List healthcare quality measures
    question: Which HEDIS and CMS quality measures are being tracked?
  - id: getQualityMeasureResults
    intent: Get performance results for a quality measure
    question: What is the numerator, denominator and compliance rate for a quality measure?
  phrasing_ops: 2
  slug: orion-quality-measures-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Patient registry management
  name: Orion Health Registries API
  phrasing_intents:
  - id: listRegistries
    intent: List patient registries
    question: Which patient registries are configured for our organization?
  - id: getRegistry
    intent: Get a patient registry
    question: What are the details of a specific patient registry?
  - id: listRegistryPatients
    intent: List patients in a registry
    question: Who is enrolled in a given patient registry?
  phrasing_ops: 3
  slug: orion-registries-api
- baseURL: https://api.orionhealth.com/population-health
  baseurl_source: contract
  description: Patient risk scoring and stratification
  name: Orion Health Risk Stratification API
  phrasing_intents:
  - id: listRiskScores
    intent: List patient risk scores
    question: What risk score does each patient in my registry have?
  - id: getPatientRiskScore
    intent: Get a patient's risk score
    question: What is a specific patient's current risk score?
  phrasing_ops: 2
  slug: orion-risk-stratification-api
- baseURL: https://api.orionhealth.com/rhapsody
  baseurl_source: contract
  description: Integration route management
  name: Orion Health Routes API
  phrasing_intents:
  - id: listRoutes
    intent: List integration routes
    question: Which integration routes are configured in Rhapsody?
  - id: getRoute
    intent: Get an integration route
    question: What is the configuration of one integration route?
  - id: startRoute
    intent: Start an integration route
    question: How do I start a stopped integration route?
  - id: stopRoute
    intent: Stop an integration route
    question: How do I stop an integration route from processing messages?
  - id: restartRoute
    intent: Restart an integration route
    question: How do I restart an integration route?
  - id: getRouteStatistics
    intent: Get processing statistics for a route
    question: How many messages has a route processed and what is its error rate?
  phrasing_ops: 6
  slug: orion-routes-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on AllergyIntolerance resources
  name: Orion Health Allergy Intolerance API
  phrasing_intents:
  - id: searchAllergyIntolerances
    intent: Search allergy and intolerance records
    question: Which allergies and intolerances are recorded for a patient?
  - id: getAllergyIntolerance
    intent: Read an allergy intolerance record
    question: How do I look up one allergy intolerance by ID?
  phrasing_ops: 2
  slug: orion-health-allergy-intolerance-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on CarePlan resources
  name: Orion Health Care plan API
  phrasing_intents:
  - id: searchCarePlans
    intent: Search care plans
    question: Which care plans are planned for a patient?
  - id: getCarePlan
    intent: Read a care plan
    question: How do I read one care plan by ID?
  phrasing_ops: 2
  slug: orion-health-care-plan-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on DocumentReference resources
  name: Orion Health Document Reference API
  phrasing_intents:
  - id: searchDocumentReferences
    intent: Search clinical document references
    question: How do I find a patient's discharge summaries or reports?
  - id: getDocumentReference
    intent: Get a document reference by ID
    question: How do I fetch one clinical document reference by its ID?
  phrasing_ops: 2
  slug: orion-health-document-reference-api
- baseURL: https://api.orionhealth.com/fhir
  baseurl_source: declared
  description: Operations on MedicationRequest resources
  name: Orion Health Medication Request API
  phrasing_intents:
  - id: searchMedicationRequests
    intent: Search medication requests
    question: Can I find prescriptions written for a patient?
  - id: getMedicationRequest
    intent: Read a medication request
    question: Can I look up one prescription by its ID?
  phrasing_ops: 2
  slug: orion-health-medication-request-api
artifact_total: 126
asyncapis:
- description: 'The Orion Health Rhapsody Integration Engine processes healthcare messages in real-time across connected healthcare systems. This specification describes the event-driven messaging patterns supported '
  name: Orion Health Rhapsody Messaging Events
  slug: orion-health-rhapsody-messaging-asyncapi
collections:
- collection_type: postman
  name: Orion Health FHIR Alerts API
  slug: postman-orion-health-alerts-api
- collection_type: postman
  name: Orion Health FHIR Alerts AllergyIntolerance API
  slug: postman-orion-health-allergyintolerance-api
- collection_type: postman
  name: Orion Health FHIR Alerts Analytics API
  slug: postman-orion-health-analytics-api
- collection_type: postman
  name: Orion Health FHIR Alerts Audit API
  slug: postman-orion-health-audit-api
- collection_type: postman
  name: Orion Health FHIR Alerts Care Programs API
  slug: postman-orion-health-care-programs-api
- collection_type: postman
  name: Orion Health FHIR Alerts CarePlan API
  slug: postman-orion-health-careplan-api
- collection_type: postman
  name: Orion Health FHIR Alerts Cohorts API
  slug: postman-orion-health-cohorts-api
- collection_type: postman
  name: Orion Health FHIR Alerts Communication Points API
  slug: postman-orion-health-communication-points-api
- collection_type: postman
  name: Orion Health FHIR Alerts Condition API
  slug: postman-orion-health-condition-api
- collection_type: postman
  name: Orion Health FHIR Alerts Configuration API
  slug: postman-orion-health-configuration-api
- collection_type: postman
  name: Orion Health FHIR Alerts Consent API
  slug: postman-orion-health-consent-api
- collection_type: postman
  name: Orion Health FHIR Alerts DiagnosticReport API
  slug: postman-orion-health-diagnosticreport-api
- collection_type: postman
  name: Orion Health FHIR Alerts DocumentReference API
  slug: postman-orion-health-documentreference-api
- collection_type: postman
  name: Orion Health FHIR Alerts Documents API
  slug: postman-orion-health-documents-api
- collection_type: postman
  name: Orion Health FHIR Alerts Encounter API
  slug: postman-orion-health-encounter-api
- collection_type: postman
  name: Orion Health FHIR Alerts Immunization API
  slug: postman-orion-health-immunization-api
- collection_type: postman
  name: Orion Health FHIR Alerts Lookup Tables API
  slug: postman-orion-health-lookup-tables-api
- collection_type: postman
  name: Orion Health FHIR Alerts MedicationRequest API
  slug: postman-orion-health-medicationrequest-api
- collection_type: postman
  name: Orion Health FHIR Alerts Message Queues API
  slug: postman-orion-health-message-queues-api
- collection_type: postman
  name: Orion Health FHIR Alerts Messages API
  slug: postman-orion-health-messages-api
- collection_type: postman
  name: Orion Health FHIR Alerts Metadata API
  slug: postman-orion-health-metadata-api
- collection_type: postman
  name: Orion Health FHIR Alerts Monitoring API
  slug: postman-orion-health-monitoring-api
- collection_type: postman
  name: Orion Health FHIR Alerts Notifications API
  slug: postman-orion-health-notifications-api
- collection_type: postman
  name: Orion Health FHIR Alerts Observation API
  slug: postman-orion-health-observation-api
- collection_type: postman
  name: Orion Health FHIR Alerts Patient API
  slug: postman-orion-health-patient-api
- collection_type: postman
  name: Orion Health FHIR Alerts Patient Identity API
  slug: postman-orion-health-patient-identity-api
- collection_type: postman
  name: Orion Health FHIR Alerts Procedure API
  slug: postman-orion-health-procedure-api
- collection_type: postman
  name: Orion Health FHIR Alerts Provider Directory API
  slug: postman-orion-health-provider-directory-api
- collection_type: postman
  name: Orion Health FHIR Alerts Quality Measures API
  slug: postman-orion-health-quality-measures-api
- collection_type: postman
  name: Orion Health FHIR Alerts Registries API
  slug: postman-orion-health-registries-api
- collection_type: postman
  name: Orion Health FHIR Alerts Risk Stratification API
  slug: postman-orion-health-risk-stratification-api
- collection_type: postman
  name: Orion Health FHIR Alerts Routes API
  slug: postman-orion-health-routes-api
- collection_type: open
  name: Orion Health FHIR Alerts API
  slug: open-orion-health-alerts-api
- collection_type: open
  name: Orion Health FHIR Alerts AllergyIntolerance API
  slug: open-orion-health-allergyintolerance-api
- collection_type: open
  name: Orion Health FHIR Alerts Analytics API
  slug: open-orion-health-analytics-api
- collection_type: open
  name: Orion Health FHIR Alerts Audit API
  slug: open-orion-health-audit-api
- collection_type: open
  name: Orion Health FHIR Alerts Care Programs API
  slug: open-orion-health-care-programs-api
- collection_type: open
  name: Orion Health FHIR Alerts CarePlan API
  slug: open-orion-health-careplan-api
- collection_type: open
  name: Orion Health FHIR Alerts Cohorts API
  slug: open-orion-health-cohorts-api
- collection_type: open
  name: Orion Health FHIR Alerts Communication Points API
  slug: open-orion-health-communication-points-api
- collection_type: open
  name: Orion Health FHIR Alerts Condition API
  slug: open-orion-health-condition-api
- collection_type: open
  name: Orion Health FHIR Alerts Configuration API
  slug: open-orion-health-configuration-api
- collection_type: open
  name: Orion Health FHIR Alerts Consent API
  slug: open-orion-health-consent-api
- collection_type: open
  name: Orion Health FHIR Alerts DiagnosticReport API
  slug: open-orion-health-diagnosticreport-api
- collection_type: open
  name: Orion Health FHIR Alerts DocumentReference API
  slug: open-orion-health-documentreference-api
- collection_type: open
  name: Orion Health FHIR Alerts Documents API
  slug: open-orion-health-documents-api
- collection_type: open
  name: Orion Health FHIR Alerts Encounter API
  slug: open-orion-health-encounter-api
- collection_type: open
  name: Orion Health FHIR API
  slug: open-orion-health-fhir
- collection_type: open
  name: Orion Health HIE API
  slug: open-orion-health-hie
- collection_type: open
  name: Orion Health FHIR Alerts Immunization API
  slug: open-orion-health-immunization-api
- collection_type: open
  name: Orion Health FHIR Alerts Lookup Tables API
  slug: open-orion-health-lookup-tables-api
- collection_type: open
  name: Orion Health FHIR Alerts MedicationRequest API
  slug: open-orion-health-medicationrequest-api
- collection_type: open
  name: Orion Health FHIR Alerts Message Queues API
  slug: open-orion-health-message-queues-api
- collection_type: open
  name: Orion Health FHIR Alerts Messages API
  slug: open-orion-health-messages-api
- collection_type: open
  name: Orion Health FHIR Alerts Metadata API
  slug: open-orion-health-metadata-api
- collection_type: open
  name: Orion Health FHIR Alerts Monitoring API
  slug: open-orion-health-monitoring-api
- collection_type: open
  name: Orion Health FHIR Alerts Notifications API
  slug: open-orion-health-notifications-api
- collection_type: open
  name: Orion Health FHIR Alerts Observation API
  slug: open-orion-health-observation-api
- collection_type: open
  name: Orion Health FHIR Alerts Patient API
  slug: open-orion-health-patient-api
- collection_type: open
  name: Orion Health FHIR Alerts Patient Identity API
  slug: open-orion-health-patient-identity-api
- collection_type: open
  name: Orion Health Population Health API
  slug: open-orion-health-population-health
- collection_type: open
  name: Orion Health FHIR Alerts Procedure API
  slug: open-orion-health-procedure-api
- collection_type: open
  name: Orion Health FHIR Alerts Provider Directory API
  slug: open-orion-health-provider-directory-api
- collection_type: open
  name: Orion Health FHIR Alerts Quality Measures API
  slug: open-orion-health-quality-measures-api
- collection_type: open
  name: Orion Health FHIR Alerts Registries API
  slug: open-orion-health-registries-api
- collection_type: open
  name: Orion Health Rhapsody Integration API
  slug: open-orion-health-rhapsody
- collection_type: open
  name: Orion Health FHIR Alerts Risk Stratification API
  slug: open-orion-health-risk-stratification-api
- collection_type: open
  name: Orion Health FHIR Alerts Routes API
  slug: open-orion-health-routes-api
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.orionhealth.io/knowledge-hub/terms/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.orionhealth.io/knowledge-hub/getting-started/
- group: design
  href: https://artifacts.apis.io/orion-health/rules/orion-health-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-health-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-health/rules/orion-health-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-health-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-health/rules/orion-health-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-health-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-health/json-ld/orion-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orion-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/orion-health/vocabulary/orion-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orion-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/orion-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orion-health/data-model/orion-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orion-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/orion-health/errors/orion-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orion-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orion-health/conformance/orion-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orion-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/orion-health/hosts/orion-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orion-health-hosts.yml
- group: other
  href: https://artifacts.apis.io/orion-health/vendors/orion-health-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orion-health-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://developer.orionhealth.io/pricing/
- group: commercial
  href: https://artifacts.apis.io/orion-health/plans/orion-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orion-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orion-health/rate-limits/orion-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orion-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orion-health/finops/orion-health-finops.yml
  title: ''
  type: FinOps
  url: finops/orion-health-finops.yml
- group: other
  href: https://artifacts.apis.io/orion-health/capabilities/orion-health-capability-edges.yml
  title: Orion Health Business Capability Map
  type: CapabilityMap
  url: capabilities/orion-health-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/security/orion-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.orionhealth.io/
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Blog
  url: https://www.orionhealth.com/feed/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/orion-health/overview
- group: agent
  href: https://artifacts.apis.io/orion-health/agentic-access/orion-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orion-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/security/orion-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/authentication/orion-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orion-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/scopes/orion-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orion-health-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/orion-health
- group: start
  title: ''
  type: Portal
  url: https://developer.orionhealth.io/
- group: operate
  title: ''
  type: Support
  url: https://www.orionhealth.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orionhealth.com/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.orionhealth.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.orionhealth.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orionhealth.com
- group: company
  title: ''
  type: Website
  url: https://www.orionhealth.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orionhealth
- group: operate
  title: ''
  type: Community
  url: https://community.orionhealth.com
- group: agent
  href: https://artifacts.apis.io/orion-health/agentic-access/orion-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orion-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/security/orion-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/authentication/orion-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orion-health-authentication.yml
- group: auth
  href: https://artifacts.apis.io/orion-health/scopes/orion-health-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/orion-health-scopes.yml
- group: other
  href: https://artifacts.apis.io/orion-health/privacy/orion-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orion-health-privacy-policy.yml
created: '2026-05-28'
description: Orion Health provides a comprehensive digital health platform enabling developers to build, integrate, and scale applications across a wide range of healthcare scenarios, including patient engagement, population health management, clinical data exchange, and care coordination. The platform supports standards such as FHIR and HL7, offers sandbox environments, and includes tools for analytics, audit, and care program management, helping organizations modernize their health IT ecosystems.
finops:
- has_sources: true
  method: generated
  name: Orion Health Finops
  primary_unit: ''
  service_category: Healthcare Interoperability
  slug: orion-health-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/orion-health.png
json_schemas:
- name: AllergyIntolerance
  property_count: 10
  slug: orion-health-allergy-intolerance
- name: Bundle
  property_count: 5
  slug: orion-health-bundle
- name: Orion Health Population Health Care Plan
  property_count: 17
  slug: orion-health-care-plan
- name: DocumentReference
  property_count: 8
  slug: orion-health-document-reference
- name: MedicationRequest
  property_count: 10
  slug: orion-health-medication-request
- name: Orion Health FHIR Observation
  property_count: 28
  slug: orion-health-observation
- name: Orion Health FHIR Patient
  property_count: 20
  slug: orion-health-patient
jsonld:
- class_count: 73
  name: Orion Health Context
  property_count: 254
  slug: orion-health-context
- class_count: 5
  name: Orion Health Healthcare Context
  property_count: 17
  slug: orion-health-healthcare-context
layout: provider
modified: '2026-05-28'
name: Orion Health
nav: Providers
network: true
overview: 'Orion Health publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Alerts API, Analytics API, Audit API, and 30 more. Tagged areas include Health, Public APIs, Digital Health, Healthcare Platform, and Interoperability.


  The Orion Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 2 JSON-LD contexts, and 3 Spectral governance rulesets.


  Orion Health''s developer surface includes getting-started guide, pricing, engineering blog, authentication, developer portal, support, and 36 more developer resources.'
plans:
- name: Orion Health Plans Pricing
  plan_count: 1
  slug: orion-health-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 4
  name: Orion Health Rate Limits
  slug: orion-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Orion Health — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: orion-health-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Orion Health — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: orion-health-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 115
  extends:
  - spectral:oas
  name: Orion Health API Rules
  rule_count: 74
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 9
  slug: orion-health-rules
scopes:
- name: Orion Health Scopes
  scope_count: 24
  slug: orion-health-scopes
  summary_line: 24 scopes · authorizationCode/clientCredentials
score:
  band: developing
  composite: 43.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.44
      facet: regulatory
      mean: 12.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.97
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 32.0
    discoverability: 62.5
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 28.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/orion-health/orion-health-2026-06-20T191207.png
security:
- kind: authentication
  name: Orion Health Authentication
  slug: orion-health-authentication
  summary_line: apiKey/http/oauth2 · 4 schemes
- kind: domain-security
  name: Orion Health Domain Security
  slug: orion-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: orion-health-create-and-retrieve-cohort
  slug: orion-health-create-and-retrieve-cohort
  url: https://artifacts.apis.io/orion-health/skills/orion-health-create-and-retrieve-cohort.md
- name: orion-health-create-and-retrieve-patient
  slug: orion-health-create-and-retrieve-patient
  url: https://artifacts.apis.io/orion-health/skills/orion-health-create-and-retrieve-patient.md
- name: orion-health-documents-workflow
  slug: orion-health-documents-workflow
  url: https://artifacts.apis.io/orion-health/skills/orion-health-documents-workflow.md
- name: orion-health-enroll-patient-in-care-program
  slug: orion-health-enroll-patient-in-care-program
  url: https://artifacts.apis.io/orion-health/skills/orion-health-enroll-patient-in-care-program.md
- name: orion-health-observation-create-and-retrieve
  slug: orion-health-observation-create-and-retrieve
  url: https://artifacts.apis.io/orion-health/skills/orion-health-observation-create-and-retrieve.md
slug: orion-health
tags:
- Health
- Public APIs
- Digital Health
- Healthcare Platform
- Interoperability
website: https://developer.orionhealth.io/
---
