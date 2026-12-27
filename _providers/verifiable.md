---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 264
  human_in_the_loop: 6
  name: Verifiable Agentic Access
  operation_count: 519
  slug: verifiable-agentic-access
  summary_line: 519 operations · 264 acting · 6 human-in-the-loop
api_count: 2
apis:
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints to list and dismiss active alerts. Alerts are triggered when an important event occurs that warrants user involvement. An alert can be considered dismissed if it has a dismissal timestamp an
  name: Verifiable Alerts API
  phrasing_intents:
  - id: GetAlert
    intent: Get an alert
    question: What is the status of a specific alert?
  - id: DismissAlert
    intent: Dismiss an alert
    question: How do I mark an alert as dismissed?
  - id: GetAlertAggregations
    intent: Count active and dismissed alerts
    question: How many of my alerts are still active versus dismissed?
  - id: ListAlerts
    intent: List alerts
    question: Which alerts are waiting for me to act on them?
  phrasing_ops: 4
  slug: verifiable-alerts-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Each API call that results in data being created, updated or deleted will result in one or more entries in the audit log. Using the endpoints provided in this section it is possible to list entries in
  name: Verifiable Audit API
  phrasing_intents:
  - id: ListEventLogEntries
    intent: List audit log events
    question: Who triggered each event in my audit log?
  phrasing_ops: 1
  slug: verifiable-audit-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoint allow you to create and manage access tokens to be used in API calls. Unlike most other endpoints, when creating an access token, these do not require an access token to be used. Instea
  name: Verifiable Authentication API
  phrasing_intents:
  - id: PasswordAuth
    intent: Log in with email and password
    question: How do I get an access token using my email and password?
  - id: PasswordReset
    intent: Reset a password with a token
    question: How do I set a new password using the reset token I received by email?
  - id: RequestPasswordReset
    intent: Request a password reset email
    question: How do I get a password reset link sent to my email?
  - id: GoogleAuth
    intent: Sign in with Google
    question: Can I sign in to Verifiable with my Google account?
  - id: ListActiveAccessTokens
    intent: List my active access tokens
    question: Which access tokens are still valid for my account?
  - id: InvalidateAccessToken
    intent: Invalidate one access token
    question: How do I revoke a single access token?
  - id: InvalidateAccessTokens
    intent: Invalidate several access tokens
    question: Can I revoke multiple access tokens at once?
  - id: OAuthToken
    intent: Get an OAuth access token
    question: How do I get an OAuth 2.0 access token for machine-to-machine authentication?
  phrasing_ops: 8
  slug: verifiable-authentication-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoints allow you to add board certifications to a provider and perform certification lookups. Please note that a lookup may take some time depending on the load and performance of the externa
  name: Verifiable BoardCertifications API
  phrasing_intents:
  - id: ListBoardCertificationSources
    intent: List board certification sources (deprecated)
    question: Which board certification sources are currently supported for verification?
  phrasing_ops: 1
  slug: verifiable-boardcertifications-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The CognitoFormsWebhook API from Verifiable — 1 operation(s) for cognitoformswebhook.
  name: Verifiable CognitoFormsWebhook API
  phrasing_intents:
  - id: CognitoFormsWebhook
    intent: Receive Cognito Forms webhook events
    question: How does Cognito Forms send form submissions to my webhook?
  phrasing_ops: 1
  slug: verifiable-cognitoformswebhook-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The CreateOAuthCredentialsClientSecret API from Verifiable — 1 operation(s) for createoauthcredentialsclientsecret.
  name: Verifiable CreateOAuthCredentialsClientSecret API
  phrasing_intents:
  - id: CreateOAuthCredentialsClientSecret
    intent: Create an OAuth client secret
    question: How do I generate a client secret for an OAuth client?
  phrasing_ops: 1
  slug: verifiable-createoauthcredentialsclientsecret-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoints allow you to create and get credentialing requests. A credentialing request is a workflow that supports the creation of a credentialing packet. You can create a request for Verifiable'
  name: Verifiable CredentialingRequests API
  phrasing_intents:
  - id: AggregateCredentialingRequestOwners
    intent: Count credentialing request owners
    question: Which credentialing request owners are assigned to providers?
  - id: CreateCredentialingRequest
    intent: Request credentialing for a provider or facility
    question: How do I start credentialing for a provider?
  - id: ListCredentialingRequests
    intent: List credentialing requests
    question: What credentialing requests are open for a provider?
  - id: CreateCredentialingRequestEvent
    intent: Add an event to a credentialing request
    question: How do I record a note on a credentialing request?
  - id: GetCredentialingRequest
    intent: Get a credentialing request
    question: What is the status of a credentialing request?
  - id: PatchCredentialingRequest
    intent: Change a credentialing request
    question: Can I reassign a credentialing request to another owner?
  - id: GetCredentialingRequestAggregations
    intent: Count credentialing requests by entity
    question: How many credentialing requests are open for facilities?
  - id: GetCredentialingRequestEvent
    intent: Get an event on a credentialing request
    question: What happened in a credentialing request's event history?
  phrasing_ops: 11
  slug: verifiable-credentialingrequests-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to scanning datasets and reading resulting matches. The supported datasets will grow over time and can be discovered via the [ListDatasets](/references/api/datasets/listdatasets) end
  name: Verifiable Datasets API
  phrasing_intents:
  - id: StartDatasetScan
    intent: Start a dataset scan
    question: How do I start a scan of a provider's data against a dataset?
  - id: ListDatasetScans
    intent: List dataset scans
    question: Which dataset scans have failed or are still running?
  - id: GetDatasetScan
    intent: Get a dataset scan's results
    question: What are the results of a dataset scan I started earlier?
  - id: ListDatasetMatches
    intent: List dataset matches
    question: Which records matched a provider's data in a dataset scan?
  - id: GetDataset
    intent: Get a dataset's metadata
    question: When was a particular dataset last updated, and what does its record schema look like?
  - id: ListDatasets
    intent: List available datasets
    question: Which datasets can I scan a provider against?
  - id: GetProviderDatasetScanParameters
    intent: Get scan parameters for a provider
    question: What parameters will a dataset scan use for a specific provider?
  - id: GetFacilityDatasetScanParameters
    intent: Get dataset scan parameters for a facility
    question: What dataset scan parameters does a facility use?
  phrasing_ops: 14
  slug: verifiable-datasets-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoints allow you to add DEA registration numbers to a provider and perform DEA registration lookups. Unlike license verifications a DEA registration lookup is done immediately.
  name: Verifiable DEA API
  phrasing_intents:
  - id: AttachDeaRegistration
    intent: Attach a DEA registration to a provider
    question: How do I start a DEA registration lookup for a provider?
  - id: GetDeaRegistration
    intent: Look up a DEA registration
    question: Is a particular DEA registration number valid for a provider?
  - id: DetachDeaRegistration
    intent: Detach a DEA registration from a provider
    question: How do I remove a DEA registration lookup from a provider?
  - id: GetDeaVerification
    intent: Get one DEA verification result
    question: What did a specific DEA verification return?
  - id: ResolveDeaVerificationProblems
    intent: Resolve a DEA verification with problems
    question: A DEA verification came back with a name mismatch, how do I fix it?
  - id: GetDeaVerificationDiff
    intent: Diff two DEA verifications
    question: How has a DEA registration changed between verifications?
  - id: ListDeaRegistrations
    intent: List DEA registrations on a provider
    question: Which DEA registrations are attached to a provider?
  - id: ListDeaVerifications
    intent: List verifications for a DEA registration
    question: Has a DEA registration been verified more than once?
  phrasing_ops: 8
  slug: verifiable-dea-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Definitions for static data
  name: Verifiable Definitions API
  phrasing_intents:
  - id: ListCountries
    intent: List supported countries
    question: Which countries does the verification service support?
  - id: ListTaxonomies
    intent: List NUCC provider taxonomy codes
    question: What NUCC taxonomy codes exist for healthcare providers?
  - id: ListTaxonomyGroups
    intent: List NUCC taxonomy groups
    question: What groups are NUCC taxonomy codes organized into?
  phrasing_ops: 3
  slug: verifiable-definitions-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The DeleteOAuthCredentialsClientSecret API from Verifiable — 1 operation(s) for deleteoauthcredentialsclientsecret.
  name: Verifiable DeleteOAuthCredentialsClientSecret API
  phrasing_intents:
  - id: DeleteOAuthCredentialsClientSecret
    intent: Revoke an OAuth client secret
    question: How do I rotate an OAuth client secret by deleting the old one?
  phrasing_ops: 1
  slug: verifiable-deleteoauthcredentialsclientsecret-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and retrieving Facility data. These APIs allow you to create, update, and retrieve facilities and their associated metadata. Each facility record includes key identifiers
  name: Verifiable Facilities API
  phrasing_intents:
  - id: CreateFacility
    intent: Create a healthcare facility
    question: How do I register a new healthcare facility?
  - id: ListFacilities
    intent: List healthcare facilities
    question: Which healthcare facilities are registered in Verifiable?
  - id: GetFacility
    intent: Get a healthcare facility
    question: What are the details of one healthcare facility?
  - id: PatchFacility
    intent: Update a healthcare facility
    question: How do I change a facility's name or address?
  - id: ListFacilityLicenseTypes
    intent: List facility license types
    question: What license types can facilities be licensed under?
  - id: ListFacilityAccreditations
    intent: List facility accreditations
    question: Which agencies have accredited facilities?
  - id: ListFacilityMedicareEnrollmentTypes
    intent: List facility Medicare enrollment types
    question: What Medicare enrollment types are available for facilities?
  - id: ListFacilityTaxonomies
    intent: List facility taxonomies
    question: What taxonomies are used to classify facilities?
  phrasing_ops: 8
  slug: verifiable-facilities-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and retrieving detailed Facility Info. These APIs allow you to manage key information associated with a facility, including NPI numbers, DEA registrations, liability insu
  name: Verifiable FacilitiesInfo API
  phrasing_intents:
  - id: GetFacilityInfo
    intent: Get a facility's profile information
    question: What is the name and address of a healthcare facility?
  - id: CreateFacilityNpiInfo
    intent: Add an NPI to a facility
    question: How do I add a National Provider Identifier to a healthcare facility?
  - id: ListFacilityNpiInfo
    intent: List a facility's NPIs
    question: Which National Provider Identifier numbers are on file for a facility?
  - id: GetFacilityNpiInfo
    intent: Get one NPI on a facility
    question: What does a single NPI on a facility record say?
  - id: PatchFacilityNpiInfo
    intent: Update an NPI on a facility
    question: Can I change the specialty an NPI on a facility applies to?
  - id: DeleteFacilityNpiInfo
    intent: Remove an NPI from a facility
    question: How do I remove a National Provider Identifier from a facility?
  - id: CreateFacilityDeaInfo
    intent: Add a DEA to a facility
    question: How do I add a Drug Enforcement Administration number to a healthcare facility?
  - id: ListFacilityDeaInfo
    intent: List a facility's DEA numbers
    question: Which Drug Enforcement Administration numbers are on file for a facility?
  phrasing_ops: 36
  slug: verifiable-facilitiesinfo-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: 'Endpoints related to managing and retrieving Facility Specialties. These APIs allow you to associate specialties with a specific facility, retrieve a list of assigned specialties, view details for an '
  name: Verifiable FacilitiesSpecialties API
  phrasing_intents:
  - id: CreateFacilitySpecialty
    intent: Add a specialty to a facility
    question: How do I add a specialty to a healthcare facility?
  - id: ListFacilitySpecialties
    intent: List a facility's specialties
    question: Which specialties does a healthcare facility hold?
  - id: GetFacilitySpecialty
    intent: Get one specialty of a facility
    question: What are the details of a single specialty held by a facility?
  - id: PatchFacilitySpecialty
    intent: Update a facility specialty
    question: Can I change when a facility specialty was credentialed?
  - id: DeleteFacilitySpecialty
    intent: Remove a specialty from a facility
    question: How do I remove a specialty from a healthcare facility?
  - id: ListFacilitySpecialtyInfosByType
    intent: List specialty info of a facility specialty by type
    question: What information is stored for a facility specialty of a given type?
  - id: ListFacilitySpecialtyInfos
    intent: List all info records for a facility specialty
    question: What info records are attached to a specialty at a healthcare facility?
  phrasing_ops: 7
  slug: verifiable-facilitiesspecialties-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints for binary file access. When any of the other APIs return file paths, these file paths are referring to the `path` parameter in the following API's. File paths are unique per organization, b
  name: Verifiable Files API
  phrasing_intents:
  - id: UploadFile
    intent: Upload a file without overwriting
    question: How do I upload a file only if it doesn't already exist?
  - id: UploadAndOverwriteFile
    intent: Upload or overwrite a file
    question: How do I upload a file and overwrite any existing file at that path?
  - id: DeleteFile
    intent: Delete a file
    question: How do I delete a file I no longer need?
  - id: DownloadFile
    intent: Download a file
    question: How do I download the contents of a file?
  - id: GetFileMetadata
    intent: Get a file's metadata
    question: What metadata is stored for a file?
  - id: ListUploadedFilesMetadata
    intent: List uploaded files
    question: Which files have I uploaded?
  - id: ListExportFilesMetadata
    intent: List exported event log files
    question: Where are my exported event logs?
  phrasing_ops: 7
  slug: verifiable-files-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and listing groups. Providers and payers can be associated with groups.
  name: Verifiable Groups API
  phrasing_intents:
  - id: CreateGroup
    intent: Create a medical provider group
    question: How do I create a new medical group for credentialing?
  - id: ListGroups
    intent: List medical provider groups
    question: Which medical provider groups exist in my account?
  - id: GetGroup
    intent: Get a medical provider group
    question: What NPI and tax ID are on file for a provider group?
  - id: PatchGroup
    intent: Update a medical provider group
    question: Can I change the name of an existing provider group?
  - id: DeleteGroup
    intent: Delete a medical provider group
    question: How do I delete a provider group and its associations?
  - id: ListGroupEnrollments
    intent: List a group's enrollments
    question: Which members have enrolled in a group?
  - id: ListGroupProviders
    intent: List a group's credentialing providers
    question: Which providers are credentialing under a medical group?
  - id: PatchGroupProviderRelation
    intent: Add or remove providers from a group
    question: How do I add providers to a medical group?
  phrasing_ops: 9
  slug: verifiable-groups-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoints are used for our integrations with 3rd party services. They are not intended to be consumed directly by most clients. Please contact us for more information on our integration possibil
  name: Verifiable Integrations API
  phrasing_intents:
  - id: FountainWebhook
    intent: Receive a webhook from Fountain
    question: How does Fountain send a webhook to my organization?
  - id: SalesforceDocumentRequest
    intent: Upload a document to Salesforce
    question: How do I upload a document to Salesforce through the integration?
  phrasing_ops: 2
  slug: verifiable-integrations-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoints allow you to add licenses to a provider and perform license lookups. Please note that a license lookup may take some time depending on the load and performance of the external data sou
  name: Verifiable Licenses API
  phrasing_intents:
  - id: ListProviderLicenses
    intent: List provider licenses
    question: Which licenses are held by a provider in a given state?
  - id: TriggerLicenseVerification
    intent: Verify a single license
    question: How do I re-run the verification for one license?
  - id: TriggerLicenseVerifications
    intent: Verify several licenses at once
    question: Can I verify all of a provider's licenses in one request?
  - id: DetachLicense
    intent: Detach a license from a provider
    question: How do I remove a license from a provider?
  - id: GetLicense
    intent: Get a provider's license
    question: What are the details and latest verification of a provider's license?
  - id: GetLicenseVerification
    intent: Get a license verification
    question: What did a past license verification return?
  - id: ResolveLicenseVerificationProblems
    intent: Resolve a license verification problem
    question: How do I fix a license verification that came back ambiguous?
  - id: GetLicenseVerificationDiff
    intent: Diff two license verifications
    question: How has a license changed between verifications?
  phrasing_ops: 15
  slug: verifiable-licenses-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The ListOAuthCredentials API from Verifiable — 1 operation(s) for listoauthcredentials.
  name: Verifiable ListOAuthCredentials API
  phrasing_intents:
  - id: ListOAuthCredentials
    intent: List OAuth credentials
    question: Which OAuth credentials are registered for my organization?
  phrasing_ops: 1
  slug: verifiable-listoauthcredentials-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: 'Endpoints to allow you to enable/disable monitoring or update monitoring settings for monitorable data. ## License Expiration Monitoring License Expiration Monitoring is a process that automatically p'
  name: Verifiable Monitoring API
  phrasing_intents:
  - id: CreateMonitor
    intent: Start monitoring a provider or facility dataset
    question: How do I start monitoring a provider's dataset?
  - id: ListMonitors
    intent: List monitored items
    question: Which licenses and datasets are currently being monitored?
  - id: BulkCreateSanctionsAndExclusionsMonitors
    intent: Bulk start monitoring sanctions and exclusions
    question: Can I start monitoring sanctions and exclusions for many providers at once?
  - id: GetMonitor
    intent: Get a monitored item
    question: What settings does a specific monitor have?
  - id: PatchMonitor
    intent: Change an existing monitor's settings
    question: Can I change how often an existing monitor runs?
  - id: DeleteMonitor
    intent: Stop monitoring an item
    question: How do I stop monitoring a provider's dataset?
  phrasing_ops: 6
  slug: verifiable-monitoring-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: These endpoints allow you to create and manage provider notes.
  name: Verifiable Notes API
  phrasing_intents:
  - id: CreateNote
    intent: Add a note to a provider
    question: How do I add a note to a provider?
  - id: ListNotes
    intent: List notes on a provider
    question: What notes have been added to a provider?
  - id: GetNote
    intent: Get a provider note
    question: What does a specific note on a provider say?
  - id: EditNote
    intent: Change a provider note
    question: How do I edit an existing note on a provider?
  - id: DeleteNote
    intent: Delete a provider note
    question: How do I remove a note from a provider?
  phrasing_ops: 5
  slug: verifiable-notes-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and listing payer plans.
  name: Verifiable PayerPlans API
  phrasing_intents:
  - id: CreatePayerPlan
    intent: Create a payer plan
    question: How do I set up a payer plan for a payer?
  - id: ListPayerPlans
    intent: List payer plans
    question: Which payer plans are set up for a payer?
  - id: GetPayerPlan
    intent: Get a payer plan
    question: What are the details of one payer plan?
  - id: PatchPayerPlan
    intent: Update a payer plan
    question: Can I rename an existing payer plan?
  - id: DeletePayerPlan
    intent: Delete a payer plan
    question: How do I delete a payer plan?
  phrasing_ops: 5
  slug: verifiable-payerplans-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and listing payers. Each payer can have zero or more payer plans.
  name: Verifiable Payers API
  phrasing_intents:
  - id: CreatePayer
    intent: Create a payer
    question: How do I add a new payer?
  - id: ListPayers
    intent: List all payers
    question: Which payers have I set up?
  - id: GetPayer
    intent: Get a payer
    question: What details are stored for one payer?
  - id: PatchPayer
    intent: Rename or update a payer
    question: Can I change a payer's name?
  - id: DeletePayer
    intent: Delete a payer and its plans
    question: What happens to a payer's plans when I delete it?
  phrasing_ops: 5
  slug: verifiable-payers-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and listing provider enrollments. Providers in a group can be associated to payer plans via provider enrollments.
  name: Verifiable ProviderEnrollments API
  phrasing_intents:
  - id: CreateProviderEnrollment
    intent: Enroll a provider in a payer plan
    question: How do I enroll a provider in a payer plan?
  - id: ListProviderEnrollments
    intent: List provider enrollments
    question: Which providers are enrolled in a payer plan?
  - id: GetProviderEnrollment
    intent: Get a provider enrollment
    question: What are the details of one provider enrollment?
  - id: PatchProviderEnrollment
    intent: Update a provider enrollment
    question: Can I change the status of an existing provider enrollment?
  - id: DeleteProviderEnrollment
    intent: Delete a provider enrollment
    question: How do I remove a provider from a payer plan?
  phrasing_ops: 5
  slug: verifiable-providerenrollments-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: 'These endpoints let you import a provider’s profile data from different sources (such as a provider’s National Provider Identifier (NPI) record). This allows you to build a more complete picture of a '
  name: Verifiable ProviderProfiles API
  phrasing_intents:
  - id: ListProviderProfileImportSources
    intent: List sources for provider profile imports
    question: Where can I import provider profile data from?
  - id: CreateProviderProfileImport
    intent: Start a provider profile import
    question: How do I import a provider profile from an external source?
  - id: ListProviderProfileImports
    intent: List imported provider profiles
    question: Which provider profiles have been imported so far?
  - id: GetProviderProfileImport
    intent: Get a provider profile import
    question: Has my provider profile import finished?
  - id: GetProviderImportParameters
    intent: Get import parameters for a provider
    question: What parameters does a provider profile import need?
  phrasing_ops: 5
  slug: verifiable-providerprofiles-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and listing providers. A provider must be created and associated with license numbers, NPI numbers or other identifiers that can be used to perform lookups to fetch assoc
  name: Verifiable Providers API
  phrasing_intents:
  - id: CreateProvider
    intent: Add a healthcare provider
    question: How do I add a new doctor to the system?
  - id: ListProviders
    intent: List healthcare providers
    question: Which healthcare providers are in my system?
  - id: GetProvider
    intent: Get a healthcare provider
    question: What are the details of one provider?
  - id: PatchProvider
    intent: Update a healthcare provider
    question: How do I change a provider's name or phone number?
  - id: DeleteProvider
    intent: Delete a healthcare provider
    question: How do I remove a provider and all their associated records?
  - id: GetProviderAggregations
    intent: Count providers by status
    question: How many providers are deactivated versus active?
  - id: ListProviderTypes
    intent: List provider types
    question: What provider types are supported in the system?
  - id: ReportProvider
    intent: Generate a report for a provider
    question: How do I generate a sanctions and exclusions report for a provider?
  phrasing_ops: 12
  slug: verifiable-providers-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: 'Endpoints related to managing and listing providers'' info. Education, insurance, training and CAQH login info can be added to providers. Education, liability insurance, and training can have multiple '
  name: Verifiable ProvidersInfo API
  phrasing_intents:
  - id: GetProviderInfo
    intent: Get a provider's profile information
    question: What is the name and contact info of a provider?
  - id: PutProviderCaqhInfo
    intent: Set a provider's CAQH login
    question: How do I add a CAQH ID to a provider?
  - id: PatchProviderCaqhInfo
    intent: Change a provider's CAQH login
    question: Can I update just the CAQH ID on a provider?
  - id: DeleteProviderCaqhInfo
    intent: Remove a provider's CAQH login
    question: How do I unlink a CAQH ID from a provider?
  - id: GetProviderCaqhInfo
    intent: Get a provider's CAQH login info
    question: How do I get a provider's CAQH username and password?
  - id: PutProviderAliasInfo
    intent: Set a provider's alias
    question: How do I add an alias name for a provider?
  - id: GetProviderAliasInfo
    intent: Get a provider's alias
    question: What alias is a provider known by?
  - id: DeleteProviderAliasInfo
    intent: Remove a provider's alias
    question: How do I delete an alias from a provider?
  phrasing_ops: 70
  slug: verifiable-providersinfo-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The Reports API from Verifiable — 4 operation(s) for reports.
  name: Verifiable Reports API
  phrasing_intents:
  - id: ListSanctionsAndExclusionsReports
    intent: List sanctions and exclusions reports
    question: Which sanctions and exclusions reports exist for my organization?
  - id: ListEnrollmentsReports
    intent: List enrollment reports
    question: What enrollment reports have been created for my organization?
  - id: ListExpirableCredentialsReports
    intent: List expirable credentials reports
    question: Which expirable credentials reports exist for my organization?
  - id: ListRosterReports
    intent: List roster reports
    question: What roster reports have been created for my organization?
  phrasing_ops: 4
  slug: verifiable-reports-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The SsoAdminPortal API from Verifiable — 1 operation(s) for ssoadminportal.
  name: Verifiable SsoAdminPortal API
  phrasing_intents:
  - id: SsoAdminPortal
    intent: Open the SSO admin portal
    question: How do I open the SSO admin portal for single sign-on?
  phrasing_ops: 1
  slug: verifiable-ssoadminportal-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The SsoAuth API from Verifiable — 1 operation(s) for ssoauth.
  name: Verifiable SsoAuth API
  phrasing_intents:
  - id: SsoAuth
    intent: Exchange an OAuth access token for a session token
    question: How do I turn an OAuth access token into a session token for single sign-on?
  phrasing_ops: 1
  slug: verifiable-ssoauth-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints related to managing and listing users.
  name: Verifiable Users API
  phrasing_intents:
  - id: SetCurrentUserPassword
    intent: Change my own password
    question: How do I change the password on my own account?
  phrasing_ops: 1
  slug: verifiable-users-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: Endpoints to allow you to create and manage webhooks that will be called when a special event occurs. On this special event Verifiable will attempt to make an HTTP POST to the URL specified in the web
  name: Verifiable Webhooks API
  phrasing_intents:
  - id: CreateWebhook
    intent: Create a webhook
    question: How do I get notified by webhook when a specific event happens?
  - id: ListWebhooks
    intent: List webhooks
    question: Which webhooks have been created on my organization?
  - id: GetWebhook
    intent: Get a webhook
    question: What URL and event type does a particular webhook use?
  - id: PatchWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: DeleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from being called?
  - id: ListWebhooksLog
    intent: List webhook delivery logs
    question: Did my webhooks actually deliver payloads?
  phrasing_ops: 6
  slug: verifiable-webhooks-api
