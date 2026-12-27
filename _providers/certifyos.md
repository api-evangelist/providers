---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 350
  human_in_the_loop: 18
  name: Certifyos Agentic Access
  operation_count: 520
  slug: certifyos-agentic-access
  summary_line: 520 operations · 350 acting · 18 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Address standardization and validation preview (CP-28784)
  name: Certifyos Address Standardization API
  phrasing_intents:
  - id: standardizeAddress
    intent: Standardize and validate a postal address
    question: How do I check whether a customer's address is valid before saving it?
  phrasing_ops: 1
  slug: certifyos-addressstandardization-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Authentication endpoints
  name: Certifyos Auth API
  phrasing_intents:
  - id: clientCredentials
    intent: Get an access token for a service account
    question: How do I get an access token for a background job that acts on its own, without a user?
  - id: authenticateUser
    intent: Log in a human user with email and password
    question: How does a human user sign in with their email and password?
  phrasing_ops: 2
  slug: certifyos-auth-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing contracts entities
  name: Certifyos Contracts API
  phrasing_intents:
  - id: contractsFindMany
    intent: List contracts
    question: Which contracts does my tenant have?
  - id: contractsCreate
    intent: Create a contract
    question: How do I register a new contract for my tenant?
  - id: contractsReplace
    intent: Fully replace a contract's data
    question: How do I overwrite all the data on an existing contract?
  - id: contractsFindById
    intent: Get a contract by ID
    question: What are the details of one contract?
  - id: contractsDelete
    intent: Permanently delete a contract
    question: How do I permanently remove a contract?
  phrasing_ops: 5
  slug: certifyos-contracts-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Credentialing Outreach Resource API from Certifyos — 5 operation(s) for credentialing outreach resource.
  name: Certifyos Credentialing Outreach Resource API
  phrasing_intents:
  - id: sendCredentialingOutreach
    intent: Email a practitioner credentialing outreach
    question: How do I email a credentialing request to a practitioner?
  - id: downloadEmailAttachment
    intent: Download an email attachment from a credentialing outreach
    question: How do I download an attachment from a credentialing outreach email?
  - id: listBundlableWorkflows
    intent: Find workflows for bundling credentialing outreach
    question: Which credentialing workflows can I bundle into one outreach email?
  - id: listCredentialingOutreaches
    intent: List credentialing outreach emails for a practitioner
    question: What credentialing outreach emails have been sent for a practitioner?
  - id: getCredentialingOutreach
    intent: Check lightweight status of a credentialing outreach
    question: Has a credentialing outreach email been sent yet?
  - id: getCredentialingOutreachDetail
    intent: Get full credentialing outreach history
    question: Can I see the full email thread and replies of a credentialing outreach?
  phrasing_ops: 6
  slug: certifyos-credentialing-outreach-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing credentialing workflows
  name: Certifyos Credentialing Workflow API
  phrasing_intents:
  - id: getCredentialingWorkflows
    intent: List credentialing workflows
    question: Which credentialing workflows exist for a practitioner?
  - id: createCredentialingWorkflow
    intent: Start credentialing for one practitioner
    question: How do I kick off credentialing for a single practitioner?
  - id: createBulkAssignment
    intent: Assign workflows to users in bulk
    question: How do I assign many credentialing workflows to staff users at once?
  - id: createBulkCredentialingWorkflows
    intent: Create workflows for many practitioners (v1)
    question: How do I create credentialing workflows for a whole list of practitioners in one call?
  - id: bulkDeleteCredentialingWorkflows
    intent: Delete credentialing workflows in bulk
    question: How do I delete many credentialing workflows at once?
  - id: cloudCreateCredentialingWorkflow
    intent: Create one workflow from a bulk job callback
    question: What is the internal Cloud Tasks callback that creates a single workflow inside a v2 bulk job?
  - id: dataPipelineCallback
    intent: Sync data pipeline results to workflows
    question: How do I mark a credentialing workflow's data pipeline as complete?
  - id: dmfCheck
    intent: Check a practitioner against the Death Master File
    question: How do I verify a practitioner is still alive using the Death Master File?
  phrasing_ops: 62
  slug: certifyos-credentialingworkflow-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Dal Reactive Test Resource API from Certifyos — 1 operation(s) for dal reactive test resource.
  name: Certifyos Dal Reactive Test Resource API
  phrasing_intents:
  - id: getHealthStatus
    intent: Probe reactive DAL connectivity
    question: Can I check that the reactive data access layer is reachable?
  phrasing_ops: 1
  slug: certifyos-dal-reactive-test-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for directory operations
  name: Certifyos Directory API
  phrasing_intents:
  - id: listExportJobs
    intent: List directory export jobs
    question: Which asynchronous exports of practitioners, facilities or groups have been run for the Activity Center?
  - id: listExportInitiators
    intent: List who started directory exports
    question: Who has triggered directory exports in the Activity Center?
  - id: getExportJobDetail
    intent: Get a directory export job's detail
    question: What are the full details of one directory export job?
  - id: cancelExportJob
    intent: Cancel a directory export job
    question: Can I stop an in-progress directory export?
  - id: startDirectoryJob
    intent: Start a directory export
    question: How do I export practitioners or facilities for the Activity Center?
  - id: getDirectoryJobStatus
    intent: Check a directory export job's status
    question: Has my directory export finished yet?
  phrasing_ops: 6
  slug: certifyos-directory-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Operations for managing egress template configurations
  name: Certifyos Egress Template API
  phrasing_intents:
  - id: listEgressTemplates
    intent: List egress templates for a tenant
    question: Which export templates are available for my tenant?
  - id: createEgressTemplate
    intent: Create an egress template from a CSV
    question: How do I upload a column-mapping CSV to create a new export template?
  - id: listTemplateCreators
    intent: List users who created egress templates
    question: Who has created egress templates in my tenant?
  - id: listEgressTemplateFields
    intent: List egress template attributes
    question: What attributes can I include in an egress template?
  - id: suggestEgressColumnMappings
    intent: Suggest column mappings from uploaded column names
    question: Can the builder suggest which attributes match the column names in my file?
  - id: listEgressTemplateTransformations
    intent: List data transformations for egress columns
    question: What data transformations can I apply to egress template columns?
  - id: updateEgressTemplate
    intent: Update an existing egress template
    question: How do I replace the column-mapping CSV on a template I already created?
  - id: getEgressTemplate
    intent: Fetch an egress template by ID
    question: How do I see the full configuration of an egress template?
  phrasing_ops: 11
  slug: certifyos-egresstemplate-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Manage event email notification settings
  name: Certifyos Event Email Settings API
  phrasing_intents:
  - id: getAllEventEmailSettings
    intent: Get an organization's full event email settings
    question: What event email settings are configured across practitioner, facility and global contexts?
  - id: updateEventEmailCcEmail
    intent: Set the CC email for practitioner or facility emails
    question: How do I add a CC address to practitioner event emails?
  - id: updateEventEmailLogoSettings
    intent: Set logo URL and width for event emails
    question: How do I change both the logo URL and width in one call?
  - id: updateEventEmailLogoUrl
    intent: Set the logo URL for practitioner or facility emails
    question: How do I set the logo image URL on practitioner event emails?
  - id: updateMmoOutcomeFilter
    intent: Set which MMO outcomes trigger event emails
    question: How do I make event emails trigger only on positive managed medical outcomes?
  - id: updateEventEmailRecipientPreferences
    intent: Set who receives practitioner or facility event emails
    question: How do I stop credentialing office managers from receiving practitioner event emails?
  - id: updateEventEmailSettings
    intent: Save event email settings for one context and mode
    question: How do I replace the event email settings for one context and mode?
  - id: getEventEmailSettings
    intent: Get event email settings for one context and mode
    question: What subject and body template does a practitioner credentialing email use?
  phrasing_ops: 10
  slug: certifyos-event-email-settings-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing facility entities
  name: Certifyos Facility API
  phrasing_intents:
  - id: facilityUpsert
    intent: Create a facility record
    question: How do I add a new pharmacy facility with an NCPDP ID?
  - id: facilityFindMany
    intent: Search or list facilities
    question: How do I find facilities by NPI, TIN or roster?
  - id: bulkCreateFacilitySupportingDocuments
    intent: Upload supporting documents to facilities
    question: Can I upload the same file to many facilities at once?
  - id: updateTenantFacilitySpecialty
    intent: Correct a facility's direct specialty
    question: How do I fix a facility's direct specialty association without triggering credentialing?
  - id: correctTenantGroupFacilityLocationSpecialty
    intent: Correct a facility-location specialty
    question: How do I fix the specialty on a single facility-location record?
  - id: correctTenantGroupFacilityNetworkSpecialty
    intent: Correct a facility-network specialty
    question: How do I fix the specialty on a facility's network participation?
  - id: correctTenantGroupFacilitySpecialty
    intent: Correct a facility's group-level specialty
    question: How do I fix a facility's group-level specialty and have it cascade to locations and networks?
  - id: terminateFacilitiesGlobal
    intent: Terminate facilities globally
    question: How do I terminate several facilities at once?
  phrasing_ops: 32
  slug: certifyos-facility-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Facility Credentialing Outreach Resource API from Certifyos — 4 operation(s) for facility credentialing outreach resource.
  name: Certifyos Facility Credentialing Outreach Resource API
  phrasing_intents:
  - id: sendFacilityCredentialingOutreach
    intent: Send a credentialing outreach email to a facility
    question: How do I email a facility to start credentialing outreach?
  - id: downloadFacilityOutreachEmailAttachment
    intent: Download an attachment from a facility outreach email
    question: How do I download an attachment that came in a facility credentialing email?
  - id: listBundlableFacilityWorkflows
    intent: Find facility workflows eligible for bundled outreach
    question: Which facility workflows share the same NPI and credentialing cycle as mine?
  - id: listFacilityCredentialingOutreaches
    intent: List credentialing outreach emails for a facility workflow
    question: What credentialing outreach emails have been sent for a facility workflow?
  - id: getFacilityCredentialingOutreachDetail
    intent: Get the full email thread of a facility outreach
    question: What did the facility actually receive in a credentialing outreach email?
  phrasing_ops: 5
  slug: certifyos-facility-credentialing-outreach-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing notes in facility credentialing workflows
  name: Certifyos Facility Note API
  phrasing_intents:
  - id: getFacilityNotes
    intent: List notes on a facility credentialing workflow
    question: What comments have been added to a facility credentialing workflow?
  - id: createFacilityNote
    intent: Add a note to a facility credentialing workflow
    question: How do I add a comment to a facility credentialing workflow?
  - id: updateFacilityNote
    intent: Edit the message on a facility workflow note
    question: How do I correct the text of a note on a facility workflow?
  - id: getFacilityNoteById
    intent: Fetch one note on a facility workflow
    question: How do I read a single note on a facility credentialing workflow?
  - id: deleteFacilityNote
    intent: Remove a note from a facility credentialing workflow
    question: How do I remove an outdated comment from a facility workflow?
  phrasing_ops: 5
  slug: certifyos-facility-note-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing facility credentialing workflows
  name: Certifyos Facility Credentialing Workflow API
  phrasing_intents:
  - id: getFacilityCredentialingWorkflows
    intent: List facility credentialing workflows
    question: Which credentialing workflows exist for my facilities?
  - id: createFacilityCredentialingWorkflow
    intent: Onboard a facility into credentialing
    question: How do I start credentialing for a new facility?
  - id: createBulkFacilityAssignment
    intent: Assign or unassign facility credentialing workflows
    question: How do I reassign many credentialing workflows to users at once?
  - id: createBulkFacilityCredentialingWorkflows
    intent: Create credentialing workflows for many facilities (v1)
    question: Can I create credentialing workflows for multiple facilities in one call?
  - id: bulkDeleteFacilityCredentialingWorkflows
    intent: Delete facility credentialing workflows
    question: How do I delete several credentialing workflows at once?
  - id: cloudCreateFacilityCredentialingWorkflow
    intent: Create a facility workflow (internal v2 task)
    question: Is there an internal task that creates a facility credentialing workflow for a bulk request item?
  - id: replayFacilityWebhooks
    intent: Replay missed credentialing webhooks
    question: How do I resend credentialing webhooks that a system missed?
  - id: bulkFacilityStatusChange
    intent: Advance many facility workflows to a status
    question: How do I move a batch of credentialing workflows to a new stage?
  phrasing_ops: 45
  slug: certifyos-facilitycredentialingworkflow-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The File Storage Resource API from Certifyos — 3 operation(s) for file storage resource.
  name: Certifyos File Storage Resource API
  phrasing_intents:
  - id: downloadFile
    intent: Download a CSV file from storage
    question: How do I download a CSV file from the imports bucket as a raw attachment?
  - id: readFile
    intent: Parse a CSV file into JSON
    question: Can I read a CSV file from storage and get its column headers and rows as JSON?
  - id: uploadFile
    intent: Upload a CSV file to the imports prefix
    question: How do I upload a CSV file so it can be read later?
  phrasing_ops: 3
  slug: certifyos-file-storage-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing flag entities
  name: Certifyos Flag API
  phrasing_intents:
  - id: getAllFlags
    intent: List all flags across record types
    question: How do I see every flag across all tabs in one list?
  - id: bulkUpdateFlagStatus
    intent: Move many flags to a status in one call
    question: Can I close or reopen a batch of flags in a single request?
  - id: addStateToCredential
    intent: Add states to a practitioner's credential
    question: How do I add a state to a practitioner's credential from a New License Found flag?
  - id: getFlagDetails
    intent: Get a flag with its audit history
    question: What is the full history of a flag, newest first?
  - id: regenerateNpdbPdf
    intent: Regenerate a flag's NPDB PDF
    question: How do I fix a failed NPDB PDF render for a flag?
  - id: updateFlagStatus
    intent: Move one flag to a status
    question: How do I close a single flag?
  - id: getFlagsByRecordType
    intent: List flags for one record type
    question: How do I see only the state license flags?
  phrasing_ops: 7
  slug: certifyos-flag-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for calculating and managing flags for monitoring workflows
  name: Certifyos Flag Calculator API
  phrasing_intents:
  - id: calculateFlags
    intent: Calculate flags for a monitoring workflow
    question: How do I trigger on-demand flag calculation for a monitoring workflow?
  phrasing_ops: 1
  slug: certifyos-flagcalculator-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing form submissions
  name: Certifyos Form Submissions API
  phrasing_intents:
  - id: createFormSubmission
    intent: Submit a form and create a practitioner
    question: How do I submit a form and create a practitioner at the same time?
  - id: getFormSubmission
    intent: Get a form submission
    question: How do I look up a form submission by its ID?
  - id: createMultiTenantFormSubmission
    intent: Submit a form across many tenants
    question: Can I submit one form and fan out practitioner crosswalks to several tenants at once?
  phrasing_ops: 3
  slug: certifyos-form-submissions-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing group entities
  name: Certifyos Group API
  phrasing_intents:
  - id: groupFindMany
    intent: List groups matching filters
    question: Which groups belong to a particular healthcare organization?
  - id: groupCreate
    intent: Create a group
    question: How do I add a new group to a healthcare organization?
  - id: updateGroupLocationNetworkDates
    intent: Set the same effective date on all a location's networks
    question: How do I set the same effective date on every network a location belongs to?
  - id: associateGroupLocationNetworks
    intent: Add a location to networks
    question: How do I put a group location into a network?
  - id: terminateGroupLocationFromNetwork
    intent: Remove a location from networks
    question: How do I take a group location out of a network?
  - id: updateGroupLocationNetworkEffectiveDate
    intent: Change one network participation date for a location
    question: How do I change the effective date of a single network for a location?
  - id: updateGroupLocationNetworkNpiParDate
    intent: Set a location's billing NPI and participation date
    question: How do I record the billing NPI and participation date for a location on a network?
  - id: terminateGroupLocation
    intent: Terminate a group location
    question: How do I end a group location's participation in a group?
  phrasing_ops: 24
  slug: certifyos-group-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing locations.
  name: Certifyos Locations API
  phrasing_intents:
  - id: locationFindMany
    intent: List a tenant's locations
    question: What locations does my tenant have?
  - id: locationCreate
    intent: Create a location for a tenant
    question: How do I add a new location for a tenant?
  - id: locationSearch
    intent: Search a tenant's locations by name
    question: How do I find a location by its name?
  - id: locationBatchRebase
    intent: Update a location and its sub-entities in one call
    question: Can I change a location's address, network and specialties in one update?
  - id: locationUpdate
    intent: Update an existing location by ID
    question: How do I update a location's core fields when I know its crosswalkId?
  - id: locationGet
    intent: Get a single location by ID
    question: What are the full details of one location?
  phrasing_ops: 6
  slug: certifyos-locations-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing monitoring workflows
  name: Certifyos Monitoring Workflow API
  phrasing_intents:
  - id: getMonitoringWorkflows
    intent: List monitoring workflows
    question: Which monitoring workflows are open for review in my tenant?
  - id: bulkAssignMonitoringWorkflows
    intent: Assign workflows to users in bulk
    question: How do I assign many monitoring workflows to a team at once?
  - id: bulkUpdateMonitoringWorkflowStatus
    intent: Bulk update monitoring workflow statuses
    question: Can I move a batch of monitoring workflows to IN_PROGRESS at once?
  - id: bulkUnassignMonitoringWorkflows
    intent: Unassign workflows from users in bulk
    question: How do I remove a team's assignment from many monitoring workflows at once?
  - id: getMonitoringWorkflow
    intent: Get one monitoring workflow
    question: What is the current status of a specific monitoring workflow?
  - id: assignMonitoringWorkflow
    intent: Assign a monitoring workflow to a user
    question: How do I assign a monitoring workflow to a specific reviewer?
  - id: unassignMonitoringWorkflow
    intent: Unassign a monitoring workflow
    question: How do I take a monitoring workflow off a reviewer's plate?
  - id: uploadMonitoringWorkflowAttachment
    intent: Attach a file to a workflow record
    question: How do I upload an evidence file to a DEA or license row in a monitoring workflow?
  phrasing_ops: 19
  slug: certifyos-monitoringworkflow-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing network entities
  name: Certifyos Network API
  phrasing_intents:
  - id: getNetworks
    intent: List a tenant's networks
    question: Which networks exist for my tenant?
  - id: createNetwork
    intent: Create a network
    question: How do I create a new network for my tenant?
  - id: updatePractitionerEffectiveDateInGroupForNetwork
    intent: Set a practitioner's network enrollment start date
    question: How do I set when a practitioner started in a network group?
  - id: updateNetwork
    intent: Update an existing network
    question: How do I rename an existing network?
  - id: findNetworkById
    intent: Retrieve a network by ID
    question: What are the details of one network?
  - id: deleteNetwork
    intent: Delete a network
    question: How do I permanently remove a network?
  - id: updatePractitionerSpecialtyDatesInGroupForNetwork
    intent: Update a practitioner's specialty dates in a network group
    question: How do I change when a practitioner started or stopped in a specialty for a network group?
  phrasing_ops: 7
  slug: certifyos-network-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing notes in credentialing workflows
  name: Certifyos Note API
  phrasing_intents:
  - id: getNotes
    intent: List notes on a credentialing workflow
    question: What annotations have been added to a practitioner credentialing workflow?
  - id: createNote
    intent: Add a note to a credentialing workflow
    question: How do I record a comment on a practitioner credentialing workflow?
  - id: updateNote
    intent: Edit the message on a workflow note
    question: Can I correct a typo in a note already on a credentialing workflow?
  - id: getNoteById
    intent: Fetch one note on a credentialing workflow
    question: Can I fetch a single annotation from a credentialing workflow by its ID?
  - id: deleteNote
    intent: Remove a note from a credentialing workflow
    question: How do I delete an annotation from a credentialing workflow?
  phrasing_ops: 5
  slug: certifyos-note-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: NPI validation operations
  name: Certifyos Npi Validation API
  phrasing_intents:
  - id: validateNpi
    intent: Validate an NPI number
    question: Is this National Provider Identifier valid?
  phrasing_ops: 1
  slug: certifyos-npivalidation-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Organization Outreach Settings Resource API from Certifyos — 4 operation(s) for organization outreach settings resource.
  name: Certifyos Organization Outreach Settings Resource API
  phrasing_intents:
  - id: getAllOutreachSettings
    intent: List an organization's outreach settings
    question: What outreach settings are configured for each credentialing type in my organization?
  - id: updateOutreachCcEmailAddresses
    intent: Set the organization's global outreach CC addresses
    question: How do I change the global CC list on outreach emails for my organization?
  - id: getOutreachCcEmailAddresses
    intent: Get the organization's global outreach CC addresses
    question: Which email addresses get CC'd on every outreach email across the organization?
  - id: updateProviderPortalSettings
    intent: Enable or disable the provider portal
    question: How do I turn the provider portal on or off for my organization?
  - id: getProviderPortalSettings
    intent: Get the organization's provider portal settings
    question: Is the provider outreach portal enabled for my organization?
  - id: updateStateSpecificPlanSettings
    intent: Set the organization's state-specific plan settings
    question: How do I map states to specific plans in outreach emails?
  - id: getStateSpecificPlanSettings
    intent: Get the organization's state-specific plan settings
    question: Which states get a state-specific plan in outreach emails?
  - id: updateOutreachSettingsByType
    intent: Update email outreach settings for a credentialing type
    question: How do I change the email template used for practitioner credentialing outreach?
  phrasing_ops: 12
  slug: certifyos-organization-outreach-settings-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: This resource represents a payer in the healthcare system. A payer refers to an entity that finances or reimburses the cost of health services. Use it to get, create, and update payers.
  name: Certifyos Payers API
  phrasing_intents:
  - id: getPayers
    intent: Browse the shared payer catalog
    question: Which payers exist in the shared payer catalog?
  - id: createPayer
    intent: Create a payer record
    question: How do I add a new payer to the shared catalog?
  - id: updatePayer
    intent: Replace a payer's full record
    question: How do I overwrite a payer's record completely?
  - id: getPayerById
    intent: Fetch a payer by ID
    question: What details are stored for a specific payer?
  phrasing_ops: 4
  slug: certifyos-payers-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing permissions
  name: Certifyos Permission API
  phrasing_intents:
  - id: getAllPermissions
    intent: List a tenant's permission catalog
    question: What permissions exist in my tenant's catalog?
  - id: createPermission
    intent: Create a permission definition
    question: How do I add a new permission to my tenant's catalog?
  - id: updatePermission
    intent: Fully replace a permission's fields
    question: How do I change the resource or action of an existing permission?
  - id: getPermissionById
    intent: Retrieve a permission by ID
    question: What resource and action does a specific permission cover?
  - id: deletePermission
    intent: Delete a permission definition
    question: How do I retire a resource and action pair no one uses anymore?
  phrasing_ops: 5
  slug: certifyos-permission-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing plan entities
  name: Certifyos Plan API
  phrasing_intents:
  - id: getPlans
    intent: List a tenant's plans
    question: What plans does my tenant have?
  - id: createPlan
    intent: Create a plan for a tenant
    question: How do I create a new subscription plan for a tenant?
  - id: updatePlan
    intent: Replace an existing plan
    question: How do I fully replace an existing plan record by its ID?
  phrasing_ops: 3
  slug: certifyos-plan-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing practitioner information and associations.
  name: Certifyos Practitioner API
  phrasing_intents:
  - id: practitionerFindMany
    intent: Search practitioners by name, NPI, CAQH ID or role
    question: How do I find a provider by NPI across my tenant?
  - id: practitionerCreate
    intent: Create a new practitioner record
    question: How do I add a new provider to my tenant?
  - id: updateGroupPractitionerLocationNetworkSpecialtyEffectiveDate
    intent: Correct a group-location-network specialty effective date
    question: How do I fix the start date on a specialty at the group-location-network level?
  - id: correctGroupPractitionerLocationNetworkSpecialty
    intent: Correct a group-location-network specialty
    question: How do I fix a wrong specialty on a group-location-network specialty record?
  - id: updateGroupPractitionerLocationSpecialtyEffectiveDate
    intent: Fix the start date of a group-location specialty
    question: How do I fix the start date of a practitioner's specialty at a specific location?
  - id: correctGroupPractitionerLocationSpecialty
    intent: Correct a group-location specialty
    question: How do I fix a wrong specialty on a group-location specialty record?
  - id: updateGroupPractitionerNetworkParticipationSpecialtyEffectiveDate
    intent: Fix the start date of a network-participation specialty
    question: How do I change the effective date of a practitioner's specialty as a network-participating provider?
  - id: updateGroupPractitionerSpecialtyEffectiveDate
    intent: Correct a group-level practitioner specialty effective date
    question: How do I fix the start date on a practitioner's group-level specialty?
  phrasing_ops: 63
  slug: certifyos-practitioner-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing roles.
  name: Certifyos Role API
  phrasing_intents:
  - id: getAllRoles
    intent: List all roles in a tenant
    question: What roles exist in my tenant?
  - id: createRole
    intent: Create a role
    question: How do I define a new role for a tenant?
  - id: updateRole
    intent: Replace a role's name and description
    question: How do I rename a role or change its description?
  - id: getRoleById
    intent: Get a role by ID
    question: What name and description does a particular role have?
  - id: deleteRole
    intent: Delete a role
    question: How do I permanently remove a role?
  - id: getRolePermissions
    intent: List the permissions assigned to a role
    question: Which permissions does a given role currently grant?
  - id: addRolePermissions
    intent: Add permissions to a role
    question: How do I give a role more permissions without removing the ones it already has?
  - id: bulkUpdateRolePermissions
    intent: Add and remove role permissions in one call
    question: Can I add some permissions to a role and remove others in a single request?
  phrasing_ops: 8
  slug: certifyos-role-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing roster file uploads and processing
  name: Certifyos Roster API
  phrasing_intents:
  - id: getAllRosters
    intent: List roster import jobs
    question: Which roster import jobs have been submitted for my tenant?
  - id: createRoster
    intent: Submit a roster file for import
    question: How do I start a new roster import with a CSV file?
  - id: republishRosterEvent
    intent: Re-trigger validation or ingestion for a roster job
    question: How do I get a stalled roster moving again after its processing event was lost?
  - id: getRosterById
    intent: Get a roster job and its file download link
    question: Where can I download the file that was uploaded for a roster?
  - id: getRosterAttempts
    intent: List a roster's upload attempts
    question: How many times has a roster been uploaded and corrected?
  - id: getRosterEffectiveSchema
    intent: Get the validation schema for a roster
    question: What fields and constraints does a roster need to pass validation?
  - id: downloadRosterRecordsCsv
    intent: Download failed roster records as CSV
    question: How do I get a CSV of the records that failed a roster import?
  - id: approveRejectRosterImport
    intent: Approve or reject a roster import
    question: How do I approve a roster so its rows get ingested?
  phrasing_ops: 9
  slug: certifyos-roster-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for roster upload file column mappings
  name: Certifyos Roster upload API
  phrasing_intents:
  - id: getSystemFieldsGroupingMetadata
    intent: Get system field grouping rules for roster upload
    question: How do I know whether a roster column needs an entity group or separator?
  - id: getMappingsForTheUploadInAGivenTemplate
    intent: Match roster file headers to a template
    question: Which columns in my roster file map to known fields?
  - id: createTemplateFromMappings
    intent: Save roster column mappings as a template
    question: How do I save the column mappings I confirmed for a roster upload?
  phrasing_ops: 3
  slug: certifyos-roster-upload-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing individual roster record entries
  name: Certifyos Roster Record API
  phrasing_intents:
  - id: getAllRosterRecords
    intent: List roster records with bounded pagination
    question: How do I page through roster records with an upper bound on the range?
  - id: findManyRosterRecord
    intent: List roster records forward-only
    question: How do I walk forward through roster records without an upper bound?
  - id: getRosterRows
    intent: Stream a roster's data rows
    question: How do I stream through all rows of a large roster without knowing the total?
  - id: saveRosterRowsDraft
    intent: Save corrections to failed roster rows
    question: How do I save edits to roster rows that failed validation?
  - id: getRosterRowsPaged
    intent: List roster rows with totals
    question: How do I get the total number of roster rows for a page selector?
  - id: revalidateRosterDraftRows
    intent: Re-run validation on a roster
    question: How do I re-run validation on a roster after I saved corrections?
  - id: triggerSmartFix
    intent: Get AI suggestions for failed roster rows
    question: Can AI suggest fixes for roster rows that failed validation?
  phrasing_ops: 7
  slug: certifyos-rosterrecord-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Send Grid Webhook Resource API from Certifyos — 2 operation(s) for send grid webhook resource.
  name: Certifyos Send Grid Webhook Resource API
  phrasing_intents:
  - id: handleSendGridEmailStatus
    intent: Record SendGrid email delivery events
    question: How do I track which outreach emails were delivered, bounced or opened?
  - id: parseSendgridIncomingEmail
    intent: Record inbound replies to outreach emails
    question: How do I capture replies practitioners send to outreach emails?
  phrasing_ops: 2
  slug: certifyos-send-grid-webhook-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing medical specialties.
  name: Certifyos Specialty API
  phrasing_intents:
  - id: getSpecialties
    intent: List the tenant's medical specialties
    question: Which medical specialties are available to my tenant?
  - id: createSpecialty
    intent: Add a medical specialty to the tenant
    question: How do I add a new specialty to my tenant's catalog?
  - id: createNuccSpecialty
    intent: Add a NUCC taxonomy specialty
    question: How do I add a NUCC taxonomy specialty to my tenant?
  - id: getNuccSpecialtyByTaxonomyCode
    intent: Look up a NUCC specialty by code
    question: Which NUCC specialty record matches a given taxonomy code?
  - id: updateSpecialty
    intent: Replace a specialty record
    question: How do I fully replace an existing specialty record?
  - id: getSpecialty
    intent: Fetch a specialty by ID
    question: How do I read one specialty record when I have its ID?
  - id: deleteSpecialty
    intent: Delete a specialty permanently
    question: How do I permanently remove a specialty from the tenant?
  phrasing_ops: 7
  slug: certifyos-specialty-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Cloud storage operations and file access management
  name: Certifyos Storage API
  phrasing_intents:
  - id: downloadFileFromGCS
    intent: Stream a file from Google Cloud Storage
    question: How do I stream a file from GCS directly into my app?
  - id: generatePresignedUrl
    intent: Get a time-limited URL to read a GCS file
    question: How do I share a GCS file with someone who can't authenticate against my API?
  phrasing_ops: 2
  slug: certifyos-storage-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing roster templates and configurations
  name: Certifyos Template API
  phrasing_intents:
  - id: processTemplate
    intent: Start a two-step roster template upload
    question: How do I upload a roster file and get field mapping suggestions before approving?
  - id: getTemplates
    intent: List roster templates
    question: Which roster templates does my tenant have?
  - id: listRosterTemplateCreators
    intent: List roster template creators for the filter
    question: Who has created roster templates in my tenant?
  - id: getTemplateFields
    intent: List mappable fields for a roster type
    question: Which system fields can I map to when building a roster template?
  - id: createTemplateFromScratch
    intent: Create a roster template from scratch
    question: How do I build a roster template column by column without uploading a file?
  - id: getScratchRequiredFieldPolicy
    intent: Get required fields for a scratch template
    question: Which fields are mandatory when building a roster template from scratch?
  - id: suggestColumnMappings
    intent: Suggest column-to-field mappings for a file
    question: Can I get ranked field suggestions for each column of a roster file before creating a template?
  - id: processSingleStepTemplate
    intent: Upload and approve a roster template in one call
    question: Is there a way to upload a roster file and have it fully approved without any review step?
  phrasing_ops: 16
  slug: certifyos-template-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing tenant configurations.
  name: Certifyos Tenant Configuration API
  phrasing_intents:
  - id: getAllTenantConfigurations
    intent: List all tenant configuration entries
    question: What configuration entries are stored for my tenant?
  - id: updateTenantConfigurationByType
    intent: Set a tenant's time zone configuration
    question: How do I set the time zone for my tenant in Certify?
  - id: getTenantConfigurationByTypeId
    intent: Get a tenant's configuration for one type
    question: What timezone is set for my tenant?
  phrasing_ops: 3
  slug: certifyos-tenant-configuration-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing tenant-specific specialties.
  name: Certifyos Tenant Specialty API
  phrasing_intents:
  - id: getTenantSpecialties
    intent: List specialties configured for the tenant
    question: Which specialties has my tenant configured?
  - id: createTenantSpecialty
    intent: Add a global specialty to the tenant
    question: How do I add a specialty to my tenant's credentialing workflows?
  - id: getTenantSpecialtiesByClassification
    intent: List tenant specialties in a classification category
    question: Which specialties in a given classification category does my tenant have?
  - id: updateTenantSpecialty
    intent: Replace a tenant specialty's data
    question: How do I change the display name of a specialty my tenant already uses?
  - id: getTenantSpecialty
    intent: Fetch one tenant specialty
    question: What display name and description does a specific tenant specialty have?
  - id: deleteTenantSpecialty
    intent: Remove a specialty from the tenant
    question: How do I remove a specialty from my tenant's configuration?
  phrasing_ops: 6
  slug: certifyos-tenant-specialty-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing UDF schemas.
  name: Certifyos UDF Schema API
  phrasing_intents:
  - id: udfSchemaFindLatestByEntityType
    intent: Get the UDF schema for an entity type
    question: What custom fields can I attach to practitioners?
  phrasing_ops: 1
  slug: certifyos-udf-schema-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Endpoints for managing users.
  name: Certifyos User API
  phrasing_intents:
  - id: getAllUsers
    intent: List all users in the tenant
    question: Who are all the users in my tenant?
  - id: createUser
    intent: Create a user in Auth0 and DAL
    question: How do I create a new user in both Auth0 and DAL?
  - id: getAnalysts
    intent: List analyst users
    question: Which users are analysts in my tenant?
  - id: getFacilityAnalysts
    intent: List facility analyst users
    question: Who are the facility analysts in my tenant?
  - id: inviteUser
    intent: Invite a user to the organization
    question: How do I invite a new person to join my organization?
  - id: getCurrentUser
    intent: Get my own user profile
    question: What are my own user profile details?
  - id: getCurrentUserPermissions
    intent: Get my own permissions
    question: What permissions do I have as the current user?
  - id: replaceUser
    intent: Replace a user's details
    question: How do I fully replace a user's name details?
  phrasing_ops: 16
  slug: certifyos-user-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing webhook entities
  name: Certifyos Webhook API
  phrasing_intents:
  - id: webhookFindMany
    intent: List webhooks
    question: Which webhooks are configured for my tenant?
  - id: createWebhook
    intent: Subscribe a URL to events
    question: How do I get webhook events sent to my own URL?
  - id: triggerWebhookEvent
    intent: Publish an event to webhooks
    question: How do I publish a test event to every webhook that subscribes to it?
  - id: replayPractitionerTerminatedWebhooks
    intent: Replay terminated practitioner webhooks
    question: Can I resend the terminated practitioner webhook for practitioners who left?
  - id: triggerManualWebhookEvent
    intent: Publish a test event with schema validation
    question: Can I test a webhook subscription with a lightweight event?
  - id: webhookDelete
    intent: Delete a webhook
    question: How do I remove a webhook subscription?
  phrasing_ops: 6
  slug: certifyos-webhook-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: APIs for managing webhooks
  name: Certifyos Webhooks API
  phrasing_intents:
  - id: webhookDeliveryCallback
    intent: Deliver a webhook to a partner URL
    question: How does the credentialing platform deliver a webhook event to my partner URL?
  - id: drainWebhookDlq
    intent: Redeliver failed webhook events
    question: How do I re-deliver webhooks that failed to reach my partner?
  phrasing_ops: 2
  slug: certifyos-webhooks-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Pass-through proxy to the agentOS application-release agent
  name: Certifyos Agent Runs API
  phrasing_intents:
  - id: agentRunsStartRun
    intent: Start an agent run for a practitioner
    question: How do I kick off an application release for a practitioner?
  - id: agentRunsGetRun
    intent: Get an agent run record
    question: What is the current state of an agent run?
  - id: agentRunsSubmitAnswers
    intent: Submit answers to open questions on a run
    question: How do I answer the open questions on an agent run?
  - id: agentRunsGetRunEvents
    intent: Get an agent run's activity log
    question: What has happened in an agent run so far?
  - id: agentRunsGetRunProposals
    intent: List an agent run's proposals
    question: Which proposals has an agent run made?
  - id: agentRunsApproveAllProposals
    intent: Approve every pending proposal on a run
    question: How do I accept all pending proposals on an agent run at once?
  - id: agentRunsDenyAllProposals
    intent: Deny every pending proposal on a run
    question: How do I reject all pending proposals on an agent run?
  - id: agentRunsApproveProposal
    intent: Approve one proposal on a run
    question: How do I approve a single proposal on an agent run?
  phrasing_ops: 13
  slug: certifyos-agentruns-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Anchor Groups behind the Anchor Date Operations screen (read-only).
  name: Certifyos Anchor Group API
  phrasing_intents:
  - id: anchorOperationsListGroups
    intent: List anchor groups
    question: Which anchor groups are available to me?
  phrasing_ops: 1
  slug: certifyos-anchorgroup-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: An anchor group's shared-credentialing outreach settings
  name: Certifyos Anchor Group Outreach Settings API
  phrasing_intents:
  - id: anchorGroupOutreachSettingsSave
    intent: Save an anchor group's outreach settings
    question: How do I change the email recipients for an anchor group's credentialing outreach?
  - id: anchorGroupOutreachSettingsGet
    intent: Read an anchor group's outreach settings
    question: What email recipients and Smart Outreach settings does an anchor group use for credentialing?
  phrasing_ops: 2
  slug: certifyos-anchorgroupoutreachsettings-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Anchor Date Operations inventory (internal, read-only).
  name: Certifyos Anchor Group Practitioner API
  phrasing_intents:
  - id: anchorOperationsListPractitioners
    intent: List practitioners in an anchor group
    question: Which practitioners are in my anchor group?
  - id: anchorOperationsSummary
    intent: Get anchor group practitioner summary cards
    question: How many practitioners are in my anchor group?
  - id: anchorOperationsPractitionerDetail
    intent: Get one practitioner's anchor state
    question: What anchor dates and status does a practitioner have?
  phrasing_ops: 3
  slug: certifyos-anchorgrouppractitioner-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Tenants enrolled in an Anchor Group (read-only).
  name: Certifyos Anchor Group Tenant API
  phrasing_intents:
  - id: anchorOperationsListGroupTenants
    intent: List tenants enrolled in an anchor group
    question: Which tenants are enrolled in an anchor group?
  phrasing_ops: 1
  slug: certifyos-anchorgrouptenant-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Anchor Date Operations override writes and history (internal).
  name: Certifyos Anchor Override API
  phrasing_intents:
  - id: anchorOverrideHistory
    intent: List a practitioner's anchor override history
    question: What did a practitioner's anchor state change to in recent history?
  - id: anchorOverrideRemove
    intent: Remove a practitioner's anchor override
    question: How do I stop a practitioner's anchor override and go back to automatic?
  - id: anchorOverrideApply
    intent: Set a practitioner's anchor override state
    question: How do I manually set a practitioner's anchor date?
  - id: anchorOverrideResolveReview
    intent: Acknowledge a raised anchor review
    question: How do I acknowledge a review without changing the anchor state?
  phrasing_ops: 4
  slug: certifyos-anchoroverride-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Manual Anchor Date recomputation after a group configuration change.
  name: Certifyos Anchor Recomputation API
  phrasing_intents:
  - id: anchorGroupRecomputationResume
    intent: Resume a stalled anchor date recomputation
    question: How do I get a recomputation that broke partway through to continue?
  - id: anchorGroupRecompute
    intent: Recompute anchor dates for all practitioners
    question: How do I set new anchor dates for every practitioner in a group?
  phrasing_ops: 2
  slug: certifyos-anchorrecomputation-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Anchor recomputation batch transport (worker only).
  name: Certifyos Anchor Recomputation Worker API
  phrasing_intents:
  - id: anchorRecomputationRunBatch
    intent: Run one anchor recomputation batch
    question: How does the anchor recomputation worker claim and process the next batch of members?
  phrasing_ops: 1
  slug: certifyos-anchorrecomputationworker-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Adds / Terms / Changes counts from PDM
  name: Certifyos ATC API
  phrasing_intents:
  - id: getAtcCounts
    intent: Count added, changed or terminated providers
    question: How many practitioners were added or terminated in my tenant this month?
  phrasing_ops: 1
  slug: certifyos-atc-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Read the CAQH credentialing profile CertifyOS holds for providers in your tenant
  name: Certifyos CAQH Credentialing Snapshots API
  phrasing_intents:
  - id: getCaqhCredentialingSnapshot
    intent: Get a provider's CAQH credentialing profile
    question: How do I pull a provider's credentialing profile from CAQH?
  phrasing_ops: 1
  slug: certifyos-caqh-credentialing-snapshots-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Document Service worker transport (CP-37676).
  name: Certifyos Document Worker API
  phrasing_intents:
  - id: documentWorkerOvGeneratedPush
    intent: Handle an OV generated push
    question: What happens when the MDM sends an OV generated event to the document worker?
  - id: documentWorkerRenderTask
    intent: Run a queued document render task
    question: How does the Cloud Tasks queue trigger a document render in the Certify document worker?
  phrasing_ops: 2
  slug: certifyos-documentworker-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Background bulk flag status moves
  name: Certifyos Flag Bulk Job API
  phrasing_intents:
  - id: listFlagBulkJobs
    intent: List bulk flag jobs
    question: Which bulk flag jobs has my tenant run?
  - id: createFlagBulkJob
    intent: Move matching flags in bulk
    question: Can I move a bunch of flags to another status in the background?
  - id: getActiveFlagBulkJob
    intent: Get the running bulk flag job
    question: Is there a bulk flag move running right now?
  - id: getFlagBulkJob
    intent: Get a bulk flag job
    question: What are the skipped flags in a finished bulk job?
  phrasing_ops: 4
  slug: certifyos-flag-bulk-job-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The Provider Outreach Portal Resource API from Certifyos — 2 operation(s) for provider outreach portal resource.
  name: Certifyos Provider Outreach Portal Resource API
  phrasing_intents:
  - id: submitProviderOutreachPortalResponses
    intent: Submit answers to provider outreach
    question: How do I respond to a provider outreach token with answers and documents?
  - id: getProviderOutreachPortalDetails
    intent: Get provider outreach reasons and steps
    question: What reasons and resolution steps does a provider outreach ask for?
  phrasing_ops: 2
  slug: certifyos-provider-outreach-portal-resource-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: A practitioner's shared credentialing status.
  name: Certifyos Shared Credentialing Practitioner Status API
  phrasing_intents:
  - id: sharedCredentialingPractitionerStatusGet
    intent: Get a practitioner's credentialing status
    question: Is this practitioner's credentialing status eligible on each plan?
  phrasing_ops: 1
  slug: certifyos-sharedcredentialingpractitionerstatus-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The NSCP shared credentialing workflow's sections, aggregated across member tenants (internal).
  name: Certifyos Shared Credentialing Sections API
  phrasing_intents:
  - id: readSharedCredentialingNotes
    intent: Read the notes section of a shared credentialing workflow
    question: What notes have been written in the shared credentialing workflow for my anchor group?
  - id: addSharedCredentialingNote
    intent: Add a note to a shared credentialing workflow
    question: How do I add a note to the shared credentialing workflow for certain tenants?
  - id: editSharedCredentialingNote
    intent: Edit a note in a shared credentialing workflow
    question: How do I change the text of a note in a shared credentialing workflow?
  - id: deleteSharedCredentialingNote
    intent: Delete a note from unlocked copies in a workflow
    question: How do I delete a note from a shared credentialing workflow?
  - id: setSharedCredentialingNoteCoverage
    intent: Set which tenants hold a note
    question: How do I share a note with specific tenants in a credentialing workflow?
  - id: readSharedCredentialingSections
    intent: Read every section of a shared credentialing workflow
    question: What sections does a shared credentialing workflow have?
  - id: uploadSharedCredentialingSupportingDocument
    intent: Upload a supporting document to a workflow
    question: How do I upload a supporting document to a shared credentialing workflow?
  - id: addSharedCredentialingSectionRecord
    intent: Add a record to a section of a workflow
    question: How do I add a record to a section of a shared credentialing workflow?
  phrasing_ops: 13
  slug: certifyos-sharedcredentialingsections-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The NSCP Shared Credentialing Groups listing and rollup repair (internal).
  name: Certifyos Shared Credentialing Workflow API
  phrasing_intents:
  - id: listSharedCredentialingWorkflows
    intent: List credentialing groups in an anchor group
    question: Which credentialing groups are due in my anchor group?
  - id: bulkAssignSharedWorkflows
    intent: Assign credentialing groups to an analyst
    question: How do I assign several credentialing groups to one analyst at once?
  - id: bulkWithdrawSharedWorkflows
    intent: Withdraw credentialing groups
    question: How do I withdraw several credentialing groups at once?
  - id: readSharedCredentialingRun
    intent: Get one credentialing group's status
    question: What is the credentialing status of one group?
  - id: assignSharedCredentialingWorkflow
    intent: Assign or unassign one credentialing group
    question: How do I assign a single credentialing group to an analyst?
  - id: recomputeSharedWorkflowDisplayGroupKeys
    intent: Recompute display group keys for a credentialing run
    question: How do I fix display group keys on a credentialing run?
  - id: editSharedCredentialingIdentity
    intent: Edit one identity field for member tenants
    question: How do I set a common field on several tenant identities at once?
  - id: setSharedCredentialingIdentityField
    intent: Set an identity field across credentialing members
    question: How do I set an identity field on every credentialing member of a run?
  phrasing_ops: 24
  slug: certifyos-sharedcredentialingworkflow-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: Change a shared workflow's member statuses (internal).
  name: Certifyos Shared Member Status Change API
  phrasing_intents:
  - id: sharedWorkflowChangeMemberStatuses
    intent: Move members of a shared credentialing workflow
    question: How do I advance several members of a shared credentialing workflow to the same status?
  phrasing_ops: 1
  slug: certifyos-sharedmemberstatuschange-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: The NSCP shared outreach composer's recipient list, across member tenants (internal).
  name: Certifyos Shared Outreach Recipients API
  phrasing_intents:
  - id: readSharedOutreachRecipients
    intent: List practitioner emails for a shared outreach
    question: Which practitioner email addresses are on a shared credentialing workflow?
  phrasing_ops: 1
  slug: certifyos-sharedoutreachrecipients-api
