---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: Particle Health Agentic Access
  operation_count: 67
  slug: particle-health-agentic-access
  summary_line: 67 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: OAuth 2 client-credentials JWT issuance.
  name: Particle Health Authentication API
  phrasing_intents:
  - id: getAuthToken
    intent: Generate a JSON Web Token
    question: How do I get a bearer token to call the Particle Health API?
  phrasing_ops: 1
  slug: particle-health-authentication-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Batch query orchestration over patient cohorts.
  name: Particle Health Batches API
  phrasing_intents:
  - id: listBatches
    intent: List data export batches
    question: Which data export batches have I started?
  - id: createBatch
    intent: Start a data export batch
    question: How do I export CCDA or FHIR records for a group of patients?
  - id: getBatch
    intent: Get a data export batch's progress
    question: How far along is a patient data export batch?
  phrasing_ops: 3
  slug: particle-health-batches-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: C-CDA clinical document retrieval.
  name: Particle Health CCDA API
  phrasing_intents:
  - id: getCcdaFiles
    intent: Download a patient's CCDA documents
    question: Can I download a patient's clinical summary documents as a zip?
  phrasing_ops: 1
  slug: particle-health-ccda-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Incremental change retrieval since a previous query.
  name: Particle Health Deltas API
  phrasing_intents:
  - id: submitDeltasQuery
    intent: Start an incremental patient data query
    question: How do I pull only the patient data that changed since my last sync?
  - id: getDeltasQueryStatus
    intent: Check an incremental query's status
    question: Has my incremental deltas query finished?
  - id: collectDeltasFhirEverything
    intent: Get changed FHIR resources since last sync
    question: Can I get every FHIR resource changed for a patient since my last sync?
  - id: searchDeltasFhirResources
    intent: Search for new or changed FHIR records
    question: What changed in a patient's FHIR records since my last sync?
  - id: readDeltasFhirResource
    intent: Read one changed FHIR resource
    question: Can I read a single changed encounter or condition by its ID?
  - id: collectDeltasFlatDatasets
    intent: Get flat datasets changed since a timestamp
    question: Can I get flat datasets changed since a given timestamp?
  - id: getDeltasFlatResource
    intent: Get one flat dataset resource
    question: Can I read one flat dataset resource by its ID?
  phrasing_ops: 7
  slug: particle-health-deltas-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Document upload, retrieval, and deletion.
  name: Particle Health Documents API
  phrasing_intents:
  - id: submitDocument
    intent: Upload a discharge summary or CCDA
    question: How do I upload a patient discharge summary for ingestion?
  - id: getDocument
    intent: Get a submitted document
    question: How do I retrieve a document I submitted?
  - id: deleteDocument
    intent: Delete a submitted document
    question: How do I delete a document I uploaded?
  - id: getPatientDocuments
    intent: List documents for a patient
    question: What documents have been submitted for a patient?
  phrasing_ops: 4
  slug: particle-health-documents-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: FHIR R4 resource search and read.
  name: Particle Health FHIR API
  phrasing_intents:
  - id: collectDeltasFhirEverything
    intent: Get changed FHIR resources for a patient
    question: How do I get only the FHIR resources that changed for a patient since my last sync?
  - id: searchDeltasFhirResources
    intent: Search FHIR resource changes
    question: Which FHIR resources changed for a patient in the last sync?
  - id: readDeltasFhirResource
    intent: Read a changed FHIR resource
    question: What changed in a patient's record since my last sync?
  - id: createFhirPatient
    intent: Create a FHIR Patient resource
    question: How do I create a new FHIR Patient resource?
  - id: getFhirPatientEverything
    intent: Get all resources for a patient
    question: How do I get every FHIR resource related to a patient?
  - id: getFhirPatientQueryStatus
    intent: Check a patient query status
    question: Has my query for a patient's FHIR resources finished?
  - id: createFhirPatientQuery
    intent: Start a query for a patient's resources
    question: How do I start a query to get a patient's FHIR resources?
  - id: searchFhirResources
    intent: Search a FHIR resource type for a patient
    question: How do I search a FHIR resource type for a specific patient?
  phrasing_ops: 10
  slug: particle-health-fhir-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Query result file download.
  name: Particle Health Files API
  phrasing_intents:
  - id: downloadFile
    intent: Download one file from a query
    question: How do I download a single file returned by a patient data query?
  - id: downloadQueryZip
    intent: Download all files from a query as a zip
    question: Can I download every file returned by a query in one zipped archive?
  phrasing_ops: 2
  slug: particle-health-files-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Flat (normalized columnar) clinical data domains.
  name: Particle Health Flat API
  phrasing_intents:
  - id: collectDeltasFlatDatasets
    intent: Get flat datasets changed since a timestamp
    question: Which flat datasets changed since a given timestamp for a patient?
  - id: getDeltasFlatResource
    intent: Get a changed flat resource
    question: How do I fetch one changed flat resource for a patient?
  - id: submitFlatPatient
    intent: Start a flat query for a patient
    question: How do I request flat clinical data for a patient by demographics?
  - id: getFlatPatient
    intent: Get a flat patient record
    question: How do I retrieve a flat patient record by ID?
  - id: collectFlatDatasets
    intent: Collect flat datasets for a patient
    question: How do I collect flat clinical datasets for a patient?
  - id: getFlatResource
    intent: Get a flat FHIR resource for a patient
    question: How do I pull a single patient record from an HIE into my practice?
  - id: collectV2FlatDatasets
    intent: Collect flat datasets via v2
    question: How do I collect flat datasets using the v2 endpoint?
  phrasing_ops: 7
  slug: particle-health-flat-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: HL7v2 ADT messages.
  name: Particle Health HL7v2 API
  phrasing_intents:
  - id: getHl7v2Message
    intent: Get one HL7v2 ADT message
    question: Can I fetch a single HL7v2 admission message by ID?
  - id: getHl7v2Messages
    intent: List HL7v2 messages for a patient
    question: What HL7v2 messages have been sent for a patient?
  phrasing_ops: 2
  slug: particle-health-hl7v2-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Directory search over connected network organizations.
  name: Particle Health NetworkParticipants API
  phrasing_intents:
  - id: searchNetworkParticipants
    intent: Find healthcare organizations on the network
    question: Which healthcare organizations participate in Particle's connected networks?
  - id: searchNetworkParticipantsByState
    intent: Find network participants in a state
    question: Which network participants are located in a given state?
  - id: searchNetworkParticipantsByZipcode
    intent: Find network participants in a zip code
    question: Which network participants serve a particular zip code?
  phrasing_ops: 3
  slug: particle-health-networkparticipants-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Project-level webhook notification configuration.
  name: Particle Health Notifications API
  phrasing_intents:
  - id: listProjectNotifications
    intent: List a project's notifications
    question: What notifications have been sent for a project?
  - id: createProjectNotification
    intent: Create a webhook notification for a project
    question: How do I set up a webhook notification for a project?
  phrasing_ops: 2
  slug: particle-health-notifications-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Patient demographic registration and lookup.
  name: Particle Health Patients API
  phrasing_intents:
  - id: listPatients
    intent: List patients registered to my project
    question: Which patients are registered under my current project?
  - id: submitPatient
    intent: Register a patient's demographics
    question: How do I register a new patient's demographics and get a Patient ID?
  - id: getPatient
    intent: Get a patient's demographics
    question: What demographics are stored for a patient?
  - id: deletePatient
    intent: Delete a patient from my project
    question: Can I remove a patient from my project?
  - id: searchPatient
    intent: Search patients by demographic identifiers
    question: How do I find a patient by name and birth date?
  - id: createFhirPatient
    intent: Create a FHIR Patient resource
    question: Can I create a FHIR Patient resource from a patient?
  phrasing_ops: 6
  slug: particle-health-patients-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Project and service-account management.
  name: Particle Health Projects API
  phrasing_intents:
  - id: searchProjects
    intent: Search data projects
    question: How do I find projects that match a name or description?
  - id: searchServiceAccounts
    intent: Search service accounts
    question: Which service accounts exist in my Particle Health account?
  phrasing_ops: 2
  slug: particle-health-projects-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Patient provider mapping across the network.
  name: Particle Health ProviderMap API
  phrasing_intents:
  - id: getPatientProviderMap
    intent: Get a patient's healthcare organizations
    question: Which healthcare organizations has a patient been treated at across the network?
  phrasing_ops: 1
  slug: particle-health-providermap-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: One-time network query orchestration.
  name: Particle Health Queries API
  phrasing_intents:
  - id: getPatientQueryStatus
    intent: Check a patient's query status
    question: Has the query for a patient's records finished yet?
  - id: createPatientQuery
    intent: Start a query for a patient
    question: How do I request a patient's records from the network?
  - id: listQueries
    intent: List my queries
    question: Which queries have I started?
  - id: createQuery
    intent: Start a network query by demographics
    question: Can I start a query using only a patient's demographics?
  - id: getQuery
    intent: Get a query's status and results
    question: Where are the results of a query I started?
  - id: getFhirPatientQueryStatus
    intent: Check a patient's FHIR query status
    question: Has FHIR data been queried for a patient yet?
  - id: createFhirPatientQuery
    intent: Start a FHIR patient query
    question: How do I start a query for a patient using their FHIR patient ID?
  phrasing_ops: 7
  slug: particle-health-queries-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Real-time encounter, transition, and ADT alerts.
  name: Particle Health Signal API
  phrasing_intents:
  - id: getNetworkAlerts
    intent: List network alerts for Signal patients
    question: What network alerts have been generated for patients in my Signal project?
  - id: getNetworkAlert
    intent: Get one network alert
    question: How do I read a single network alert by its ID?
  - id: getPatientSignals
    intent: Get a patient's Signal alert history
    question: What signals has a patient triggered over time?
  - id: getPatientSignalsCohort
    intent: List patients in Signal monitoring
    question: Which patients are currently enrolled in Signal monitoring?
  phrasing_ops: 4
  slug: particle-health-signal-api