- baseURL: https://discovery.verifiable.com/api
  baseurl_source: declared
  description: The WorkOsWebhook API from Verifiable — 1 operation(s) for workoswebhook.
  name: Verifiable WorkOsWebhook API
  phrasing_intents:
  - id: WorkOsWebhook
    intent: Verify a WorkOS sign-in webhook
    question: How do I verify the signature on a WorkOS sign-in webhook?
  phrasing_ops: 1
  slug: verifiable-workoswebhook-api
artifact_total: 76
asyncapis:
- description: ''
  name: Verifiable Webhooks
  slug: verifiable-webhooks
collections:
- collection_type: open
  name: Verifiable API Documentation Alerts API
  slug: open-verifiable-alerts-api
- collection_type: open
  name: Verifiable API Documentation Alerts Audit API
  slug: open-verifiable-audit-api
- collection_type: open
  name: Verifiable API Documentation Alerts Authentication API
  slug: open-verifiable-authentication-api
- collection_type: open
  name: Verifiable API Documentation Alerts BoardCertifications API
  slug: open-verifiable-boardcertifications-api
- collection_type: open
  name: Verifiable API Documentation Alerts CognitoFormsWebhook API
  slug: open-verifiable-cognitoformswebhook-api
- collection_type: open
  name: Verifiable API Documentation Alerts CreateOAuthCredentialsClientSecret API
  slug: open-verifiable-createoauthcredentialsclientsecret-api