- baseURL: https://api-service.certifyos.com
  baseurl_source: declared
  description: A shared credentialing workflow's status history (read-only).
  name: Certifyos Shared Timeline Event API
  phrasing_intents:
  - id: sharedWorkflowListTimelineEvents
    intent: List a shared credentialing workflow's timeline
    question: What status changes has a shared credentialing workflow gone through?
  phrasing_ops: 1
  slug: certifyos-sharedtimelineevent-api
artifact_total: 331
asyncapis:
- description: ''
  name: Certifyos Webhooks
  slug: certifyos-webhooks
collections:
- collection_type: open
  name: Certify API Layer Address Standardization API
  slug: open-certifyos-addressstandardization-api
- collection_type: open
  name: Certify API Layer Auth API
  slug: open-certifyos-auth-api
- collection_type: open
  name: Certify API Layer Auth Resource API
  slug: open-certifyos-auth-resource-api
- collection_type: open
  name: CertifyOS Auth Tokens API
  slug: open-certifyos-auth-tokens-api
- collection_type: open
  name: Certifyos Contracts API
  slug: open-certifyos-contracts-api
- collection_type: open
  name: Certify API Layer Credentialing Outreach Resource API
  slug: open-certifyos-credentialing-outreach-resource-api
- collection_type: open
  name: CertifyOS Credentialing Workflows API
  slug: open-certifyos-credentialing-workflows-api