- baseURL: https://api.particlehealth.com
  baseurl_source: declared
  description: Patient subscription management for Signal.
  name: Particle Health Subscriptions API
  phrasing_intents:
  - id: listPatientSubscriptions
    intent: List a patient's subscriptions
    question: What subscriptions are currently active for a given patient?
  - id: createPatientSubscriptions
    intent: Subscribe a patient to Signal
    question: How do I subscribe a patient to Signal monitoring?
  - id: deletePatientSubscriptions
    intent: Remove a patient's subscriptions
    question: Can I unsubscribe a patient from Signal?
  - id: createCohortSubscriptions
    intent: Subscribe many patients to Signal at once
    question: Can I subscribe a whole group of patients to Signal in one call?
  - id: triggerSandboxWorkflow
    intent: Send test webhook events for a patient
    question: How do I test the Signal webhook for a patient?
  phrasing_ops: 5
  slug: particle-health-subscriptions-api
arazzos:
- description: Register a patient, subscribe to encounter (ADT) notifications, trigger a sandbox event, and retrieve the resulting HL7 v2 messages.
  name: Particle Health ADT Event Subscription
  slug: particle-health-adt-subscription-workflow
- description: Submit a clinical document to the network, then retrieve it and list all documents on file for the patient.
  name: Particle Health Clinical Document Exchange
  slug: particle-health-clinical-document-exchange-workflow