- collection_type: open
  name: Verifiable API Documentation Alerts CredentialingRequests API
  slug: open-verifiable-credentialingrequests-api
- collection_type: open
  name: Verifiable API Documentation Alerts Datasets API
  slug: open-verifiable-datasets-api
- collection_type: open
  name: Verifiable API Documentation Alerts DEA API
  slug: open-verifiable-dea-api
- collection_type: open
  name: Verifiable API Documentation Alerts Definitions API
  slug: open-verifiable-definitions-api
- collection_type: open
  name: Verifiable API Documentation Alerts DeleteOAuthCredentialsClientSecret API
  slug: open-verifiable-deleteoauthcredentialsclientsecret-api
- collection_type: open
  name: Verifiable API Documentation Alerts Facilities API
  slug: open-verifiable-facilities-api
- collection_type: open
  name: Verifiable API Documentation Alerts FacilitiesInfo API
  slug: open-verifiable-facilitiesinfo-api
- collection_type: open
  name: Verifiable API Documentation Alerts FacilitiesSpecialties API
  slug: open-verifiable-facilitiesspecialties-api
- collection_type: open
  name: Verifiable API Documentation Alerts Files API
  slug: open-verifiable-files-api
- collection_type: open
  name: Verifiable API Documentation Alerts Groups API
  slug: open-verifiable-groups-api