- collection_type: open
  name: Certifyos Credentialing Workflow API
  slug: open-certifyos-credentialingworkflow-api
- collection_type: open
  name: Certifyos Dal Reactive Test Resource API
  slug: open-certifyos-dal-reactive-test-resource-api
- collection_type: open
  name: Certify API Layer Directory API
  slug: open-certifyos-directory-api
- collection_type: open
  name: Certify API Layer Egress Template API
  slug: open-certifyos-egresstemplate-api
- collection_type: open
  name: Certify API Layer Event Email Settings API
  slug: open-certifyos-event-email-settings-api
- collection_type: open
  name: Certify API Layer Facility API
  slug: open-certifyos-facility-api
- collection_type: open
  name: Certify API Layer Facility Credentialing Outreach Resource API
  slug: open-certifyos-facility-credentialing-outreach-resource-api
- collection_type: open
  name: Certify API Layer Facility Note API
  slug: open-certifyos-facility-note-api
- collection_type: open
  name: Certify API Layer Facility Credentialing Workflow API
  slug: open-certifyos-facilitycredentialingworkflow-api
- collection_type: open
  name: Certifyos File Storage Resource API
  slug: open-certifyos-file-storage-resource-api
- collection_type: open
  name: Certify API Layer Flag API
  slug: open-certifyos-flag-api
