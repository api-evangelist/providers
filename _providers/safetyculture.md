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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 220
  human_in_the_loop: 3
  name: SafetyCulture Agentic Access
  operation_count: 418
  slug: safetyculture-agentic-access
  summary_line: 418 operations · 220 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Actions API from SafetyCulture — 30 operation(s) for actions.
  name: SafetyCulture Actions API
  phrasing_intents:
  - id: ActionsService_CreateAction
    intent: Create a follow-up action
    question: How do I create a follow-up action from an inspection item?
  - id: ActionsService_DeleteActions
    intent: Delete actions in bulk
    question: How do I delete several actions at once?
  - id: ActionsService_GetActions
    intent: List follow-up actions
    question: Which follow-up actions are open on my inspection?
  - id: ActionsService_CreateActionSchedule
    intent: Create recurring follow-up actions
    question: How do I create a recurring follow-up action?
  - id: ActionsService_UpdateActionLabels
    intent: Change labels on an action
    question: How do I change the labels on an existing action?
  - id: ActionsService_GetAction
    intent: Get one follow-up action
    question: What are the details of a specific follow-up action?
  - id: ActionsService_UpdateAsset
    intent: Assign an asset to an action
    question: How do I attach an asset to a follow-up action?
  - id: ActionsService_UpdateAssignees
    intent: Assign follow-up actions to people
    question: How do I assign a follow-up action to someone?
  phrasing_ops: 36
  slug: safetyculture-actions-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Apps API from SafetyCulture — 7 operation(s) for apps.
  name: SafetyCulture Apps API
  phrasing_intents:
  - id: PartnerIntegrationService_RegisterApplication
    intent: Register an external application
    question: How do I register a new external application for my partner integration?
  - id: PartnerIntegrationService_ListApplications
    intent: List external applications
    question: Which external applications are registered for my partner integration?
  - id: PartnerIntegrationService_ListInstallations
    intent: List app installations
    question: Which installations of my external applications exist?
  - id: PartnerIntegrationService_UpdateApplication
    intent: Update an external application
    question: How do I rename an external application I already registered?
  - id: PartnerIntegrationService_CreateInstallation
    intent: Install an external application
    question: How do I install an external application into a SafetyCulture account?
  - id: PartnerIntegrationService_GetInstallation
    intent: Get an app installation
    question: What are the details of a specific app installation?
  - id: PartnerIntegrationService_DeleteInstallation
    intent: Uninstall an external application
    question: How do I uninstall an external application from a SafetyCulture account?
  - id: PartnerIntegrationService_CreateConfiguration
    intent: Create a configuration for an installation
    question: How do I create a configuration for an app installation?
  phrasing_ops: 10
  slug: safetyculture-apps-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Assets API from SafetyCulture — 34 operation(s) for assets.
  name: SafetyCulture Assets API
  phrasing_intents:
  - id: AssetsService_CreateAsset
    intent: Create an asset
    question: How do I register a new piece of equipment as an asset?
  - id: AssetsService_BulkCreateAssets
    intent: Create many assets at once
    question: How do I import a batch of assets in one request?
  - id: AssetsService_BulkUpdateAssets
    intent: Update many assets at once
    question: Can I change the status of several assets in one request?
  - id: AssetsService_ListAssets
    intent: List assets
    question: Which assets are in my organization?
  - id: AssetsService_SetAssetFieldValues
    intent: Set values on an asset's fields
    question: How do I update the values of an asset's custom fields?
  - id: AssetsService_GetAsset
    intent: Get an asset's full details
    question: What are the full details of one asset?
  - id: AssetsService_UpdateAsset
    intent: Update an asset
    question: How do I update the type or fields of a plant asset?
  - id: AssetsService_DeleteAsset
    intent: Delete an asset
    question: How do I permanently delete an asset?
  phrasing_ops: 45
  slug: safetyculture-assets-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Bulk user operations API from SafetyCulture — 4 operation(s) for bulk user operations.
  name: SafetyCulture Bulk user operations API
  phrasing_intents:
  - id: UsersService_CreateOrUpdateUsers
    intent: Create or update users synchronously
    question: How do I bulk add or update users and get the results back right away?
  - id: UsersService_InitCreateOrUpdateUsersJob
    intent: Start a bulk user create-or-update job
    question: How do I queue a batch of user changes to create or update users later?
  - id: UsersService_ListCreateOrUpdateUsersJobs
    intent: List bulk user create-or-update jobs
    question: Which bulk user create-or-update jobs have I started?
  - id: UsersService_StartCreateOrUpdateUsersJob
    intent: Start a bulk user create-or-update job
    question: How do I kick off a queued job that creates or updates users?
  - id: UsersService_GetCreateOrUpdateUsersJob
    intent: Get a bulk user create-or-update job
    question: What users were submitted in a create-or-update job and did any validation fail?
  - id: UsersService_CancelCreateOrUpdateUsersJob
    intent: Cancel a bulk user create-or-update job
    question: How do I stop a bulk user job before it runs?
  phrasing_ops: 6
  slug: safetyculture-bulk-user-operations-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Companies API from SafetyCulture — 9 operation(s) for companies.
  name: SafetyCulture Companies API
  phrasing_intents:
  - id: ContractorsService_ListContractorCompanies
    intent: List contractor companies
    question: Which contractor companies are in my organization?
  - id: ContractorsService_CreateContractorCompany
    intent: Create a contractor company
    question: How do I add a new contractor company to my organization?
  - id: ContractorsService_GetContractorCompany
    intent: Get a contractor company
    question: What compliance statistics does a contractor company have?
  - id: ContractorsService_UpdateContractorCompany
    intent: Update a contractor company
    question: How do I change a contractor company's name or details?
  - id: ContractorsService_DeleteContractorCompany
    intent: Delete a contractor company
    question: How do I remove a contractor company from my organization?
  - id: CompanyDocumentsService_ListCompanyDocuments
    intent: List documents for a contractor company
    question: What documents are on file for a contractor company?
  - id: CompanyDocumentsService_DeleteCompanyDocumentType
    intent: Delete a company document type
    question: How do I remove a document type from a contractor company?
  - id: CompanyDocumentsService_ListCompanyDocumentTypes
    intent: List company document types
    question: Which document types are available for contractor companies?
  phrasing_ops: 12
  slug: safetyculture-companies-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Credentials API from SafetyCulture — 9 operation(s) for credentials.
  name: SafetyCulture Credentials API
  phrasing_intents:
  - id: UserDocumentsService_DeleteDocumentForUser
    intent: Delete a credential and all its versions
    question: How do I remove a credential from a user's profile along with every version?
  - id: DocumentTypesService_CreateDocumentType
    intent: Create a credential type
    question: How do I add a new type of credential, like an ID card, to my instance?
  - id: DocumentTypesService_UpdateDocumentType
    intent: Update a credential type
    question: How do I rename a credential type or change its attributes?
  - id: DocumentTypesService_GetDocumentType
    intent: Get a credential type
    question: What attributes does a credential type have?
  - id: DocumentTypesService_DeleteDocumentType
    intent: Delete a credential type
    question: How do I delete a credential type?
  - id: DocumentTypesService_ListDocumentTypes
    intent: List credential types
    question: Which credential types exist in my organization?
  - id: UserDocumentsService_DeleteAllMediaForDocumentVersion
    intent: Delete all media attached to a credential version
    question: How do I remove the photos or files attached to a credential version?
  - id: UserDocumentsService_GetDocumentVersion
    intent: Get a version of a credential
    question: How do I fetch an older version of a credential?
  phrasing_ops: 14
  slug: safetyculture-credentials-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Data Feeds API from SafetyCulture — 39 operation(s) for data feeds.
  name: SafetyCulture Data Feeds API
  phrasing_intents:
  - id: FeedService_FeedAssetsMaintenance
    intent: Stream maintenance details for assets
    question: Can I pull the maintenance history of my assets into an external system?
  - id: FeedService_FeedMaintenancePlans
    intent: Stream maintenance plans
    question: Can I sync my maintenance plans to another system?
  - id: FeedService_FeedMaintenancePrograms
    intent: Stream maintenance programs
    question: Can I export my maintenance programs to an external system?
  - id: FeedService_FeedContractorCompanies
    intent: Stream contractor company data
    question: Can I sync contractor companies to an external system?
  - id: FeedService_FeedContractorCompanyDocuments
    intent: Stream contractor company documents
    question: How do I sync contractor company documents?
  - id: FeedService_FeedContractorCompanyUserMemberships
    intent: Stream contractor company memberships
    question: Who is a member of each contractor company?
  - id: FeedService_CredentialTypes
    intent: Stream credential types
    question: Can I sync the credential types configured in my org?
  - id: FeedService_Credentials
    intent: Stream credentials across the org
    question: Can I sync credentials held across my organization?
  phrasing_ops: 39
  slug: safetyculture-data-feeds-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Directory (Sites) API from SafetyCulture — 13 operation(s) for directory (sites).
  name: SafetyCulture Directory (Sites) API
  phrasing_intents:
  - id: Directory_CreateFolder
    intent: Create a folder in the directory
    question: How do I create a folder in the directory?
  - id: Directory_GetFolder
    intent: Get a folder and its ancestors
    question: What are the details of a folder?
  - id: Directory_UpdateFolderProperties
    intent: Rename or reassign a folder
    question: How do I rename a folder?
  - id: Directory_GetAllUsersByFolder
    intent: List all users in a folder and its children
    question: Who is a member of a folder and all of its child folders?
  - id: Directory_RemoveUsersAssociation
    intent: Remove users from a folder
    question: How do I remove several users from a folder at once?
  - id: Directory_GetUsersByFolder
    intent: List users directly in a folder
    question: Which users are directly assigned to a folder?
  - id: Directory_GetInheritedUsersByFolder
    intent: List users inherited by a folder
    question: Who is inherited into a folder from its parent?
  - id: Directory_GetFolders
    intent: List folders in the directory
    question: How do I list all folders in the directory?
  phrasing_ops: 16
  slug: safetyculture-directory-sites-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Documents API from SafetyCulture — 10 operation(s) for documents.
  name: SafetyCulture Documents API
  phrasing_intents:
  - id: DocumentsPublicService_CreateFile
    intent: Create a file in Documents
    question: How do I create a new file in Documents and get a URL to upload its content?
  - id: DocumentsPublicService_ArchiveItem
    intent: Archive a file or folder
    question: How do I archive a file or folder in Documents?
  - id: DocumentsPublicService_BulkAddFileOwners
    intent: Add owners to several files
    question: How do I add users or groups as owners of many files at once?
  - id: DocumentsPublicService_BulkRemoveFileOwners
    intent: Remove owners from several files
    question: How do I take users or groups off several files without deleting the files?
  - id: DocumentsPublicService_BulkUpdateFileOwners
    intent: Replace owners of several files
    question: How do I replace the owners of many files in one call?
  - id: DocumentsPublicService_GetFolderChildren
    intent: List files and folders in a folder
    question: What files and folders are inside a Documents folder?
  - id: DocumentsPublicService_LinkFiles
    intent: Link files to assets or other areas
    question: How do I link documents to an asset or other platform entity?
  - id: DocumentsPublicService_MoveItem
    intent: Move a file or folder
    question: How do I move a file or folder to another folder?
  phrasing_ops: 10
  slug: safetyculture-documents-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Groups API from SafetyCulture — 7 operation(s) for groups.
  name: SafetyCulture Groups API
  phrasing_intents:
  - id: OrganisationService_GetUserGroups
    intent: List the groups a user belongs to
    question: Which groups is a particular user a member of?
  - id: OrganisationService_BulkDeleteGroups
    intent: Delete several groups at once
    question: Can I delete multiple groups in one request?
  - id: ThePubService_ListGroups
    intent: List all groups
    question: What groups exist in the system?
  - id: ThePubService_CreateGroup
    intent: Create a group
    question: How do I create a new group?
  - id: ThePubService_ListUsersInGroup
    intent: List users in a group
    question: Who are the members of a group?
  - id: ThePubService_AddNewUserToGroup
    intent: Add a user to a group
    question: How do I add a user to a group?
  - id: ThePubService_RemoveUser
    intent: Remove a user from a group
    question: How do I take a user out of a group?
  - id: ThePubService_GetUserGroups
    intent: List the groups and organizations a user belongs to
    question: Which groups and organizations does the signed-in user belong to?
  phrasing_ops: 8
  slug: safetyculture-groups-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Heads Up API from SafetyCulture — 5 operation(s) for heads up.
  name: SafetyCulture Heads Up API
  phrasing_intents:
  - id: HeadsUpService_GetHeadsUp
    intent: Get a Heads Up announcement
    question: How do I read the text of a Heads Up announcement?
  - id: HeadsUpService_GetHeadsUpCompletionCounts
    intent: Get completion counts for a Heads Up
    question: How many people have read a particular Heads Up?
  - id: HeadsUpService_GetHeadsUpMessages
    intent: Get comments on a Heads Up
    question: What comments have been left on a Heads Up announcement?
  - id: HeadsUpService_ListHeadsUpManage
    intent: List Heads Up announcements
    question: Which Heads Up announcements exist?
  - id: HeadsUpService_ListHeadsUpUsers
    intent: List users who received a Heads Up
    question: Who has been sent a particular Heads Up?
  phrasing_ops: 5
  slug: safetyculture-heads-up-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Inspections API from SafetyCulture — 26 operation(s) for inspections.
  name: SafetyCulture Inspections API
  phrasing_intents:
  - id: ThePubService_StartInspection
    intent: Start an inspection from a template
    question: How do I start a new inspection from a template?
  - id: ThePubService_SearchInspections
    intent: Search modified inspections
    question: Which inspections were modified after a certain date?
  - id: ThePubService_GetInspection
    intent: Get an inspection (legacy)
    question: Can I fetch an inspection by its ID using the older endpoint?
  - id: ThePubService_UpdateInspection
    intent: Update an inspection
    question: How do I edit an inspection's title page or items?
  - id: ThePubService_GetInspectionDeepLink
    intent: Generate a deep link to an inspection
    question: How do I get a mobile link to an inspection?
  - id: ThePubService_GetInspectionMedia
    intent: Retrieve an inspection's media
    question: How do I download a photo or video from an inspection?
  - id: ThePubService_ShareInspection
    intent: Share an inspection
    question: How do I share an inspection with other users or groups?
  - id: ThePubService_GetInspectionWebReportLink
    intent: Get a web report link for an inspection
    question: How do I get a shareable web link to an inspection's report?
  phrasing_ops: 32
  slug: safetyculture-inspections-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Investigations API from SafetyCulture — 27 operation(s) for investigations.
  name: SafetyCulture Investigations API
  phrasing_intents:
  - id: InvestigationsService_ListCategories
    intent: List incident investigation categories
    question: What categories are available for incident investigations?
  - id: InvestigationsService_CreateCategory
    intent: Create an investigation category
    question: How do I add a new category for incident investigations?
  - id: InvestigationsService_DeleteCategory
    intent: Delete an investigation category
    question: How do I remove an investigation category?
  - id: InvestigationsService_UpdateCategory
    intent: Update an investigation category
    question: Can I rename an existing investigation category?
  - id: InvestigationsService_CloneCategory
    intent: Clone an investigation category
    question: Can I copy an investigation category to start a new one?
  - id: InvestigationsService_ListCategoryDetailFields
    intent: List detail fields of an investigation category
    question: What detail fields belong to an investigation category?
  - id: InvestigationsService_SetCategoryDetailFields
    intent: Set the detail fields of an investigation category
    question: How do I change which detail fields an investigation category uses?
  - id: InvestigationsService_CreateDetailField
    intent: Create a detail field for investigations
    question: How do I add a new custom field to incident investigations?
  phrasing_ops: 38
  slug: safetyculture-investigations-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Issues API from SafetyCulture — 24 operation(s) for issues.
  name: SafetyCulture Issues API
  phrasing_intents:
  - id: CustomerConfigurationService_GetCategories
    intent: List issue categories
    question: What issue categories exist for reporting incidents?
  - id: IncidentsService_GetIncidentById
    intent: Get an issue by its ID
    question: How do I look up an incident by its ID?
  - id: IncidentsService_CreateIncident
    intent: Report an incident (legacy)
    question: How do I report a new incident through the legacy create endpoint?
  - id: IncidentsService_DeleteIncidents
    intent: Delete incidents
    question: How do I delete several incidents at once?
  - id: IncidentsService_GetIncidents
    intent: List issues
    question: How do I list all the incidents in my organization?
  - id: IncidentsService_GetIncidentsCount
    intent: Count incidents
    question: How many incidents exist in total?
  - id: IncidentsService_SubmitIncident
    intent: Report an incident
    question: How do I report an incident from a mobile app or QR code?
  - id: IncidentsService_GetIncident
    intent: Get a legacy issue by ID
    question: How do I fetch an issue using the older incidents endpoint?
  phrasing_ops: 24
  slug: safetyculture-issues-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Lone Worker API from SafetyCulture — 2 operation(s) for lone worker.
  name: SafetyCulture Lone Worker API
  phrasing_intents:
  - id: JobsService_GetJobs
    intent: List lone worker jobs
    question: Which lone worker jobs are active right now?
  - id: JobsService_GetJobEvents
    intent: Get events for a lone worker job
    question: What happened during a lone worker job, like check-ins and panics?
  phrasing_ops: 2
  slug: safetyculture-lone-worker-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Media API from SafetyCulture — 1 operation(s) for media.
  name: SafetyCulture Media API
  phrasing_intents:
  - id: MediaService_GetDownloadSignedURL
    intent: Get a signed URL to download media
    question: How do I download a photo or video from a safety inspection?
  phrasing_ops: 1
  slug: safetyculture-media-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The OSHA API from SafetyCulture — 8 operation(s) for osha.
  name: SafetyCulture OSHA API
  phrasing_intents:
  - id: OSHAService_ListCases
    intent: List OSHA injury cases
    question: How do I pull OSHA injury cases for a year?
  - id: OSHAService_CreateCase
    intent: File an OSHA injury case
    question: How do I report a fatality to OSHA?
  - id: OSHAService_UpdateCase
    intent: Update an OSHA injury case
    question: Can I correct an OSHA case after filing?
  - id: OSHAService_GetCase
    intent: Get an OSHA injury case
    question: What details are on a specific OSHA case?
  - id: OSHAService_DeleteCase
    intent: Delete an OSHA injury case
    question: Can I remove an OSHA case I filed by mistake?
  - id: OSHAService_ListEstablishments
    intent: Search OSHA establishments
    question: How do I find OSHA establishments by name or city?
  - id: OSHAService_CreateEstablishment
    intent: Add an OSHA establishment
    question: How do I register a company for OSHA injury reporting?
  - id: OSHAService_UpdateEstablishment
    intent: Update an OSHA establishment
    question: Can I change the address of an OSHA establishment?
  phrasing_ops: 14
  slug: safetyculture-osha-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Response Sets API from SafetyCulture — 5 operation(s) for response sets.
  name: SafetyCulture Response Sets API
  phrasing_intents:
  - id: ThePubService_CreateGlobalResponseSet
    intent: Create a global response set
    question: How do I create a reusable set of responses for audits?
  - id: ThePubService_ListAllGlobalResponseSets
    intent: List global response sets
    question: Which global response sets exist?
  - id: ThePubService_GetGlobalResponseSet
    intent: Get a global response set
    question: What responses are in a particular global response set?
  - id: ThePubService_DeleteGlobalResponseSet
    intent: Delete a global response set
    question: How do I delete a global response set?
  - id: ThePubService_UpdateGlobalResponseSet
    intent: Update a global response set
    question: How do I rename a global response set?
  - id: ThePubService_CreateGRSResponse
    intent: Add a response to a global response set
    question: How do I add a new response to a global response set?
  - id: ThePubService_DeleteGRSResponse
    intent: Remove a response from a global response set
    question: How do I remove a response from a global response set?
  - id: ThePubService_UpdateGRSResponse
    intent: Update a response in a global response set
    question: How do I change an existing response in a global response set?
  phrasing_ops: 8
  slug: safetyculture-response-sets-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Roles API from SafetyCulture — 3 operation(s) for roles.
  name: SafetyCulture Roles API
  phrasing_intents:
  - id: RolesService_CreateRole
    intent: Create a role with permissions
    question: How do I create a role scoped to specific structure types?
  - id: RolesService_UpdateRole
    intent: Replace an existing role's definition
    question: How do I overwrite an existing role's name, description and structure type scope?
  - id: RolesService_GetRole
    intent: Get a role and its user count
    question: How many users hold a given role?
  phrasing_ops: 3
  slug: safetyculture-roles-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Schedules API from SafetyCulture — 12 operation(s) for schedules.
  name: SafetyCulture Schedules API
  phrasing_intents:
  - id: SchedulingService_ListScheduleTargets
    intent: List the sites or assets a schedule targets
    question: Which sites and assets does a schedule apply to?
  - id: SchedulingService_CreateNewSchedule
    intent: Create a recurring schedule
    question: How do I create a schedule that runs on a recurrence?
  - id: SchedulingService_DeleteSchedule
    intent: Delete a schedule
    question: Can I permanently delete a schedule?
  - id: SchedulingService_EndSchedule
    intent: End a schedule so it stops generating occurrences
    question: How do I stop a schedule from creating new occurrences?
  - id: SchedulingService_PauseSchedule
    intent: Pause a schedule
    question: How do I temporarily stop a schedule without deleting it?
  - id: SchedulingService_ResumeSchedule
    intent: Resume a paused schedule
    question: How do I restart a schedule that was paused?
  - id: SchedulingService_GetSchedule
    intent: Get a schedule's configuration
    question: What recurrence and assignees does a schedule have?
  - id: SchedulingService_ListScheduleAccess
    intent: List who has access to a schedule
    question: Which authorization rules apply to a schedule?
  phrasing_ops: 12
  slug: safetyculture-schedules-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Schedules (legacy) API from SafetyCulture — 2 operation(s) for schedules (legacy).
  name: SafetyCulture Schedules (legacy) API
  phrasing_intents:
  - id: SchedulesService_CreateScheduleItem
    intent: Create a recurring inspection schedule
    question: How do I schedule a recurring inspection for a document?
  - id: SchedulesService_ListScheduleItems
    intent: List recurring inspection schedules
    question: Which recurring inspection schedules are set up for my locations?
  - id: SchedulesService_UpdateScheduleItem
    intent: Update a recurring inspection schedule
    question: How do I change the recurrence of an existing schedule?
  - id: SchedulesService_DeleteScheduleItem
    intent: Delete a recurring inspection schedule
    question: How do I remove a recurring schedule?
  phrasing_ops: 4
  slug: safetyculture-schedules-legacy-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Sensors API from SafetyCulture — 7 operation(s) for sensors.
  name: SafetyCulture Sensors API
  phrasing_intents:
  - id: SensorsService_DeprovisionSensor
    intent: De-provision a sensor
    question: How do I de-provision a sensor that is no longer needed?
  - id: SensorsService_IngestSensorReadings
    intent: Ingest sensor readings
    question: How do I send sensor readings into the sensors API?
  - id: SensorsService_ListSensors
    intent: List sensors
    question: Which sensors are provisioned in my SafetyCulture site?
  - id: SensorsService_ProvisionSensor
    intent: Provision a sensor
    question: How do I provision a new sensor for a device?
  - id: SensorsService_GetSensorId
    intent: Get a sensor's ID from its device
    question: What sensor ID corresponds to a given device ID?
  - id: SensorsService_GetSensor
    intent: Get a sensor's details
    question: What are the details of a provisioned sensor?
  - id: SensorsService_GetSensorLatestReadings
    intent: Get a sensor's latest readings
    question: What is the most recent reading from a sensor?
  phrasing_ops: 7
  slug: safetyculture-sensors-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Structures API from SafetyCulture — 11 operation(s) for structures.
  name: SafetyCulture Structures API
  phrasing_intents:
  - id: StructuresFieldsService_ListFields
    intent: List structure fields
    question: Which fields are defined for a structure type?
  - id: StructureMembershipService_AddUsersToRole
    intent: Assign users to a role
    question: How do I give a user a role on specific structures?
  - id: StructureMembershipService_ListUsersByRole
    intent: List users assigned to a role
    question: Who holds a given role across my structures?
  - id: StructuresService_CreateStructure
    intent: Create a structure
    question: How do I add a new site or group to my hierarchy?
  - id: StructuresService_SearchStructures
    intent: Search structures of one type
    question: How do I find sites or groups by name?
  - id: StructuresService_GetStructureProfile
    intent: Get a structure with its ancestors and fields
    question: What are the ancestors and field values of a structure?
  - id: StructuresService_UpdateStructure
    intent: Replace a structure's name and fields
    question: How do I rename a structure and clear fields I leave out?
  - id: StructureMembershipService_AddUsersToStructure
    intent: Add users as direct members of a structure
    question: How do I add people directly to a structure?
  phrasing_ops: 12
  slug: safetyculture-structures-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Templates API from SafetyCulture — 7 operation(s) for templates.
  name: SafetyCulture Templates API
  phrasing_intents:
  - id: TemplateService_GetTemplateDefinition
    intent: Get a template's structure
    question: What does a template's item hierarchy and column IDs look like?
  - id: TemplateService_GetTemplateDraft
    intent: Get a template's draft
    question: How do I see the unpublished changes to a template?
  - id: TemplateService_DiscardTemplateDraft
    intent: Discard a template's draft
    question: How do I throw away a template's unpublished changes?
  - id: TemplateService_CreateTemplateDraft
    intent: Open a template for editing
    question: How do I open a published template so I can edit it?
  - id: TemplateService_UpdateTemplateDraft
    intent: Apply changes to a template draft
    question: How do I add or remove items from a template's draft?
  - id: TemplateService_PublishTemplate
    intent: Publish a template draft
    question: How do I make my template changes live to users?
  - id: ThePubService_SearchTemplates
    intent: Search modified templates
    question: Which templates have been modified since a certain date?
  - id: TemplatesService_GetTemplateByInspectionID
    intent: Get the template behind an inspection
    question: Which template was used to create a given inspection?
  phrasing_ops: 12
  slug: safetyculture-templates-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Training API from SafetyCulture — 24 operation(s) for training.
  name: SafetyCulture Training API
  phrasing_intents:
  - id: TrainingAnalyticsService_GetCourseStatistics
    intent: Get course statistics for the org
    question: What are the completion and pass rates for each course in my organization?
  - id: TrainingAnalyticsService_GetLessonAttempts
    intent: Get lesson attempts across the org
    question: How many times has each lesson been attempted across the organization?
  - id: TrainingAnalyticsService_GetLessonProgressEvents
    intent: Get lesson progress events
    question: What progress events have been recorded for a course's lessons?
  - id: TrainingAnalyticsService_GetLessonStatistics
    intent: Get lesson statistics for the org
    question: What are the completion and attempt counts for each lesson in my organization?
  - id: TrainingAnalyticsService_GetRapidRefreshAnswers
    intent: Get rapid refresh answers
    question: What did users answer on the rapid refresh slides?
  - id: TrainingAnalyticsService_GetSlideStatistics
    intent: Get slide statistics across the organization
    question: What engagement statistics are there for every training slide across the company?
  - id: TrainingAnalyticsService_GetSurveyAnswers
    intent: Get survey answers across the org
    question: What did users answer on training surveys?
  - id: TrainingAnalyticsService_GetSurveyQuestionDefinitions
    intent: Get survey question definitions
    question: What questions are on the training surveys?
  phrasing_ops: 24
  slug: safetyculture-training-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Users API from SafetyCulture — 14 operation(s) for users.
  name: SafetyCulture Users API
  phrasing_intents:
  - id: PermissionsService_AssignPermissionSet
    intent: Assign users to a permission set
    question: How do I give a user a permission set?
  - id: PermissionsService_GetPermissionSet
    intent: Get a permission set
    question: What permissions does a permission set grant?
  - id: PermissionsService_ListPermissionSets
    intent: List permission sets
    question: Which permission sets exist in my org?
  - id: ThePubService_AddUser
    intent: Create a user (legacy)
    question: How do I add a new user to the org?
  - id: ThePubService_SearchUsers
    intent: Find a user by email (legacy)
    question: How do I look up a user by email?
  - id: UserFieldService_CreateField
    intent: Create a custom user field
    question: How do I add a custom field to user profiles?
  - id: UserFieldService_ListFields
    intent: List custom user fields
    question: Which custom fields are defined on user profiles?
  - id: UserFieldService_DeleteField
    intent: Delete a custom user field
    question: How do I remove a custom user field?
  phrasing_ops: 17
  slug: safetyculture-users-api