- collection_type: open
  name: Verifiable API Documentation Alerts Integrations API
  slug: open-verifiable-integrations-api
- collection_type: open
  name: Verifiable API Documentation Alerts Licenses API
  slug: open-verifiable-licenses-api
- collection_type: open
  name: Verifiable API Documentation Alerts ListOAuthCredentials API
  slug: open-verifiable-listoauthcredentials-api
- collection_type: open
  name: Verifiable API Documentation Alerts Monitoring API
  slug: open-verifiable-monitoring-api
- collection_type: open
  name: Verifiable API Documentation Alerts Notes API
  slug: open-verifiable-notes-api
- collection_type: open
  name: Verifiable API Documentation Alerts PayerPlans API
  slug: open-verifiable-payerplans-api
- collection_type: open
  name: Verifiable API Documentation Alerts Payers API
  slug: open-verifiable-payers-api
- collection_type: open
  name: Verifiable API Documentation Alerts ProviderEnrollments API
  slug: open-verifiable-providerenrollments-api
- collection_type: open
  name: Verifiable API Documentation Alerts ProviderProfiles API
  slug: open-verifiable-providerprofiles-api
- collection_type: open
  name: Verifiable API Documentation Alerts Providers API
  slug: open-verifiable-providers-api
- collection_type: open
  name: Verifiable API Documentation Alerts ProvidersInfo API
  slug: open-verifiable-providersinfo-api