- collection_type: open
  name: Certify API Layer Flag Calculator API
  slug: open-certifyos-flagcalculator-api
- collection_type: open
  name: CertifyOS Flags API
  slug: open-certifyos-flags-api
- collection_type: open
  name: Certify API Layer Form Submissions API
  slug: open-certifyos-form-submissions-api
- collection_type: open
  name: CertifyOS Forms API
  slug: open-certifyos-forms-api
- collection_type: open
  name: Certify API Layer Group API
  slug: open-certifyos-group-api
- collection_type: open
  name: Certify API Layer Locations API
  slug: open-certifyos-locations-api
- collection_type: open
  name: Certify API Layer Monitoring Run API
  slug: open-certifyos-monitoringrun-api
- collection_type: open
  name: Certify API Layer Monitoring Workflow API
  slug: open-certifyos-monitoringworkflow-api
- collection_type: open
  name: Certify API Layer Monitoring Workflow Note API
  slug: open-certifyos-monitoringworkflownote-api
- collection_type: open
  name: Certifyos Network API
  slug: open-certifyos-network-api
- collection_type: open
  name: Certify API Layer Note API
  slug: open-certifyos-note-api
- collection_type: open
  name: Certify API Layer Npi Validation API
  slug: open-certifyos-npivalidation-api