- baseURL: https://api.safetyculture.io
  baseurl_source: declared
  description: The Webhooks API from SafetyCulture — 3 operation(s) for webhooks.
  name: SafetyCulture Webhooks API
  phrasing_intents:
  - id: WebhooksService_GetToken
    intent: Get the webhook signature secret
    question: How do I get the secret used to verify webhook signatures?
  - id: WebhooksService_GenerateToken
    intent: Regenerate the webhook signature secret
    question: Can I rotate the webhook signature secret?
  - id: WebhooksService_ListWebhooks
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: WebhooksService_CreateWebhook
    intent: Create a webhook
    question: How do I send SafetyCulture events to my own endpoint?
  - id: WebhooksService_GetWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook use?
  - id: WebhooksService_DeleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: WebhooksService_UpdateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  phrasing_ops: 7
  slug: safetyculture-webhooks-api
artifact_total: 108
asyncapis:
- description: ''
  name: Safetyculture Webhooks
  slug: safetyculture-webhooks
common:
- group: other
  href: https://artifacts.apis.io/safetyculture/capabilities/safetyculture-capability-edges.yml
  title: SafetyCulture Business Capability Map
  type: CapabilityMap
  url: capabilities/safetyculture-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/safetyculture/plans/safetyculture-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safetyculture-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/safetyculture/agentic-access/safetyculture-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/safetyculture-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/rules/safetyculture-rules.yml
  title: ''
  type: Spectral
  url: rules/safetyculture-rules.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/json-ld/safetyculture-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/safetyculture-context.jsonld