- description: Create a FHIR Patient, run a FHIR-native network query, poll for completion, then search and read individual US Core resources.
  name: Particle Health FHIR R4 Resource Query
  slug: particle-health-fhir-r4-resource-query-workflow
- description: Register a patient, run a network query, then discover which providers and organizations hold records for that patient.
  name: Particle Health Network Provider Discovery
  slug: particle-health-network-provider-discovery-workflow
- description: Authenticate, register a patient demographic, run a national query across the health information networks, poll until the query completes, then collect the aggregated clinical record.
  name: Particle Health National Patient Record Retrieval
  slug: particle-health-patient-record-retrieval-workflow
artifact_total: 76
asyncapis:
- description: ''
  name: Particle Health Webhooks
  slug: particle-health-webhooks
collections:
- collection_type: postman
  name: Particle Health Authentication API
  slug: postman-particle-health-authentication-api
- collection_type: postman
  name: Particle Health Authentication Batches API
  slug: postman-particle-health-batches-api
- collection_type: postman
  name: Particle Health Authentication CCDA API
  slug: postman-particle-health-ccda-api
- collection_type: postman
  name: Particle Health Authentication Deltas API
  slug: postman-particle-health-deltas-api
- collection_type: postman
  name: Particle Health Authentication Documents API
  slug: postman-particle-health-documents-api