- collection_type: open
  name: Certify API Layer Organization Outreach Settings Resource API
  slug: open-certifyos-organization-outreach-settings-resource-api
- collection_type: open
  name: Certifyos Payers API
  slug: open-certifyos-payers-api
- collection_type: open
  name: Certifyos Permission API
  slug: open-certifyos-permission-api
- collection_type: open
  name: Certifyos Plan API
  slug: open-certifyos-plan-api
- collection_type: open
  name: Certify API Layer Practitioner API
  slug: open-certifyos-practitioner-api
- collection_type: open
  name: CertifyOS Providers API
  slug: open-certifyos-providers-api
- collection_type: open
  name: Certify API Layer Role API
  slug: open-certifyos-role-api
- collection_type: open
  name: Certify API Layer Role Resource API
  slug: open-certifyos-role-resource-api
- collection_type: open
  name: Certifyos Roster API
  slug: open-certifyos-roster-api
- collection_type: open
  name: Certifyos Roster upload API
  slug: open-certifyos-roster-upload-api
- collection_type: open
  name: Certifyos Roster Record API
  slug: open-certifyos-rosterrecord-api
- collection_type: open
  name: Certify API Layer Send Grid Webhook Resource API
  slug: open-certifyos-send-grid-webhook-resource-api
- collection_type: open
  name: Certifyos Specialty API
  slug: open-certifyos-specialty-api