- group: design
  href: https://artifacts.apis.io/safetyculture/vocabulary/safetyculture-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/safetyculture-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/data-model/safetyculture-data-model.yml
  title: ''
  type: DataModel
  url: data-model/safetyculture-data-model.yml
- group: operate
  href: https://artifacts.apis.io/safetyculture/lifecycle/safetyculture-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/safetyculture-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/errors/safetyculture-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/safetyculture-problem-types.yml
- group: other
  href: https://artifacts.apis.io/safetyculture/hosts/safetyculture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safetyculture-hosts.yml
- group: other
  href: https://artifacts.apis.io/safetyculture/vendors/safetyculture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/safetyculture-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://safetyculture.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.safetyculture.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.safetyculture.com
- group: docs
  title: ''
  type: APIReference
  url: https://developer.safetyculture.com/reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.safetyculture.com/reference/getting-started
- group: company
  title: ''
  type: Blog
  url: https://safetyculture.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://safetyculture.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.safetyculture.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safetyculture.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safetyculture.com/legal/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://safetyculture.com/partner-program/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SafetyCulture
- group: operate
  title: ''
  type: StatusPage
  url: https://status.safetyculture.com
- group: auth
  href: https://artifacts.apis.io/safetyculture/authentication/safetyculture-authentication.yml
  title: ''
  type: Authentication
  url: authentication/safetyculture-authentication.yml