- collection_type: open
  name: Verifiable API Documentation Alerts Reports API
  slug: open-verifiable-reports-api
- collection_type: open
  name: Verifiable API Documentation Alerts SsoAdminPortal API
  slug: open-verifiable-ssoadminportal-api
- collection_type: open
  name: Verifiable API Documentation Alerts SsoAuth API
  slug: open-verifiable-ssoauth-api
- collection_type: open
  name: Verifiable API Documentation Alerts Users API
  slug: open-verifiable-users-api
- collection_type: open
  name: Verifiable API Documentation Alerts Webhooks API
  slug: open-verifiable-webhooks-api
- collection_type: open
  name: Verifiable API Documentation Alerts WorkOsWebhook API
  slug: open-verifiable-workoswebhook-api
common:
- group: other
  href: https://artifacts.apis.io/verifiable/capabilities/verifiable-capability-edges.yml
  title: Verifiable Business Capability Map
  type: CapabilityMap
  url: capabilities/verifiable-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://verifiable.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.discovery.verifiable.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.discovery.verifiable.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.discovery.verifiable.com/references/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.discovery.verifiable.com/references/api/section/getting-started
- group: company
  title: ''
  type: Blog
  url: https://verifiable.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.verifiable.com
- group: operate
  title: ''
  type: Support
  url: https://verifiable.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifiable.com/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifiable.com/legal/terms-of-use