- collection_type: postman
  name: Particle Health Authentication FHIR API
  slug: postman-particle-health-fhir-api
- collection_type: postman
  name: Particle Health Authentication Files API
  slug: postman-particle-health-files-api
- collection_type: postman
  name: Particle Health Authentication Flat API
  slug: postman-particle-health-flat-api
- collection_type: postman
  name: Particle Health Authentication HL7v2 API
  slug: postman-particle-health-hl7v2-api
- collection_type: postman
  name: Particle Health Authentication NetworkParticipants API
  slug: postman-particle-health-networkparticipants-api
- collection_type: postman
  name: Particle Health Authentication Notifications API
  slug: postman-particle-health-notifications-api
- collection_type: postman
  name: Particle Health Authentication Patients API
  slug: postman-particle-health-patients-api
- collection_type: postman
  name: Particle Health Authentication Projects API
  slug: postman-particle-health-projects-api
- collection_type: postman
  name: Particle Health Authentication ProviderMap API
  slug: postman-particle-health-providermap-api
- collection_type: postman
  name: Particle Health Authentication Queries API
  slug: postman-particle-health-queries-api
- collection_type: postman
  name: Particle Health Authentication Signal API
  slug: postman-particle-health-signal-api
- collection_type: postman
  name: Particle Health Authentication Subscriptions API
  slug: postman-particle-health-subscriptions-api
- collection_type: open
  name: Particle Health Authentication API
  slug: open-particle-health-authentication-api
- collection_type: open
  name: Particle Health Authentication Batches API
  slug: open-particle-health-batches-api
- collection_type: open
  name: Particle Health Authentication CCDA API
  slug: open-particle-health-ccda-api
- collection_type: open
  name: Particle Health Authentication Deltas API
  slug: open-particle-health-deltas-api
- collection_type: open
  name: Particle Health Authentication Documents API
  slug: open-particle-health-documents-api
- collection_type: open
  name: Particle Health Authentication FHIR API
  slug: open-particle-health-fhir-api
- collection_type: open
  name: Particle Health Authentication Files API
  slug: open-particle-health-files-api
- collection_type: open
  name: Particle Health Authentication Flat API
  slug: open-particle-health-flat-api
- collection_type: open
  name: Particle Health Authentication HL7v2 API
  slug: open-particle-health-hl7v2-api
- collection_type: open
  name: Particle Health Authentication NetworkParticipants API
  slug: open-particle-health-networkparticipants-api
- collection_type: open
  name: Particle Health Authentication Notifications API
  slug: open-particle-health-notifications-api
- collection_type: open
  name: Particle Health Authentication Patients API
  slug: open-particle-health-patients-api
- collection_type: open
  name: Particle Health Authentication Projects API
  slug: open-particle-health-projects-api
- collection_type: open
  name: Particle Health Authentication ProviderMap API
  slug: open-particle-health-providermap-api
- collection_type: open
  name: Particle Health Authentication Queries API
  slug: open-particle-health-queries-api
- collection_type: open
  name: Particle Health Authentication Signal API
  slug: open-particle-health-signal-api
- collection_type: open
  name: Particle Health Authentication Subscriptions API
  slug: open-particle-health-subscriptions-api
- collection_type: open
  name: Particle Health API
  slug: open-particle-health
common:
- group: other
  href: https://artifacts.apis.io/particle-health/capabilities/particle-health-capability-edges.yml
  title: Particle Health Business Capability Map
  type: CapabilityMap
  url: capabilities/particle-health-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/particle-health/overview
- group: agent
  href: https://artifacts.apis.io/particle-health/agentic-access/particle-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/particle-health-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/particle-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/particle-health-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/particle-health-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/authentication/particle-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/particle-health-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ParticleHealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/particle-health
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/particle_health
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCMT35sx6GKvA1mzMP6qyVkw
- group: company
  title: ''
  type: Website
  url: https://particlehealth.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.particlehealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.particlehealth.com/reference/getting-started