- group: agent
  href: https://artifacts.apis.io/safetyculture/llms/safetyculture-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safetyculture-llms.txt
- group: agent
  href: https://artifacts.apis.io/safetyculture/well-known/safetyculture-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safetyculture-well-known.yml
- group: auth
  href: https://artifacts.apis.io/safetyculture/well-known/safetyculture-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safetyculture-security.txt
- group: operate
  href: https://artifacts.apis.io/safetyculture/rate-limits/safetyculture-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/safetyculture-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/asyncapi/safetyculture-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/safetyculture-webhooks.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/conventions/safetyculture-conventions.yml
  title: ''
  type: Conventions
  url: conventions/safetyculture-conventions.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/lifecycle/safetyculture-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/safetyculture-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/safetyculture/conformance/safetyculture-conformance.yml
  title: ''
  type: Conformance
  url: conformance/safetyculture-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://safetyculture.com/security
- group: build
  href: https://artifacts.apis.io/safetyculture/packages/safetyculture-packages.yml
  title: ''
  type: Packages
  url: packages/safetyculture-packages.yml
- group: build
  href: https://artifacts.apis.io/safetyculture/packages/safetyculture-packages.yml
  title: ''
  type: SDKs
  url: packages/safetyculture-packages.yml
- group: build
  href: https://artifacts.apis.io/safetyculture/cli/safetyculture-cli.yml
  title: ''
  type: CLI
  url: cli/safetyculture-cli.yml