- group: auth
  title: ''
  type: Compliance
  url: https://verifiable.com/legal/security
- group: auth
  title: ''
  type: Security
  url: https://verifiable.com/legal/security
- group: auth
  href: https://artifacts.apis.io/verifiable/authentication/verifiable-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifiable-authentication.yml
- group: agent
  href: https://artifacts.apis.io/verifiable/agentic-access/verifiable-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifiable-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/verifiable/security/verifiable-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifiable-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/verifiable/security/verifiable-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verifiable-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/verifiable/conventions/verifiable-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verifiable-conventions.yml
- group: design
  href: https://artifacts.apis.io/verifiable/errors/verifiable-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifiable-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifiable/lifecycle/verifiable-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/verifiable-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/verifiable/lifecycle/verifiable-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/verifiable-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/verifiable/changelog/verifiable-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/verifiable-changelog.yml
- group: design
  href: https://artifacts.apis.io/verifiable/conformance/verifiable-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifiable-conformance.yml
- group: design
  href: https://artifacts.apis.io/verifiable/data-model/verifiable-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verifiable-data-model.yml
- group: start
  href: https://artifacts.apis.io/verifiable/sandbox/verifiable-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/verifiable-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/verifiable/mcp/verifiable-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/verifiable-mcp.yml