- collection_type: open
  name: Certify API Layer Storage API
  slug: open-certifyos-storage-api
- collection_type: open
  name: Certifyos Template API
  slug: open-certifyos-template-api
- collection_type: open
  name: Certify API Layer Tenant Configuration API
  slug: open-certifyos-tenant-configuration-api
- collection_type: open
  name: Certifyos Tenant Specialty API
  slug: open-certifyos-tenant-specialty-api
- collection_type: open
  name: Certify API Layer UDF Schema API
  slug: open-certifyos-udf-schema-api
- collection_type: open
  name: Certify API Layer User API
  slug: open-certifyos-user-api
- collection_type: open
  name: CertifyOS V2/credentialing Workflows API
  slug: open-certifyos-v2-credentialing-workflows-api
- collection_type: open
  name: CertifyOS V2/facilities API
  slug: open-certifyos-v2-facilities-api
- collection_type: open
  name: CertifyOS V2/facility Credentialing Workflows API
  slug: open-certifyos-v2-facility-credentialing-workflows-api
- collection_type: open
  name: CertifyOS V2/flags API
  slug: open-certifyos-v2-flags-api
- collection_type: open
  name: CertifyOS V2/groups API
  slug: open-certifyos-v2-groups-api
- collection_type: open
  name: CertifyOS V2/provider API
  slug: open-certifyos-v2-provider-api
- collection_type: open
  name: CertifyOS V2/provider With Groups API
  slug: open-certifyos-v2-provider-with-groups-api
- collection_type: open
  name: CertifyOS V2/providers API
  slug: open-certifyos-v2-providers-api
- collection_type: open
  name: Certify API Layer Webhook API
  slug: open-certifyos-webhook-api
- collection_type: open
  name: Certifyos Webhooks API
  slug: open-certifyos-webhooks-api
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.certifyos.com/docs/intro#
- group: start
  href: https://artifacts.apis.io/certifyos/sandbox/certifyos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/certifyos-sandbox.yml
- group: design
  href: https://artifacts.apis.io/certifyos/rules/certifyos-rules.yml
  title: ''
  type: Spectral
  url: rules/certifyos-rules.yml
- group: design
  href: https://artifacts.apis.io/certifyos/json-ld/certifyos-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/certifyos-context.jsonld
- group: design
  href: https://artifacts.apis.io/certifyos/vocabulary/certifyos-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/certifyos-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/certifyos/conventions/certifyos-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/certifyos-conventions.yml
- group: operate
  href: https://artifacts.apis.io/certifyos/lifecycle/certifyos-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/certifyos-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/certifyos/well-known/certifyos-certifyos-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/certifyos-certifyos-security.txt
- group: other
  href: https://artifacts.apis.io/certifyos/hosts/certifyos-hosts.yml
  title: ''
  type: Hosts
  url: hosts/certifyos-hosts.yml
- group: other
  href: https://artifacts.apis.io/certifyos/vendors/certifyos-vendors.yml
  title: ''
  type: Vendors
  url: vendors/certifyos-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.certifyos.com/company/news/announcing-rosteros
- group: other
  href: https://artifacts.apis.io/certifyos/capabilities/certifyos-capability-edges.yml
  title: Certifyos Business Capability Map
  type: CapabilityMap
  url: capabilities/certifyos-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/certifyos/overlays/certifyos-api-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/certifyos-api-service-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/certifyos/agentic-access/certifyos-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/certifyos-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://www.certifyos.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.certifyos.com/
- group: operate
  title: ''
  type: Support
  url: https://certifyos.atlassian.net/servicedesk/customer/portal/53
- group: start
  title: ''
  type: Login
  url: https://ng.certifyos.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.certifyos.com/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CertifyOS
- group: operate
  title: ''
  type: StatusPage
  url: https://status.certifyos.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.certifyos.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.certifyos.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.certifyos.com/company/news/third-soc2-compliance
- group: auth
  href: https://artifacts.apis.io/certifyos/authentication/certifyos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/certifyos-authentication.yml
- group: auth
  href: https://artifacts.apis.io/certifyos/security/certifyos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/certifyos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/certifyos/well-known/certifyos-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/certifyos-well-known.yml
- group: agent
  href: https://artifacts.apis.io/certifyos/mcp/certifyos-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/certifyos-mcp.yml
- group: docs
  href: https://artifacts.apis.io/certifyos/json-schema/certifyos-json-schema.yml
  title: ''
  type: JSONSchema
  url: json-schema/certifyos-json-schema.yml
- group: design
  href: https://artifacts.apis.io/certifyos/asyncapi/certifyos-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/certifyos-webhooks.yml
- group: design
  href: https://artifacts.apis.io/certifyos/errors/certifyos-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/certifyos-problem-types.yml
- group: design
  href: https://artifacts.apis.io/certifyos/conventions/certifyos-conventions.yml
  title: ''
  type: Conventions
  url: conventions/certifyos-conventions.yml
- group: design
  href: https://artifacts.apis.io/certifyos/conformance/certifyos-conformance.yml
  title: ''
  type: Conformance
  url: conformance/certifyos-conformance.yml
- group: design
  href: https://artifacts.apis.io/certifyos/lifecycle/certifyos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/certifyos-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/certifyos/data-model/certifyos-data-model.yml
  title: ''
  type: DataModel
  url: data-model/certifyos-data-model.yml
- group: agent
  href: https://artifacts.apis.io/certifyos/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/certifyos/compliance/certifyos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/certifyos-compliance.yml
created: '2026-07-17'
description: 'Certify (operating as CertifyOS, certifyos.com) is a New York-based healthcare provider data platform that automates the end-to-end provider network management lifecycle: credentialing, licensing, payer enrollment, compliance monitoring, and roster management. Founded in 2020 by CEO Anshul Rathi, the company describes itself as API-first and UI-agnostic, connecting directly to hundreds of primary sources for real-time primary source verification (PSV) and exposing verified provider data to downstream systems through REST APIs, webhooks, and bulk exports. Its public developer surface — the Certify ProviderHub API — is documented on a Redocly-hosted docs site and backed by three published OpenAPI documents covering 520 operations across practitioner, facility, credentialing-workflow, monitoring, roster, contract, network, and tenant/role administration. The company also publishes ~95 first-party JSON Schemas at stable canonical URLs on schemas.certifyos.com. Customers are payers,
  health systems, multi-state provider groups, and digital-health companies. Backed by General Catalyst, Transformation Capital, Upfront Ventures, and SemperVirens; total disclosed funding $70.45M through a $40M Series B in June 2025.'
image: https://www.certifyos.com/certifyos-favicon.png
json_schemas:
- name: AddGroupLocationResponse
  property_count: 13
  slug: certifyos-add-group-location-response
- name: AddStateToCredentialResponse
  property_count: 5
  slug: certifyos-add-state-to-credential-response
- name: AnchorGroupOutreachSettingsRequest
  property_count: 5
  slug: certifyos-anchor-group-outreach-settings-request
- name: AnchorGroupOutreachSettingsResponse
  property_count: 13
  slug: certifyos-anchor-group-outreach-settings-response
- name: AnchorGroupPagedResponse
  property_count: 2
  slug: certifyos-anchor-group-paged-response
- name: AnchorGroupPractitionerPagedResponse
  property_count: 2
  slug: certifyos-anchor-group-practitioner-paged-response
- name: AnchorGroupTenantPagedResponse
  property_count: 2
  slug: certifyos-anchor-group-tenant-paged-response
- name: AnchorHistoryPage
  property_count: 2
  slug: certifyos-anchor-history-page
- name: AnchorOperationsSummary
  property_count: 4
  slug: certifyos-anchor-operations-summary
- name: AnchorPractitionerDetail
  property_count: 21
  slug: certifyos-anchor-practitioner-detail
- name: AnchorRecomputationBatchRequest
  property_count: 2
  slug: certifyos-anchor-recomputation-batch-request
- name: AnchorRecomputationRunResponse
  property_count: 1
  slug: certifyos-anchor-recomputation-run-response
- name: App Verification
  property_count: 21
  slug: certifyos-app-verification-update-request
- name: AssignSharedWorkflowRequest
  property_count: 8
  slug: certifyos-assign-shared-workflow-request
- name: AssociateFacilityNetworkRequest
  property_count: 12
  slug: certifyos-associate-facility-network-request
- name: AssociatePractitionerSpecialtyResponse
  property_count: 10
  slug: certifyos-associate-practitioner-specialty-response
- name: AtcCounts
  property_count: 5
  slug: certifyos-atc-counts
- name: AttachmentDownloadResponse
  property_count: 4
  slug: certifyos-attachment-download-response
- name: Board Certification
  property_count: 22
  slug: certifyos-board-certification-update-request
- name: BulkAssignMonitoringWorkflowRequest
  property_count: 3
  slug: certifyos-bulk-assign-monitoring-workflow-request
- name: BulkFlagStatusUpdateRequest
  property_count: 5
  slug: certifyos-bulk-flag-status-update-request
- name: BulkWithdrawSharedWorkflowsRequest
  property_count: 5
  slug: certifyos-bulk-withdraw-shared-workflows-request
- name: BundlableWorkflowResponse
  property_count: 7
  slug: certifyos-bundlable-workflow-response
- name: CaqhCredentialingSnapshotResponse
  property_count: 5
  slug: certifyos-caqh-credentialing-snapshot-response