- group: agent
  href: https://artifacts.apis.io/safetyculture/mcp/safetyculture-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/safetyculture-mcp.yml
- group: agent
  href: https://artifacts.apis.io/safetyculture/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/safetyculture/security/safetyculture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safetyculture-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/safetyculture/security/safetyculture-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safetyculture-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://safetyculture.com/security
- group: auth
  href: https://artifacts.apis.io/safetyculture/security/safetyculture-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safetyculture-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/safetyculture/terms/safetyculture-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/safetyculture-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/safetyculture/privacy/safetyculture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/safetyculture-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/safetyculture/compliance/safetyculture-compliance.yml
  title: ''
  type: Attestations
  url: compliance/safetyculture-compliance.yml
- group: other
  href: https://artifacts.apis.io/safetyculture/eligibility/safetyculture-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/safetyculture-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/safetyculture/ai-preferences/safetyculture-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/safetyculture-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/safetyculture/data-license/safetyculture-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/safetyculture-data-license.yml
created: '2026-07-17'
description: SafetyCulture (formerly iAuditor) is a workplace operations and safety platform used by frontline teams to run inspections, capture and track issues, assign corrective actions, manage assets and sites, deliver training, and provision users. Its public REST API at https://api.safetyculture.io exposes more than 380 documented operations across inspections, templates, assets, actions, issues, users, groups, schedules, training, credentials, and webhooks, secured with bearer API tokens (service-user and personal). Near real-time webhooks stream a rich catalog of inspection, action, incident, media, and training events, and SCIM 2.0 supports user provisioning via Microsoft Entra ID and Okta.
finops:
- has_sources: true
  method: derived
  name: SafetyCulture Finops
  primary_unit: seat
  service_category: ''
  slug: safetyculture-finops
  template: false