- group: other
  title: ''
  type: Developer
  url: https://docs.particlehealth.com/docs/getting-started-for-developers
- group: start
  title: ''
  type: Sandbox
  url: https://docs.particlehealth.com/docs/test-patient-sandbox
- group: operate
  title: ''
  type: StatusPage
  url: https://status.particlehealth.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.particlehealth.com/docs/
- group: other
  title: ''
  type: Glossary
  url: https://docs.particlehealth.com/docs/glossary
- group: company
  title: ''
  type: Blog
  url: https://particlehealth.com/blog
- group: other
  title: ''
  type: Resources
  url: https://particlehealth.com/resources
- group: operate
  title: ''
  type: Contact
  url: https://particlehealth.com/contact
- group: operate
  title: ''
  type: Support
  url: ''
- group: auth
  title: ''
  type: ComplianceContact
  url: ''
- group: operate
  title: ''
  type: MediaContact
  url: ''
- group: operate
  title: ''
  type: PressReleases
  url: https://particlehealth.com/blog
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/particlehealth/particle-health-api
- group: agent
  title: ''
  type: LLMs
  url: https://docs.particlehealth.com/llms.txt
- group: design
  href: https://artifacts.apis.io/particle-health/json-ld/particle-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/particle-health-context.jsonld
- group: docs
  href: https://artifacts.apis.io/particle-health/json-schema/particle-health-patient-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/particle-health-patient-schema.json
- group: docs
  href: https://artifacts.apis.io/particle-health/json-schema/particle-health-query-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/particle-health-query-schema.json
- group: commercial
  href: https://artifacts.apis.io/particle-health/plans/particle-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/particle-health-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/particle-health/rate-limits/particle-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/particle-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/particle-health/finops/particle-health-finops.yml
  title: ''
  type: FinOps
  url: finops/particle-health-finops.yml
- group: design
  href: https://artifacts.apis.io/particle-health/vocabulary/particle-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/particle-health-vocabulary.yml
- group: design
  title: ''
  type: ArazzoWorkflows
  url: ''
- group: build
  href: https://artifacts.apis.io/particle-health/packages/particle-health-packages.yml
  title: ''
  type: Packages
  url: packages/particle-health-packages.yml
- group: build
  href: https://artifacts.apis.io/particle-health/packages/particle-health-packages.yml
  title: ''
  type: SDKs
  url: packages/particle-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/particle-health/mcp/particle-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/particle-health-mcp.yml
- group: design
  href: https://artifacts.apis.io/particle-health/asyncapi/particle-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/particle-health-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/particle-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/particle-health/conformance/particle-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/particle-health-conformance.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-trust-center.yml
  title: ''
  type: Compliance
  url: security/particle-health-trust-center.yml
- group: design
  href: https://artifacts.apis.io/particle-health/errors/particle-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/particle-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/particle-health/lifecycle/particle-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/particle-health-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/particle-health/lifecycle/particle-health-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/particle-health-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/particle-health/security/particle-health-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/particle-health-vulnerability-disclosure.yml
- group: start
  href: https://artifacts.apis.io/particle-health/sandbox/particle-health-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/particle-health-sandbox.yml
- group: design
  href: https://artifacts.apis.io/particle-health/conventions/particle-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/particle-health-conventions.yml
- group: design
  href: https://artifacts.apis.io/particle-health/data-model/particle-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/particle-health-data-model.yml
- group: agent
  href: https://artifacts.apis.io/particle-health/llms/particle-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/particle-health-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://particlehealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://particlehealth.com/privacy-policy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://particlehealth.com/developers
- group: commercial
  href: https://artifacts.apis.io/particle-health/terms/particle-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/particle-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/particle-health/privacy/particle-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/particle-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/particle-health/compliance/particle-health-compliance.yml
  title: ''
  type: Attestations
  url: compliance/particle-health-compliance.yml
- group: other
  href: https://artifacts.apis.io/particle-health/eligibility/particle-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/particle-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/particle-health/ai-preferences/particle-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/particle-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/particle-health/data-license/particle-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/particle-health-data-license.yml