- name: ClientCredentialsRequest
  property_count: 2
  slug: certifyos-client-credentials-request
- name: ClientCredentialsResponse
  property_count: 3
  slug: certifyos-client-credentials-response
- name: Contract
  property_count: 11
  slug: certifyos-contract
- name: CreateFacilitySpecialtyRequest
  property_count: 11
  slug: certifyos-create-facility-specialty-request
- name: CreateFlagBulkJobRequest
  property_count: 5
  slug: certifyos-create-flag-bulk-job-request
- name: CreateFormSubmissionRequest
  property_count: 1
  slug: certifyos-create-form-submission-request
- name: CreateGroupRequest
  property_count: 13
  slug: certifyos-create-group-request
- name: CreateMultiTenantFormSubmissionRequest
  property_count: 3
  slug: certifyos-create-multi-tenant-form-submission-request
- name: CreateNetworkRequest
  property_count: 1
  slug: certifyos-create-network-request
- name: CreateNoteRequest
  property_count: 1
  slug: certifyos-create-note-request
- name: CreateNuccSpecialtyRequest
  property_count: 1
  slug: certifyos-create-nucc-specialty-request
- name: CreatePayerRequest
  property_count: 1
  slug: certifyos-create-payer-request
- name: CreatePlanRequest
  property_count: 1
  slug: certifyos-create-plan-request
- name: CreateSpecialtyRequest
  property_count: 4
  slug: certifyos-create-specialty-request
- name: CreateTenantSpecialtyRequest
  property_count: 2
  slug: certifyos-create-tenant-specialty-request
- name: CreateUserRequest
  property_count: 4
  slug: certifyos-create-user-request
- name: DirectoryJobStatusResponse
  property_count: 6
  slug: certifyos-directory-job-status-response
- name: DirectoryRequest
  property_count: 6
  slug: certifyos-directory-request
- name: DirectoryResponse
  property_count: 4
  slug: certifyos-directory-response
- name: DrainDlqRequest
  property_count: 5
  slug: certifyos-drain-dlq-request
- name: DrainDlqResponse
  property_count: 5
  slug: certifyos-drain-dlq-response
- name: EgressFieldSuggestion
  property_count: 2
  slug: certifyos-egress-field-suggestion
- name: EgressInitiatorsResponse
  property_count: 1
  slug: certifyos-egress-initiators-response
- name: EgressJobDetailResponse
  property_count: 25
  slug: certifyos-egress-job-detail-response
- name: EgressJobListResponse
  property_count: 4
  slug: certifyos-egress-job-list-response
- name: EgressTemplateColumnsResponse
  property_count: 3
  slug: certifyos-egress-template-columns-response
- name: EgressTemplateListResponse
  property_count: 5
  slug: certifyos-egress-template-list-response
- name: EgressTemplateResponse
  property_count: 36
  slug: certifyos-egress-template-response
- name: EmailComposerAutopopulationResponse
  property_count: 7
  slug: certifyos-email-composer-autopopulation-response
- name: EventEmailSettingsConfigResponse
  property_count: 3
  slug: certifyos-event-email-settings-config-response
- name: EventEmailSettingsContextResponse
  property_count: 6
  slug: certifyos-event-email-settings-context-response
- name: EventEmailSettingsLogoSettingsRequest
  property_count: 2
  slug: certifyos-event-email-settings-logo-settings-request
- name: EventEmailSettingsMmoOutcomeFilterRequest
  property_count: 1
  slug: certifyos-event-email-settings-mmo-outcome-filter-request
- name: EventEmailSettingsRequest
  property_count: 3
  slug: certifyos-event-email-settings-request
- name: EventEmailSettingsResponse
  property_count: 7
  slug: certifyos-event-email-settings-response
- name: FacilityBundlableWorkflowResponse
  property_count: 7
  slug: certifyos-facility-bundlable-workflow-response
- name: FacilityCertificateUpdateRequest
  property_count: 20
  slug: certifyos-facility-certificate-update-request
- name: FacilityInsuranceOvRequest
  property_count: 21
  slug: certifyos-facility-insurance-ov-request
- name: FacilityLiabilityInsuranceUpdateRequest
  property_count: 17
  slug: certifyos-facility-liability-insurance-update-request
- name: FacilityLicenseOvRequest
  property_count: 23
  slug: certifyos-facility-license-ov-request
- name: FacilityNpdbReportUpdateRequest
  property_count: 39
  slug: certifyos-facility-npdb-report-update-request
- name: FacilityPerformanceIndicatorUpdateRequest
  property_count: 14
  slug: certifyos-facility-performance-indicator-update-request
- name: FacilitySanctionUpdateRequest
  property_count: 13
  slug: certifyos-facility-sanction-update-request
- name: FacilityStateLicenseUpdateRequest
  property_count: 20
  slug: certifyos-facility-state-license-update-request
- name: FacilityUpsertRequest
  property_count: 25
  slug: certifyos-facility-upsert-request
- name: Field
  property_count: 20
  slug: certifyos-field
- name: FieldSuggestion
  property_count: 2
  slug: certifyos-field-suggestion
- name: FileDownloadLink
  property_count: 1
  slug: certifyos-file-download-link
- name: FileParserResponse
  property_count: 2
  slug: certifyos-file-parser-response
- name: FlagBulkJobPage
  property_count: 2
  slug: certifyos-flag-bulk-job-page
- name: FlagBulkJob
  property_count: 15
  slug: certifyos-flag-bulk-job
- name: FlagCalculatorRequest
  property_count: 2
  slug: certifyos-flag-calculator-request
- name: FlagCalculatorResponse
  property_count: 5
  slug: certifyos-flag-calculator-response
- name: FlagResponse
  property_count: 30
  slug: certifyos-flag-response
- name: FormSubmissionResponseDto
  property_count: 11
  slug: certifyos-form-submission-response-dto
- name: GetAllNetworksResponse
  property_count: 2
  slug: certifyos-get-all-networks-response
- name: GetAllPayersResponse
  property_count: 2
  slug: certifyos-get-all-payers-response
- name: GetAllPlansResponse
  property_count: 2
  slug: certifyos-get-all-plans-response
- name: GetCredentialingWorkflowResponse
  property_count: 16
  slug: certifyos-get-credentialing-workflow-response
- name: GetFlagDetailsResponse
  property_count: 17
  slug: certifyos-get-flag-details-response
- name: GetMonitoringPipelineRunsResponse
  property_count: 3
  slug: certifyos-get-monitoring-pipeline-runs-response
- name: GetMonitoringWorkflowResponse
  property_count: 14
  slug: certifyos-get-monitoring-workflow-response
- name: GetNotesResponse
  property_count: 3
  slug: certifyos-get-notes-response
- name: GetPlanResponse
  property_count: 4
  slug: certifyos-get-plan-response
- name: GetSpecialtiesResponse
  property_count: 2
  slug: certifyos-get-specialties-response
- name: GetTenantSpecialtiesResponse
  property_count: 2
  slug: certifyos-get-tenant-specialties-response
- name: GetTenantSpecialtyResponse
  property_count: 1
  slug: certifyos-get-tenant-specialty-response
- name: GetUploadMappingsRequest
  property_count: 3
  slug: certifyos-get-upload-mappings-request
- name: GetUploadMappingsResponse
  property_count: 5
  slug: certifyos-get-upload-mappings-response
- name: InviteUserRequest
  property_count: 3
  slug: certifyos-invite-user-request
- name: JsonNode
  property_count: 22
  slug: certifyos-json-node
- name: License
  property_count: 21
  slug: certifyos-license-update-request
- name: LocationRequest
  property_count: 4
  slug: certifyos-location-request
- name: LocationResponse
  property_count: 25
  slug: certifyos-location-response
- name: LocationSearchPagedResponse
  property_count: 2
  slug: certifyos-location-search-paged-response
- name: LocationUpdateRequest
  property_count: 22
  slug: certifyos-location-update-request
- name: LoginRequest
  property_count: 2
  slug: certifyos-login-request
- name: LoginResponse
  property_count: 2
  slug: certifyos-login-response
- name: MalpracticeInsuranceUpdateRequest1
  property_count: 23
  slug: certifyos-malpractice-insurance-update-request1
- name: ManualWebhookEventRequest
  property_count: 2
  slug: certifyos-manual-webhook-event-request
- name: Monitoring supporting documents
  property_count: 8
  slug: certifyos-monitoring-supporting-document-update-request
- name: MonitoringWorkflowDataPipelineRequestResponse
  property_count: 18
  slug: certifyos-monitoring-workflow-data-pipeline-request-response
- name: MonitoringWorkflowResponse
  property_count: 13
  slug: certifyos-monitoring-workflow-response
- name: MultiTenantFormSubmissionResponse
  property_count: 4
  slug: certifyos-multi-tenant-form-submission-response
- name: NetworkResponse
  property_count: 1
  slug: certifyos-network-response
- name: NoteResponse
  property_count: 9
  slug: certifyos-note-response
- name: NPDB Report
  property_count: 39
  slug: certifyos-npdb-report-update-request
- name: NpiValidationRequest
  property_count: 1
  slug: certifyos-npi-validation-request
- name: NpiValidationResponse
  property_count: 4
  slug: certifyos-npi-validation-response
- name: OutreachCcEmailAddressesResponse
  property_count: 1
  slug: certifyos-outreach-cc-email-addresses-response
- name: OutreachDetailResponse
  property_count: 15
  slug: certifyos-outreach-detail-response
- name: OutreachSettingsRequest
  property_count: 5
  slug: certifyos-outreach-settings-request
- name: OutreachSettingsResponse
  property_count: 8
  slug: certifyos-outreach-settings-response
- name: OverrideOutcome
  property_count: 7
  slug: certifyos-override-outcome
- name: OverrideStateRequest
  property_count: 2
  slug: certifyos-override-state-request
- name: OverviewUpdateRequest
  property_count: 27
  slug: certifyos-overview-update-request
- name: PagedContractResponse
  property_count: 3
  slug: certifyos-paged-contract-response
- name: PagedResponse
  property_count: 6
  slug: certifyos-paged-response
- name: PagedTemplateResponse
  property_count: 3
  slug: certifyos-paged-template-response
- name: PayerRequestSchema
  property_count: 3
  slug: certifyos-payer-request-schema
- name: PayerResponseSchema
  property_count: 4
  slug: certifyos-payer-response-schema