image: https://safetyculture.com/favicon.ico
json_schemas:
- name: BulkDeleteGroupsResponse contains the result of calling BulkDeleteGroups
  property_count: 1
  slug: safetyculture-s12-accounts-organisation-v1-bulk-delete-groups-response
- name: GetHeadsUpCompletionCountsResponse
  property_count: 4
  slug: safetyculture-s12-announcements-v1-get-heads-up-completion-counts-response
- name: HeadsUpResponse
  property_count: 1
  slug: safetyculture-s12-announcements-v1-heads-up-response
- name: ListHeadsUpManageRequest
  property_count: 6
  slug: safetyculture-s12-announcements-v1-list-heads-up-manage-request
- name: ListHeadsUpManageResponse
  property_count: 3
  slug: safetyculture-s12-announcements-v1-list-heads-up-manage-response
- name: ListHeadsUpUsersRequest
  property_count: 7
  slug: safetyculture-s12-announcements-v1-list-heads-up-users-request
- name: ListHeadsUpUsersResponse
  property_count: 2
  slug: safetyculture-s12-announcements-v1-list-heads-up-users-response
- name: BulkUpdateAssetsResponse
  property_count: 4
  slug: safetyculture-s12-assets-v1-bulk-update-assets-response
- name: UpdateField
  property_count: 2
  slug: safetyculture-s12-assets-v1-fields-service-update-field-body