created: '2026-05-24'
description: Particle Health is a healthcare data interoperability platform that aggregates patient medical records from across the US healthcare system into a single RESTful API. Particle is connected to all three nationwide health information exchange networks (Carequality, CommonWell, eHealth Exchange), TEFCA / QHIN partners, state HIEs (Healthix in New York, Manifest MedEx in California), and Surescripts for pharmacy data. The platform exposes patient demographics, clinical resources, and document retrieval via FHIR R4, C-CDA, Flat, and Deltas formats, layered with deduplication, normalization, AI summarization (Particle Snapshot), real-time encounter and transition alerts (Particle Signal), and longitudinal patient journey tracking (Particle Navigator). Customer segments include value-based care organizations, payers, health systems, primary and specialty providers, and digital health developers.
finops:
- has_sources: false
  method: generated
  name: Particle Health Finops
  primary_unit: query
  service_category: API
  slug: particle-health-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/particle-health.png
json_schemas:
- name: Particle Health Patient
  property_count: 10
  slug: particle-health-patient
- name: Particle Health Query
  property_count: 9
  slug: particle-health-query
jsonld:
- class_count: 0
  name: Particle Health Context
  property_count: 9
  slug: particle-health-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.particlehealth.com.
  name: Particle Health MCP Server
  slug: particle-health-mcp-yml
modified: '2026-08-14'
name: Particle Health
nav: Providers
network: true
overview: 'Particle Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Authentication API, Batches API, CCDA API, and 14 more. Tagged areas include ADT, C-CDA, Care Coordination, Carequality, and Clinical Data.


  The Particle Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Particle Health''s developer surface includes authentication, YouTube channel, documentation, API reference, sandbox, changelog, engineering blog, and 49 more developer resources.'
plans:
- name: Particle Health Plans Pricing
  plan_count: 3
  slug: particle-health-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 4
  name: Particle Health Rate Limits
  slug: particle-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Particle Health — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: particle-health-jsonschema-spectral-rules
score:
  band: exemplar
  composite: 67.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.41
      facet: regulatory
      mean: 12.1
      score: 41.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.25
  coverage:
    artifact_dirs: 44
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 23.5
    contract_quality: 60.7
    developer_ergonomics: 78.4
    discoverability: 76.7
    operational_transparency: 85.7
  previous_composite: 67.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 41.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/particle-health/particle-health-2026-06-20T191425.png
security:
- kind: authentication
  name: Particle Health Authentication
  slug: particle-health-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Particle Health Domain Security
  slug: particle-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Particle Health Vulnerability Disclosure
  slug: particle-health-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Particle Health Trust Center
  slug: particle-health-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 5
skills:
- name: particle-health-adt-event-subscription
  slug: particle-health-adt-event-subscription
  url: https://artifacts.apis.io/particle-health/skills/particle-health-adt-event-subscription.md
- name: particle-health-clinical-document-exchange
  slug: particle-health-clinical-document-exchange
  url: https://artifacts.apis.io/particle-health/skills/particle-health-clinical-document-exchange.md
- name: particle-health-fhir-r4-resource-query
  slug: particle-health-fhir-r4-resource-query
  url: https://artifacts.apis.io/particle-health/skills/particle-health-fhir-r4-resource-query.md
- name: particle-health-national-patient-record-retrieval
  slug: particle-health-national-patient-record-retrieval
  url: https://artifacts.apis.io/particle-health/skills/particle-health-national-patient-record-retrieval.md
- name: particle-health-network-provider-discovery
  slug: particle-health-network-provider-discovery
  url: https://artifacts.apis.io/particle-health/skills/particle-health-network-provider-discovery.md
slug: particle-health
tags:
- ADT
- C-CDA
- Care Coordination
- Carequality
- Clinical Data
- Common Well
- Deltas
- eHealth Exchange
- Electronic Health Records
- FHIR
- Health Data
- Health Information Exchange
- Healthcare
- HIE
- HL7
- HL7v2
- Interoperability
- Medical Records
- Patients
- Pharmacy
- QHIN
- Surescripts
- TEFCA
- USCDI
website: https://particlehealth.com/
---