- group: design
  href: https://artifacts.apis.io/verifiable/asyncapi/verifiable-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/verifiable-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/verifiable/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/verifiable/llms/verifiable-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifiable-llms.txt
- group: agent
  href: https://artifacts.apis.io/verifiable/well-known/verifiable-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifiable-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifiable/overlays/verifiable-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/verifiable-openapi-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/verifiable/terms/verifiable-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/verifiable-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/verifiable/privacy/verifiable-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/verifiable-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/verifiable/compliance/verifiable-compliance.yml
  title: ''
  type: Attestations
  url: compliance/verifiable-compliance.yml
- group: other
  href: https://artifacts.apis.io/verifiable/eligibility/verifiable-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/verifiable-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/verifiable/ai-preferences/verifiable-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/verifiable-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/verifiable/data-license/verifiable-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/verifiable-data-license.yml
created: '2026-07-17'
description: Verifiable is an API-first provider network management and credentialing platform for healthcare. Its RESTful API lets health plans, credentialing vendors, and digital health companies programmatically manage provider and facility records, run real-time primary-source verifications of licenses and credentials, continuously monitor providers for sanctions and exclusions, scan reference datasets, manage payers, payer plans, groups, and provider enrollments, drive credentialing requests, and receive events via webhooks. The platform is built API-first (Verifiable builds its own product on the same API) and is used as underlying credentialing infrastructure across healthcare. Backed by Craft Ventures.
image: https://cdn.prod.website-files.com/5f274600ac3de0cf25b08be9/699f3ecc7486361f3611e7f8_Homepage.jpg
layout: provider
modified: '2026-07-21'
name: Verifiable
nav: Providers
network: true
overview: 'Verifiable publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Alerts API, Audit API, Authentication API, and 30 more. Tagged areas include Company, Health, Healthcare, Credentialing, and Provider Data.


  The Verifiable catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Verifiable''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 30 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Verifiable API Rules
  rule_count: 62
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 18
  slug: verifiable-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.04
      facet: regulatory
      mean: 12.1
      score: 32.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.11
  coverage:
    artifact_dirs: 34
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 64.9
    developer_ergonomics: 64.5
    discoverability: 71.7
    operational_transparency: 52.4
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/verifiable/verifiable-2026-08-17T082730.png
security:
- kind: authentication
  name: Verifiable Authentication
  slug: verifiable-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Verifiable Domain Security
  slug: verifiable-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verifiable Vulnerability Disclosure
  slug: verifiable-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 4
skills:
- name: Credential a healthcare provider
  slug: verifiable-credential-a-provider
  url: https://artifacts.apis.io/verifiable/skills/verifiable-credential-a-provider.md
- name: Register and manage event webhooks
  slug: verifiable-manage-webhooks
  url: https://artifacts.apis.io/verifiable/skills/verifiable-manage-webhooks.md
- name: Continuously monitor a provider for sanctions and exclusions
  slug: verifiable-monitor-sanctions-and-exclusions
  url: https://artifacts.apis.io/verifiable/skills/verifiable-monitor-sanctions-and-exclusions.md
- name: Scan datasets for provider/facility matches
  slug: verifiable-scan-datasets
  url: https://artifacts.apis.io/verifiable/skills/verifiable-scan-datasets.md
slug: verifiable
tags:
- Company
- Health
- Healthcare
- Credentialing
- Provider Data
- Primary Source Verification
- Compliance
- Monitoring
website: https://verifiable.com
---