- name: ListAssetsMaintenanceDetailsRequest
  property_count: 6
  slug: safetyculture-s12-assets-v1-list-assets-maintenance-details-request
- name: LookupAssetsByFieldRequest
  property_count: 6
  slug: safetyculture-s12-assets-v1-lookup-assets-by-field-request
- name: UpdatePlanRequest
  property_count: 2
  slug: safetyculture-s12-assets-v1-maintenance-service-update-plan-body
- name: UpdateStatusGroupRequest
  property_count: 3
  slug: safetyculture-s12-assets-v1-status-groups-service-update-status-group-body
- name: s12.contractors.v1.ListCompanyDocumentsRequest
  property_count: 7
  slug: safetyculture-s12-contractors-v1-list-company-documents-request
- name: s12.contractors.v1.ListCompanyDocumentsResponse
  property_count: 4
  slug: safetyculture-s12-contractors-v1-list-company-documents-response
- name: s12.contractors.v1.ListCompanyUserMetadataRequest
  property_count: 6
  slug: safetyculture-s12-contractors-v1-list-company-user-metadata-request
- name: s12.contractors.v1.ListContractorCompaniesRequest
  property_count: 7
  slug: safetyculture-s12-contractors-v1-list-contractor-companies-request
- name: s12.contractors.v1.ListContractorCompaniesResponse
  property_count: 4
  slug: safetyculture-s12-contractors-v1-list-contractor-companies-response
- name: s12.contractors.v1.UpdateContractorCompanyRequest
  property_count: 4
  slug: safetyculture-s12-contractors-v1-update-contractor-company-request
- name: CreateFolderRequest
  property_count: 5
  slug: safetyculture-s12-directory-v1-create-folder-request
- name: GetFolderResponse
  property_count: 5
  slug: safetyculture-s12-directory-v1-get-folder-response
- name: GetFoldersResponse
  property_count: 4
  slug: safetyculture-s12-directory-v1-get-folders-response
- name: RemoveUsersAssociationResponse
  property_count: 2
  slug: safetyculture-s12-directory-v1-remove-users-association-response
- name: SearchFoldersRequest
  property_count: 12
  slug: safetyculture-s12-directory-v1-search-folders-request
- name: SearchFoldersResponse
  property_count: 4
  slug: safetyculture-s12-directory-v1-search-folders-response
- name: s12.documents.v1.BulkAddFileOwnersRequest
  property_count: 3
  slug: safetyculture-s12-documents-v1-bulk-add-file-owners-request
- name: s12.documents.v1.BulkRemoveFileOwnersRequest
  property_count: 3
  slug: safetyculture-s12-documents-v1-bulk-remove-file-owners-request
- name: s12.documents.v1.BulkUpdateFileOwnersRequest
  property_count: 3
  slug: safetyculture-s12-documents-v1-bulk-update-file-owners-request
- name: Request to create a file in the specified folder
  property_count: 6
  slug: safetyculture-s12-documents-v1-create-file-request
- name: Request to update the file with the specified ID
  property_count: 7
  slug: safetyculture-s12-documents-v1-documents-public-service-update-file-body
- name: s12.documents.v1.SearchItemsRequest
  property_count: 7
  slug: safetyculture-s12-documents-v1-search-items-request
- name: s12.incidents.v1.CreateCaseRequest
  property_count: 35
  slug: safetyculture-s12-incidents-v1-create-case-request
- name: s12.incidents.v1.OSHAService.UpdateCaseBody
  property_count: 2
  slug: safetyculture-s12-incidents-v1-oshaservice-update-case-body
- name: Response for GetInstallation
  property_count: 4
  slug: safetyculture-s12-integrations-app-v1-get-installation-response
- name: Response for ListApplications
  property_count: 2
  slug: safetyculture-s12-integrations-app-v1-list-applications-response
- name: Response for ListInstallations
  property_count: 2
  slug: safetyculture-s12-integrations-app-v1-list-installations-response
- name: Request for UpdateApplication
  property_count: 2
  slug: safetyculture-s12-integrations-app-v1-partner-integration-service-update-application-body
- name: Request for updating the configuration
  property_count: 1
  slug: safetyculture-s12-integrations-app-v1-partner-integration-service-update-configuration-body
- name: Request for RegisterApplication
  property_count: 2
  slug: safetyculture-s12-integrations-app-v1-register-application-request
- name: UpdateScheduleItem
  property_count: 20
  slug: safetyculture-s12-schedules-v1-update-schedule-item
- name: FeedScheduleAssigneesResponse
  property_count: 2
  slug: safetyculture-s12-scheduling-feed-v1-feed-schedule-assignees-response
- name: FeedScheduleOccurrencesResponse
  property_count: 2
  slug: safetyculture-s12-scheduling-feed-v1-feed-schedule-occurrences-response
- name: FeedSchedulesResponse
  property_count: 3
  slug: safetyculture-s12-scheduling-feed-v1-feed-schedules-response