- name: PermissionCreateRequest
  property_count: 3
  slug: certifyos-permission-create-request
- name: PermissionListResponseDto
  property_count: 6
  slug: certifyos-permission-list-response-dto
- name: PermissionResponseDto
  property_count: 6
  slug: certifyos-permission-response-dto
- name: PermissionUpdateRequest
  property_count: 3
  slug: certifyos-permission-update-request
- name: Practice Location
  property_count: 22
  slug: certifyos-practice-location-update-request
- name: PractitionerGetResponse
  property_count: 97
  slug: certifyos-practitioner-get-response
- name: PractitionerOutreachListResponse
  property_count: 4
  slug: certifyos-practitioner-outreach-list-response
- name: PractitionerOutreachResponse
  property_count: 7
  slug: certifyos-practitioner-outreach-response
- name: PractitionerSharedStatusResponse
  property_count: 3
  slug: certifyos-practitioner-shared-status-response
- name: PresignedUrlResponse
  property_count: 3
  slug: certifyos-presigned-url-response
- name: ProviderOutreachPortalDetailsResponse
  property_count: 6
  slug: certifyos-provider-outreach-portal-details-response
- name: ProviderOutreachPortalSubmitResponse
  property_count: 1
  slug: certifyos-provider-outreach-portal-submit-response
- name: ProviderPortalSettingsDto
  property_count: 1
  slug: certifyos-provider-portal-settings-dto
- name: ReplayTerminationWebhooksRequest
  property_count: 2
  slug: certifyos-replay-termination-webhooks-request
- name: RepublishRosterEventResponse
  property_count: 2
  slug: certifyos-republish-roster-event-response
- name: RolePermissionBulkUpdateRequest
  property_count: 2
  slug: certifyos-role-permission-bulk-update-request
- name: RoleResponseDto
  property_count: 8
  slug: certifyos-role-response-dto
- name: RollupRecomputeResponse
  property_count: 8
  slug: certifyos-rollup-recompute-response
- name: RosterAttemptsResponse
  property_count: 5
  slug: certifyos-roster-attempts-response
- name: RosterJobsPage
  property_count: 3
  slug: certifyos-roster-jobs-page
- name: RosterResponse
  property_count: 12
  slug: certifyos-roster-response
- name: RosterRowsDraftBulkRequest
  property_count: 1
  slug: certifyos-roster-rows-draft-bulk-request
- name: RosterRowsDraftBulkResponse
  property_count: 2
  slug: certifyos-roster-rows-draft-bulk-response
- name: RosterRowsOffsetPage
  property_count: 6
  slug: certifyos-roster-rows-offset-page
- name: RosterRowsPage
  property_count: 4
  slug: certifyos-roster-rows-page
- name: RosterRowsRevalidateResponse
  property_count: 4
  slug: certifyos-roster-rows-revalidate-response
- name: RosterTemplateResponseSchema
  property_count: 9
  slug: certifyos-roster-template-response-schema
- name: SaveMappingsRequest
  property_count: 5
  slug: certifyos-save-mappings-request
- name: SendCredentialingOutreachRequest
  property_count: 12
  slug: certifyos-send-credentialing-outreach-request
- name: SendGridEvent
  property_count: 12
  slug: certifyos-send-grid-event
- name: SharedCredentialingRunResponse
  property_count: 16
  slug: certifyos-shared-credentialing-run-response
- name: SharedMemberFileTypeRequest
  property_count: 5
  slug: certifyos-shared-member-file-type-request
- name: SharedMemberStatusChangeRequest
  property_count: 3
  slug: certifyos-shared-member-status-change-request
- name: SharedMemberStatusChangeResponse
  property_count: 6
  slug: certifyos-shared-member-status-change-response
- name: SharedNotesResponse
  property_count: 4
  slug: certifyos-shared-notes-response
- name: SharedOutreachRecipientsResponse
  property_count: 1
  slug: certifyos-shared-outreach-recipients-response
- name: SharedSectionCoverageRequest
  property_count: 3
  slug: certifyos-shared-section-coverage-request
- name: SharedSectionRecordDeleteRequest
  property_count: 4
  slug: certifyos-shared-section-record-delete-request
- name: SharedSectionRecordEditRequest
  property_count: 4
  slug: certifyos-shared-section-record-edit-request
- name: SharedSectionWriteResponse
  property_count: 5
  slug: certifyos-shared-section-write-response
- name: SharedSectionsResponse
  property_count: 4
  slug: certifyos-shared-sections-response
- name: SharedTimelineEventPagedResponse
  property_count: 2
  slug: certifyos-shared-timeline-event-paged-response
- name: SingleStepTemplateFlowResponse
  property_count: 5
  slug: certifyos-single-step-template-flow-response
- name: SmartFixTriggerResponse
  property_count: 7
  slug: certifyos-smart-fix-trigger-response
- name: StandardizeAddressRequest
  property_count: 8
  slug: certifyos-standardize-address-request
- name: StandardizeAddressResponse
  property_count: 4
  slug: certifyos-standardize-address-response
- name: StateSpecificPlanSettingsDto
  property_count: 2
  slug: certifyos-state-specific-plan-settings-dto
- name: SuggestEgressColumnMappingsRequest
  property_count: 3
  slug: certifyos-suggest-egress-column-mappings-request
- name: TemplateCreatorsResponse
  property_count: 2
  slug: certifyos-template-creators-response
- name: TemplateUpdateRequest
  property_count: 2
  slug: certifyos-template-update-request
- name: TenantConfigurationItemDto
  property_count: 7
  slug: certifyos-tenant-configuration-item-dto
- name: TenantConfigurationListResponseDto
  property_count: 2
  slug: certifyos-tenant-configuration-list-response-dto
- name: TenantTimezoneResponse
  property_count: 4
  slug: certifyos-tenant-timezone-response
- name: TerminateFacilityLocationResponse
  property_count: 11
  slug: certifyos-terminate-facility-location-response
- name: TerminateGroupSpecialtyRequest
  property_count: 8
  slug: certifyos-terminate-group-specialty-request
- name: TerminationRequest
  property_count: 18
  slug: certifyos-termination-request
- name: TriggerEventRequest
  property_count: 2
  slug: certifyos-trigger-event-request
- name: TriggerEventResponse
  property_count: 4
  slug: certifyos-trigger-event-response
- name: UdfSchemaResponse
  property_count: 9
  slug: certifyos-udf-schema-response
- name: UpdateGroupLocationNetworkNpiParDateResponse
  property_count: 7
  slug: certifyos-update-group-location-network-npi-par-date-response
- name: UpdateGroupNetworkSpecialtyDatesRequest
  property_count: 4
  slug: certifyos-update-group-network-specialty-dates-request
- name: UpdateGroupPractitionerNetworkEffectiveDateRequest
  property_count: 3
  slug: certifyos-update-group-practitioner-network-effective-date-request
- name: UpdateGroupRequest
  property_count: 27
  slug: certifyos-update-group-request
- name: UpdateGroupSpecialtyRequest
  property_count: 13
  slug: certifyos-update-group-specialty-request
- name: UpdateNoteRequest
  property_count: 1
  slug: certifyos-update-note-request
- name: UpdatePractitionerLocationNetworkRequest
  property_count: 3
  slug: certifyos-update-practitioner-location-network-request
- name: UserListResponseDto
  property_count: 3
  slug: certifyos-user-list-response-dto
- name: UserListResponseWithRolesDto
  property_count: 3
  slug: certifyos-user-list-response-with-roles-dto
- name: UserResponse
  property_count: 10
  slug: certifyos-user-response
- name: UserRolesResponseDto
  property_count: 3
  slug: certifyos-user-roles-response-dto
- name: WebhookRequest
  property_count: 5
  slug: certifyos-webhook-request
- name: WebhookResponse
  property_count: 7
  slug: certifyos-webhook-response
jsonld:
- class_count: 120
  name: Certifyos Context
  property_count: 389
  slug: certifyos-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.certifyos.com over HTTP requiring OAuth.
  name: Certifyos MCP Server
  slug: certify-docs
modified: '2026-08-08'
name: Certifyos
nav: Providers
network: true
overview: 'Certifyos publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Address Standardization API, Auth API, Contracts API, and 58 more. Tagged areas include Company, Healthcare, Provider Data, Credentialing, and Licensing.


  The Certifyos catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Certifyos'' developer surface includes getting-started guide, sandbox, support, engineering blog, authentication, and 32 more developer resources.'
plans:
- name: Certifyos Plans Pricing
  plan_count: 0
  slug: certifyos-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Certifyos Rate Limits
  slug: certifyos-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Certifyos API Rules
  rule_count: 16
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 5
  slug: certifyos-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 12.1
      score: 27.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 55.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.4
  coverage:
    artifact_dirs: 39
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 80.4
    developer_ergonomics: 48.3
    discoverability: 86.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 63.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 61
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/certifyos/certifyos-2026-07-25T205001.png
security:
- kind: authentication
  name: Certifyos Authentication
  slug: certifyos-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Certifyos Domain Security
  slug: certifyos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: certifyos-authenticate-and-page
  slug: certifyos-authenticate-and-page
  url: https://artifacts.apis.io/certifyos/skills/certifyos-authenticate-and-page.md
- name: certifyos-credential-a-practitioner
  slug: certifyos-credential-a-practitioner
  url: https://artifacts.apis.io/certifyos/skills/certifyos-credential-a-practitioner.md
- name: certifyos-monitor-and-triage-flags
  slug: certifyos-monitor-and-triage-flags
  url: https://artifacts.apis.io/certifyos/skills/certifyos-monitor-and-triage-flags.md
- name: certifyos-subscribe-to-credentialing-events
  slug: certifyos-subscribe-to-credentialing-events
  url: https://artifacts.apis.io/certifyos/skills/certifyos-subscribe-to-credentialing-events.md
- name: certifyos-upload-and-approve-a-roster
  slug: certifyos-upload-and-approve-a-roster
  url: https://artifacts.apis.io/certifyos/skills/certifyos-upload-and-approve-a-roster.md
slug: certifyos
tags:
- Company
- Healthcare
- Provider Data
- Credentialing
- Licensing
- Payer Enrollment
- Primary Source Verification
- Provider Network Management
- Roster Management
- Compliance Monitoring
- Healthcare API
- Webhook
website: https://www.certifyos.com/
---