- name: CreateActionRequest represents the parameters to `CreateAction`
  property_count: 18
  slug: safetyculture-s12-tasks-v1-create-action-request
- name: CreateIncidentRequest represents the parameters to `CreateIncident`
  property_count: 14
  slug: safetyculture-s12-tasks-v1-create-incident-request
- name: SubmitIncidentRequest represents the incident submitted by a contributor
  property_count: 19
  slug: safetyculture-s12-tasks-v1-submit-incident-request
- name: CreateGroupResponse
  property_count: 2
  slug: safetyculture-s12-thepub-v1-create-group-response
- name: FeedIssueTimelineItemsResponse
  property_count: 2
  slug: safetyculture-s12-thepub-v1-feed-issue-timeline-items-response
- name: FeedScheduleOccurrencesResponse
  property_count: 2
  slug: safetyculture-s12-thepub-v1-feed-schedule-occurrences-response
- name: FeedTemplatePermissionsResponse
  property_count: 2
  slug: safetyculture-s12-thepub-v1-feed-template-permissions-response
- name: GetUserGroupsResponse
  property_count: 1
  slug: safetyculture-s12-thepub-v1-get-user-groups-response
- name: ListGroupsResponse
  property_count: 1
  slug: safetyculture-s12-thepub-v1-list-groups-response
- name: ListUsersInGroupResponse
  property_count: 4
  slug: safetyculture-s12-thepub-v1-list-users-in-group-response
- name: AddNewUserToGroupRequest
  property_count: 1
  slug: safetyculture-s12-thepub-v1-the-pub-service-add-new-user-to-group-body
- name: s12.userdocuments.v1.AddDocumentVersionForUserRequest
  property_count: 5
  slug: safetyculture-s12-userdocuments-v1-add-document-version-for-user-request
- name: s12.userdocuments.v1.GetDocumentsRequest
  property_count: 6
  slug: safetyculture-s12-userdocuments-v1-get-documents-request
- name: s12.userdocuments.v1.GetDocumentsResponse
  property_count: 4
  slug: safetyculture-s12-userdocuments-v1-get-documents-response
- name: s12.userdocuments.v1.ListDocumentTypesResponse
  property_count: 2
  slug: safetyculture-s12-userdocuments-v1-list-document-types-response
- name: s12.userdocuments.v1.UpdateDocumentTypeRequest
  property_count: 2
  slug: safetyculture-s12-userdocuments-v1-update-document-type-request
- name: s12.userdocuments.v1.UpdateDocumentVersionForUserRequest
  property_count: 5
  slug: safetyculture-s12-userdocuments-v1-update-document-version-for-user-request
- name: s12.users.v1.CreateOrUpdateUsersRequest
  property_count: 3
  slug: safetyculture-s12-users-v1-create-or-update-users-request
- name: s12.users.v1.CreateOrUpdateUsersResponse
  property_count: 2
  slug: safetyculture-s12-users-v1-create-or-update-users-response
- name: s12.users.v1.GetCreateOrUpdateUsersJobResponse
  property_count: 3
  slug: safetyculture-s12-users-v1-get-create-or-update-users-job-response
- name: s12.users.v1.InitCreateOrUpdateUsersJobRequest
  property_count: 2
  slug: safetyculture-s12-users-v1-init-create-or-update-users-job-request
- name: s12.users.v1.InitCreateOrUpdateUsersJobResponse
  property_count: 2
  slug: safetyculture-s12-users-v1-init-create-or-update-users-job-response
- name: s12.users.v1.UsersService.StartCreateOrUpdateUsersJobBody
  property_count: 3
  slug: safetyculture-s12-users-v1-users-service-start-create-or-update-users-job-body
jsonld:
- class_count: 120
  name: Safetyculture Context
  property_count: 157
  slug: safetyculture-context
layout: provider
modified: '2026-07-21'
name: SafetyCulture
nav: Providers
network: true
overview: 'SafetyCulture publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Actions API, Apps API, Assets API, and 24 more. Tagged areas include Company, Business Applications, Safety, Inspection, and Workplace Operations.


  The SafetyCulture catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SafetyCulture''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, support, and 42 more developer resources.'
plans:
- name: SafetyCulture Plans Pricing
  plan_count: 5
  slug: safetyculture-plans-pricing
- name: SafetyCulture Price Estimates
  plan_count: 0
  slug: safetyculture-price-estimates
random_paper: 24
rate_limits:
- limit_count: 6
  name: SafetyCulture Rate Limits
  slug: safetyculture-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: SafetyCulture API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: safetyculture-rules
score:
  band: exemplar
  composite: 70.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 63.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.42
  coverage:
    artifact_dirs: 43
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 75.7
    developer_ergonomics: 66.9
    discoverability: 73.2
    operational_transparency: 61.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 70.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/safetyculture/safetyculture-2026-08-17T081708.png
security:
- kind: authentication
  name: SafetyCulture Authentication
  slug: safetyculture-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SafetyCulture Domain Security
  slug: safetyculture-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SafetyCulture Vulnerability Disclosure
  slug: safetyculture-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SafetyCulture Trust Center
  slug: safetyculture-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Capture and track an issue
  slug: safetyculture-capture-and-track-issue
  url: https://artifacts.apis.io/safetyculture/skills/safetyculture-capture-and-track-issue.md
- name: Provision users and groups
  slug: safetyculture-provision-users-and-groups
  url: https://artifacts.apis.io/safetyculture/skills/safetyculture-provision-users-and-groups.md
- name: Subscribe to SafetyCulture events with webhooks
  slug: safetyculture-subscribe-to-events
  url: https://artifacts.apis.io/safetyculture/skills/safetyculture-subscribe-to-events.md
slug: safetyculture
tags:
- Company
- Business Applications
- Safety
- Inspection
- Workplace Operations
- EHS
- Compliance
- Training
- Field Service Management
- Webhook
- Australia
website: https://safetyculture.com
---
