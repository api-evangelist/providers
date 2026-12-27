---
access_model:
  confidence: high
  label: Enterprise · Sales-gated · Public docs and specs
  onboarding: unknown
  pricing: enterprise
  public: true
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 228
  human_in_the_loop: 14
  name: Everbridge Agentic Access
  operation_count: 485
  slug: everbridge-agentic-access
  summary_line: 485 operations · 228 acting · 14 human-in-the-loop
api_count: 14
apis:
- description: The Everbridge iPaaS (Integration Platform as a Service) surface lets IT organizations build integrations with monitoring and service management tools — APM, NPM, ITOM, SIEM, DevOps and ITSM systems —
  name: Everbridge iPaaS API
  slug: everbridge-ipaas-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset association definition operations
  name: Everbridge Asset Association Definition API
  phrasing_intents:
  - id: EBAMListAssetAssociationDefinitions
    intent: List asset association definitions
    question: What asset associations are defined for my organization?
  - id: EBAMCreateAssetAssociationDefinition
    intent: Create an asset association definition
    question: How do I define a new way assets can be associated?
  - id: EBAMGetAssetAssociationDefinitions
    intent: Get an asset association definition
    question: What type does a particular asset association definition define?
  - id: EBAMUpdateAssetAssociationDefinitionById
    intent: Update an asset association definition
    question: Can I rename an existing asset association definition?
  - id: EBAMDeleteAssetAssociationDefinitionById
    intent: Delete an asset association definition
    question: How do I remove an asset association definition?
  - id: EBAMGetLinkedAsset
    intent: Get the asset an association definition points to
    question: Which asset is a given association definition linked to?
  - id: EBAMGetAssetAssociationDefinitionByName
    intent: Find an asset association definition by name
    question: How do I find an asset association definition by its name?
  phrasing_ops: 7
  slug: everbridge-asset-association-definition-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset licensed limit stats
  name: Everbridge Asset License Limit Stats API
  phrasing_intents:
  - id: EBSAMGetAssetLicenseLimitStats
    intent: Get asset license limit stats
    question: How close am I to my asset license limit?
  phrasing_ops: 1
  slug: everbridge-asset-license-limit-stats-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset type template management operations
  name: Everbridge Asset Type Templates API
  phrasing_intents:
  - id: EBSAMListAssetTypeTemplates
    intent: List asset type templates
    question: What asset type templates are available in my organization?
  - id: EBSAMGetAssetTypeTemplate
    intent: Get an asset type template
    question: What fields does a specific asset type template define?
  phrasing_ops: 2
  slug: everbridge-asset-type-templates-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset type management operations
  name: Everbridge Asset Types API
  phrasing_intents:
  - id: EBSAMListAssetTypes
    intent: List asset types
    question: What asset types are defined for my organization?
  - id: EBSAMCreateAssetType
    intent: Create an asset type
    question: How do I define a new asset type with its own icon and properties?
  - id: EBSAMGetAssetType
    intent: Get an asset type
    question: What properties does a given asset type have?
  - id: EBSAMUpdateAssetType
    intent: Update an asset type
    question: Can I change the property definitions of an asset type?
  - id: EBSAMDeleteAssetType
    intent: Delete an asset type
    question: How do I remove an asset type we no longer use?
  - id: EBSAMGetSCBuildingAssetType
    intent: Get the supply chain building asset type
    question: What properties does the supply chain building asset type have?
  - id: EBSAMIsLinkedToAsset
    intent: Check if a property definition value is used
    question: Is a given value of an asset property definition already linked to assets?
  - id: EBSAMListAssetPropertyNames
    intent: List asset property names
    question: Which property names are available for asset types?
  phrasing_ops: 11
  slug: everbridge-asset-types-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset upload batch management operations
  name: Everbridge Asset Upload Batches API
  phrasing_intents:
  - id: EBSAMListUploadAssetsBatches
    intent: List asset upload batches
    question: Which asset upload batches have been started in my organization?
  - id: EBSAMUploadAssetBatches
    intent: Upload an asset batch
    question: How do I bulk upload assets into Everbridge?
  - id: EBSAMGetUploadAssetBatch
    intent: Get an asset upload batch
    question: What is the status of a specific asset upload batch?
  - id: EBSAMUpdateUploadAssetBatch
    intent: Cancel an asset upload batch
    question: How do I cancel a batch upload that is still processing?
  phrasing_ops: 4
  slug: everbridge-asset-upload-batches-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset management operations
  name: Everbridge Assets API
  phrasing_intents:
  - id: EBSAMCreateAsset
    intent: Create an asset
    question: How do I add a new asset to my organization?
  - id: EBSAMListAssets
    intent: List assets of a type
    question: Which assets of a given type exist in my organization?
  - id: EBSAMSearchAssets
    intent: Search assets by criteria
    question: Can I search assets by name or external ID in a given asset type?
  - id: EBSAMGetAsset
    intent: Get an asset
    question: How do I look up one asset by its ID?
  - id: EBSAMUpdateAsset
    intent: Update an asset
    question: How do I change the name or category of an existing asset?
  - id: EBSAMDeleteAsset
    intent: Delete an asset
    question: How do I remove an asset from my organization?
  - id: EBSAMGetAssetByExternalId
    intent: Look up an asset by external ID
    question: How do I find an asset using its external ID?
  - id: EBSAMGetAssetByExternalIdPath
    intent: Look up an asset by external ID in the path
    question: Can I pass the external ID as a path variable to find an asset?
  phrasing_ops: 8
  slug: everbridge-assets-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Batch asset management operations
  name: Everbridge Assets Batch API
  phrasing_intents:
  - id: EBSAMUpdateBatchAssets
    intent: Update several assets in one request
    question: Can I update many assets in a single call?
  - id: EBSAMCreateBatchAssets
    intent: Create several assets in one request
    question: Can I create many assets at once?
  - id: EBSAMDeleteBatchAssets
    intent: Delete several assets in one request
    question: Can I delete many assets in a single call?
  phrasing_ops: 3
  slug: everbridge-assets-batch-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Asset Query Operations
  name: Everbridge Assets Query API
  phrasing_intents:
  - id: EBSAQAssetsStream
    intent: Stream assets matching a query
    question: Can I stream all assets in my organization that match a query?
  - id: EBSAQListAssets
    intent: Find assets of one asset type
    question: How do I find all assets of a specific asset type?
  - id: EBSAQListAssetsAcrossAssetTypes
    intent: Find assets across several asset types
    question: Can I search assets across multiple asset types at once?
  - id: EBSAQAssetsPolygonAggregation
    intent: Count assets inside a polygon
    question: How many assets fall within a given polygon?
  - id: EBSAQAssetsPagination
    intent: Paginate assets matching a query
    question: How do I page through assets that match a query?
  - id: EBSAQAssetsGeoGridAggregation
    intent: Count assets per geohash grid cell
    question: How do I count assets in each geohash grid cell?
  - id: EBSAQAssetsCount
    intent: Count assets matching a query
    question: How many assets match a given query?
  - id: EBSAQAssetsGeoBoundsAggregation
    intent: Get the bounding box of assets
    question: What is the geographic bounding box of all assets in an area?
  phrasing_ops: 11
  slug: everbridge-assets-query-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Attachment Management
  name: Everbridge Attachments API
  phrasing_intents:
  - id: EBSUploadAttachment
    intent: Upload a file to an organization
    question: How do I upload a file to an organization in Everbridge?
  - id: EBSGetAttachment
    intent: Get an uploaded file
    question: How do I download an uploaded file from an organization?
  phrasing_ops: 2
  slug: everbridge-attachments-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Audio Management
  name: Everbridge Audio API
  phrasing_intents:
  - id: EBSUploadAudio
    intent: Upload an audio file for notifications
    question: How do I upload a voice message for use in notifications?
  - id: EBSGetAudio
    intent: Get a notification audio file
    question: Can I download a notification audio file back as raw audio?
  phrasing_ops: 2
  slug: everbridge-audio-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Audit Log Management
  name: Everbridge Audit Log API
  phrasing_intents:
  - id: EBSGetAuditLog
    intent: Get the audit log
    question: Who changed what in Everbridge over a date range?
  phrasing_ops: 1
  slug: everbridge-audit-log-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Authorization operations
  name: Everbridge Authorization API
  phrasing_intents:
  - id: ebs-daa-client-generate-token
    intent: Get an authorization token for a contact
    question: How does a server get an authorization token for a contact in my app?
  - id: ebs-daa-password-generate-token
    intent: Log in a user with username and password
    question: How do I log in a user with their username and password?
  - id: ebs-daa-refresh-token
    intent: Refresh an access token
    question: How do I get a new access token when the old one expires?
  - id: ebs-daa-logout
    intent: Log a user out
    question: How do I log a user out of the system?
  - id: ebs-daa-authorize-validate
    intent: Validate an authorization token
    question: Is my authorization token still valid?
  phrasing_ops: 5
  slug: everbridge-authorization-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Calendars Management
  name: Everbridge Calendars API
  phrasing_intents:
  - id: EBSQueryCalendars
    intent: List an organization's calendars
    question: What calendars are set up for an organization?
  phrasing_ops: 1
  slug: everbridge-calendars-api
- baseURL: https://api.everbridge.net/cem-alerts/query/v1
  baseurl_source: contract
  description: CEM Alerts APIs
  name: Everbridge CEMA Query Public API
  phrasing_intents:
  - id: GraphQLQuery
    intent: Query CEMA Query Public with GraphQL
    question: Can I run a GraphQL query against CEMA Query Public?
  - id: GraphQLSchema
    intent: Get the CEMA Query Public GraphQL schema
    question: Where can I see the full GraphQL schema for CEMA Query Public?
  phrasing_ops: 2
  slug: everbridge-cema-query-public-api
- baseURL: https://api.everbridge.net//travel-connector/v1/checks
  baseurl_source: contract
  description: API endpoints for PNR check rule management and validation
  name: Everbridge Checks API
  phrasing_intents:
  - id: postChecks
    intent: Create an itinerary check rule
    question: How do I add a new check rule to validate a passenger's itinerary?
  - id: getChecks
    intent: List itinerary check rules
    question: Which PNR check rules are configured for my account?
  - id: getChecksById
    intent: Get an itinerary check rule
    question: What path and expected values does a specific check rule use?
  - id: putChecksById
    intent: Update an itinerary check rule
    question: How do I change the expected values of an existing check rule?
  - id: deleteChecksById
    intent: Delete an itinerary check rule
    question: How do I remove a check rule I no longer need?
  - id: getChecksQuery
    intent: Query itinerary check rules by scope
    question: Which check rules apply to a particular source and account?
  phrasing_ops: 6
  slug: everbridge-checks-api
- baseURL: https://api.everbridge.net//travel-connector/v1/checks
  baseurl_source: contract
  description: API endpoints for check template management
  name: Everbridge Check Templates API
  phrasing_intents:
  - id: postChecktemplates
    intent: Create an itinerary check template
    question: How do I add a new check template for an itinerary source?
  - id: getChecktemplates
    intent: List itinerary check templates
    question: Which check templates are available for itinerary checks?
  - id: getChecktemplatesById
    intent: Get an itinerary check template
    question: What path and source does a specific check template use?
  - id: putChecktemplatesById
    intent: Update an itinerary check template
    question: Can I change the path of an existing check template?
  - id: deleteChecktemplatesById
    intent: Delete an itinerary check template
    question: How do I remove a check template I no longer use?
  - id: getChecktemplatesSourceBySourceId
    intent: List check templates for a source
    question: Which check templates belong to a particular itinerary source?
  phrasing_ops: 6
  slug: everbridge-checktemplates-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Column mapping management operations
  name: Everbridge Column Mappings API
  phrasing_intents:
  - id: EBAMListColumnMappings
    intent: List column mappings for asset data
    question: Which column mappings exist for my asset data?
  - id: EBAMCreateColumnMapping
    intent: Map an asset column to a destination field
    question: How do I map an asset column to a field in another system?
  - id: EBAMGetColumnMapping
    intent: Get a column mapping
    question: Which column mapping translates a given field in my asset data?
  - id: EBAMUpdateColumnMapping
    intent: Change an existing column mapping
    question: How do I change the source or destination of an existing column mapping?
  - id: EBAMDeleteColumnMapping
    intent: Delete a column mapping
    question: How do I remove a column mapping we no longer use?
  phrasing_ops: 5
  slug: everbridge-column-mappings-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Comms APIs API from Everbridge — 36 operation(s) for comms apis.
  name: Everbridge Comms APIs API
  phrasing_intents:
  - id: cem-comms-launch
    intent: Launch a communication (legacy endpoint)
    question: How do I send a new alert using the older communications endpoint?
  - id: getCem-comms
    intent: List communications (legacy endpoint)
    question: How do I list communications using the older communications endpoint?
  - id: patchCem-commsCommid
    intent: Update a communication (legacy endpoint)
    question: How do I rename or deactivate a legacy communication?
  - id: getCem-commsCommid
    intent: Get a communication (legacy endpoint)
    question: How do I look up one communication by ID with the older endpoint?
  - id: postResendCem-comms
    intent: Resend a communication (legacy endpoint)
    question: How do I resend a legacy communication to a new set of recipients?
  - id: patchStopCem-comms
    intent: Stop a communication (legacy endpoint)
    question: How do I stop a legacy communication that is still running?
  - id: deactivateCem-commsPublishOptionMessage
    intent: Deactivate a publish option message (legacy endpoint)
    question: How do I expire a single publish option message on a legacy communication?
  - id: getCem-commsPublishOptionPathDetail
    intent: Get a publish option path (legacy endpoint)
    question: How do I see the details of one publish option path for a legacy communication?
  phrasing_ops: 42
  slug: everbridge-comms-apis-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Comms Schedule APIs API from Everbridge — 5 operation(s) for comms schedule apis.
  name: Everbridge Comms Schedule APIs API
  phrasing_intents:
  - id: getSchedules
    intent: List communication schedules
    question: Which communication schedules are set up in my account?
  - id: checkSchedulesExist
    intent: Check whether communication schedules exist
    question: Do any communication schedules match a given name?
  - id: createSchedule
    intent: Create a communication schedule
    question: How do I schedule a message to go out at a set time?
  - id: getScheduleById
    intent: Get a communication schedule
    question: What are the details of one communication schedule?
  - id: partialUpdateScheduleById
    intent: Update a communication schedule
    question: Can I change the status of an existing schedule?
  - id: DeleteScheduleById
    intent: Delete a communication schedule
    question: How do I delete a communication schedule?
  - id: triggerSchedule
    intent: Manually trigger a communication schedule
    question: How do I send a scheduled message right now?
  - id: getScheduleRunsById
    intent: List runs of a communication schedule
    question: Which runs of a schedule have failed?
  phrasing_ops: 9
  slug: everbridge-comms-schedule-apis-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Conference Bridges
  name: Everbridge Conference Bridges API
  phrasing_intents:
  - id: EBSListConferenceBridges
    intent: List conference bridges
    question: Which conference bridges exist for my organization?
  - id: EBSCreateConferenceBridge
    intent: Create a conference bridge
    question: How do I add a dial-in bridge for a conference?
  - id: EBSDeleteConferenceBridge
    intent: Delete a conference bridge
    question: How do I remove a conference bridge?
  - id: EBSGetConferenceBridge
    intent: Get a conference bridge
    question: What country code and number does a specific bridge have?
  - id: EBSUpdateConferenceBridge
    intent: Update a conference bridge
    question: Can I change the number or country code of an existing bridge?
  phrasing_ops: 5
  slug: everbridge-conference-bridges-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Access System Constants
  name: Everbridge Constants API
  phrasing_intents:
  - id: EBSGetConstants
    intent: List all constants
    question: What constants are available across the suite?
  - id: EBSQueryConstants
    intent: Get constants of one type
    question: What values are defined for a particular constant type?
  phrasing_ops: 2
  slug: everbridge-constants-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Contact Builder APIs API from Everbridge — 7 operation(s) for contact builder apis.
  name: Everbridge Contact Builder APIs API
  phrasing_intents:
  - id: contactsFromCsv
    intent: Parse a CSV of external IDs into buckets
    question: How do I upload a CSV of external IDs and see which ones were parsed?
  - id: startNewSession
    intent: Start a new contact builder session
    question: How do I start a new contact builder session?
  - id: getSession
    intent: Get a contact builder session's metadata
    question: What metadata is stored on a contact builder session?
  - id: modifySession
    intent: Add or remove data from a contact builder session
    question: How do I add more external IDs to an existing contact builder session?
  - id: getQuery
    intent: Get the queries built in a session
    question: What queries have been built in my contact builder session?
  - id: getSummary
    intent: Summarize contact totals per bucket
    question: How many contacts are in each bucket of my session?
  - id: getContactPreview
    intent: Preview contacts in a session
    question: Can I page through the contacts in my contact builder session?
  - id: endSession
    intent: End a contact builder session and create result sets
    question: How do I finish a contact builder session and get the result sets?
  phrasing_ops: 8
  slug: everbridge-contact-builder-apis-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Contact filter Management
  name: Everbridge Contact Filters API
  phrasing_intents:
  - id: EBSListContactFilters
    intent: List an organization's contact filters
    question: Which contact filters exist in my organization?
  - id: EBSCreateContactFilter
    intent: Create a contact filter
    question: How do I create a new contact filter for my organization?
  - id: EBSDeleteContactFilter
    intent: Delete a contact filter
    question: How do I delete a saved contact filter?
  - id: EBSGetContactFilter
    intent: Get a contact filter
    question: What rules does a particular contact filter have?
  - id: EBSUpdateContactFilter
    intent: Update a contact filter
    question: How do I change the rules of an existing contact filter?
  phrasing_ops: 5
  slug: everbridge-contact-filters-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Contacts operations
  name: Everbridge Contacts API
  phrasing_intents:
  - id: ebs-daa-get-contact-info
    intent: Get my logged-in contact details
    question: What information is stored about the user logged into the app?
  - id: ebs-daa-get-contacts-preferences
    intent: Get my contact preferences
    question: Which notification preferences are set for my account?
  - id: ebs-daa-update-contact-preferences
    intent: Update my contact preferences
    question: Can I change the priority alert sound for my contact?
  - id: ebs-daa-register-device
    intent: Register a device for push notifications
    question: How do I register a phone so my contact gets push alerts?
  - id: ebs-daa-update-device-token
    intent: Update a device's push token
    question: My device's push token changed; how do I update it?
  - id: ebs-daa-deregister-device
    intent: Deregister a device
    question: Can I stop push notifications for one device?
  - id: ebs-daa-reset-device-badge
    intent: Reset a device's badge count
    question: How do I clear the badge icon on a device?
  - id: ebs-daa-enable-push-notification
    intent: Enable push for a device
    question: Can I turn push notifications back on for a device?
  phrasing_ops: 43
  slug: everbridge-contacts-api
- baseURL: https://api.snapcomms.com/v1
  baseurl_source: contract
  description: Content related API's
  name: Everbridge Content API
  phrasing_intents:
  - id: content-templates
    intent: List content templates
    question: Which content templates are available to build messages from?
  - id: content-template
    intent: Get a content template
    question: What fields does a particular content template expect?
  - id: preview-from-template
    intent: Preview a message from a template
    question: Can I see how a message will look before publishing it?
  - id: publish-from-template
    intent: Publish a message from a template
    question: How do I send a message to recipients using a template?
  - id: content-disable
    intent: Disable a published message
    question: Can I stop a message that's already published?
  - id: content-statistics
    intent: Get published message statistics
    question: How many recipients opened a published message?
  phrasing_ops: 6
  slug: everbridge-content-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Context APIs API from Everbridge — 3 operation(s) for context apis.
  name: Everbridge Context APIs API
  phrasing_intents:
  - id: getContexts
    intent: List communication contexts
    question: What communication contexts are available for my templates?
  - id: getContext
    intent: Get a communication context's schema
    question: What fields does a specific Comms context schema define?
  - id: getContextPreview
    intent: Preview how context variables render in a template
    question: How will template variables render for a given context?
  phrasing_ops: 3
  slug: everbridge-context-apis-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Crisis Management
  name: Everbridge Crisis Management API
  phrasing_intents:
  - id: EBSListCriticalEvents
    intent: List crisis events
    question: Which crisis events are currently active?
  phrasing_ops: 1
  slug: everbridge-crisis-management-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Custom Roles.
  name: Everbridge Custom Roles API
  phrasing_intents:
  - id: EBSGetCustomRolesInOrganization
    intent: List custom roles in an organization
    question: Which custom roles exist in my organization?
  - id: EBSCreateCustomRole
    intent: Create a custom role
    question: How do I create a custom role for a team?
  - id: EBSDeleteCustomRole
    intent: Delete a custom role
    question: How do I remove a custom role?
  - id: EBSGetCustomRole
    intent: Get a custom role
    question: What permissions does a particular custom role grant?
  - id: EBSPatchCustomRole
    intent: Partially update a custom role
    question: Can I change just the name of a custom role?
  - id: EBSUpdateCustomRole
    intent: Replace a custom role
    question: How do I overwrite a custom role's permissions?
  phrasing_ops: 6
  slug: everbridge-custom-roles-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Device Registration operations
  name: Everbridge Device Registration API
  phrasing_intents:
  - id: ebs-daa-device-registration
    intent: Get a device registration token
    question: How do I get a device registration token for a contact?
  phrasing_ops: 1
  slug: everbridge-device-registration-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Expected Location Management
  name: Everbridge Expected Locations API
  phrasing_intents:
  - id: EBSAddExpectedLocations
    intent: Create expected locations for an organization
    question: How do I add several expected locations for an organization at once?
  - id: EBSDeleteBatchExpectedLocations
    intent: Delete expected locations for an organization
    question: How do I remove all expected locations for an organization in one request?
  - id: EBSListExpectedLocationForContact
    intent: List expected locations for a contact
    question: What expected locations have I set for a contact?
  - id: EBSCreateExpectedLocationForContact
    intent: Create an expected location for a contact
    question: How do I record that a contact is expected at a location?
  - id: EBSDeleteExpectedLocationForContact
    intent: Delete an expected location for a contact
    question: How do I remove an expected location for a contact?
  - id: EBSGetExpectedLocationForContact
    intent: Get one expected location for a contact
    question: What are the details of one expected location for a contact?
  - id: EBSUpdateExpectedLocationForContact
    intent: Update an expected location for a contact
    question: How do I change the arrival or expiry date of an expected location?
  phrasing_ops: 7
  slug: everbridge-expected-locations-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Attachments, images, and audios operations
  name: Everbridge File Resources API
  phrasing_intents:
  - id: ebs-daa-upload-image
    intent: Upload an image for digital apps
    question: How do I upload an image for my custom app?
  - id: ebs-daa-get-image
    intent: Download an image resource
    question: How do I download an image I uploaded for digital apps?
  - id: ebs-daa-get-audio
    intent: Download an audio resource
    question: How do I download an audio file stored for digital apps?
  - id: ebs-daa-get-attachment
    intent: Download an attachment
    question: How do I download a file attachment stored for digital apps?
  phrasing_ops: 4
  slug: everbridge-file-resources-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Global Template APIs API from Everbridge — 6 operation(s) for global template apis.
  name: Everbridge Global Template APIs API
  phrasing_intents:
  - id: getGlobalTemplates
    intent: List global templates
    question: Which global templates are available for my organization?
  - id: createGlobalTemplate
    intent: Publish an org template to the global library
    question: How do I make one of my organization's templates available to everyone?
  - id: getGlobalTemplateCategories
    intent: List global template categories
    question: What categories are global templates grouped into?
  - id: getGlobalTemplateEventTypes
    intent: List global template event types
    question: Which event types do global templates cover?
  - id: importGlobalTemplateToOrg
    intent: Import a global template into the org
    question: How do I bring a global template into my organization?
  - id: getGlobalTemplateById
    intent: Get a global template
    question: What does a specific global template contain?
  - id: deleteGlobalTemplate
    intent: Delete a global template
    question: How do I permanently remove a global template?
  - id: getGlobalTemplateImportStatus
    intent: Check how many times a global template was imported
    question: Has this global template already been imported into my org?
  phrasing_ops: 8
  slug: everbridge-global-template-apis-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Group Management
  name: Everbridge Groups API
  phrasing_intents:
  - id: EBSListGroups
    intent: List groups in an organization
    question: What groups exist in my organization?
  - id: EBSCreateGroup
    intent: Create a group in an organization
    question: How do I create a new group under my organization?
  - id: EBSDeleteContactsGroup
    intent: Remove contacts from a group
    question: How do I remove contacts from a group?
  - id: EBSAddContactsGroup
    intent: Add contacts to a group
    question: How do I add contacts to a group by ID or name?
  - id: EBSReplaceContactsSeqGroup
    intent: Replace a group's contacts in sequence
    question: How do I replace a group's contacts in a specific sequence?
  - id: EBSListGroupsByPage
    intent: List groups page by page
    question: Can I page through an organization's groups?
  - id: EBSDeleteGroup
    intent: Delete a group
    question: How do I delete a group from my organization?
  - id: EBSGetGroup
    intent: Get a group by ID or name
    question: How do I look up a group by its name?
  phrasing_ops: 9
  slug: everbridge-groups-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Incident Notifications Management
  name: Everbridge Incident Notifications API
  phrasing_intents:
  - id: EBSListIncidentNotifications
    intent: List incident notifications for a scenario
    question: Which notifications were sent for a scenario in my organization?
  - id: EBSGetNotificationsByIncident
    intent: List notifications sent for an incident
    question: What notifications went out for a specific incident?
  - id: EBSGetIncidentNotification
    intent: Get one notification sent for an incident
    question: What did a specific notification sent for an incident say?
  phrasing_ops: 3
  slug: everbridge-incident-notifications-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Incident Scenario Management
  name: Everbridge Incident Scenarios API
  phrasing_intents:
  - id: EBSListIncidentScenarios
    intent: List incident scenarios
    question: Which incident scenarios exist in my organization?
  - id: EBSLaunchIncidentScenario
    intent: Launch an incident scenario
    question: How do I start an incident scenario from a template?
  - id: EBSGetIncidentScenario
    intent: Get an incident scenario
    question: What are the variables of a running incident scenario?
  - id: EBSUpdateIncidentScenario
    intent: Update an incident scenario
    question: Can I change the name or variables of an incident scenario that's already running?
  phrasing_ops: 4
  slug: everbridge-incident-scenarios-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Incident Variable Items Management
  name: Everbridge Incident Variable Items API
  phrasing_intents:
  - id: EBSListIncidentVariableItems
    intent: List incident variable items
    question: What variable items are defined for my organization?
  - id: EBSGetIncidentVariablesProxy
    intent: Get incident variable items by search or template
    question: How do I look up an incident variable by name?
  phrasing_ops: 2
  slug: everbridge-incident-variable-items-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Incidents operations
  name: Everbridge Incidents API
  phrasing_intents:
  - id: ebs-daa-get-incident
    intent: Get an incident by ID
    question: How do I look up one incident by its ID?
  - id: EBSGetJournals
    intent: List an incident's journals
    question: What journals have been recorded for an incident?
  - id: EBSAddIncidentJournal
    intent: Add a journal entry to an incident
    question: How do I log a journal entry on an incident?
  - id: EBSListIncidents
    intent: List an organization's incidents
    question: What incidents exist in my organization?
  - id: EBSLaunchIncident
    intent: Launch an incident
    question: How do I launch a new incident that sends notifications?
  - id: EBSGetIncidentDynamicInfoQuery
    intent: Query dynamic incident information
    question: Can I get dynamic information parsed from incident data?
  - id: EBSPreviewIncident
    intent: Preview an incident without launching it
    question: Can I preview what an incident would look like before launching it?
  - id: EBSIncidentVerifyPin
    intent: Verify an incident PIN
    question: How do I verify a PIN for an incident?
  phrasing_ops: 10
  slug: everbridge-incidents-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Incident Management
  name: Everbridge Incidents Templates API
  phrasing_intents:
  - id: EBSListTemplates
    intent: List incident templates
    question: Which incident templates are active in my organization?
  - id: EBSGetTemplate
    intent: Get an incident template
    question: What does a specific incident template contain?
  phrasing_ops: 2
  slug: everbridge-incidents-templates-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Internal CM Account Admin Management
  name: Everbridge Internal CM Account Admin API
  phrasing_intents:
  - id: EBSGetActiveAccountAdmin
    intent: Get the account admin for an organization
    question: Who is the active account admin for an organization?
  phrasing_ops: 1
  slug: everbridge-internal-cm-account-admin-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Internal CM Organization Admin Management
  name: Everbridge Internal CM Organization Admin API
  phrasing_intents:
  - id: EBSGetOrganizationAdmins
    intent: List admins of an organization
    question: Who are the admins of an organization?
  phrasing_ops: 1
  slug: everbridge-internal-cm-organization-admin-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  conformant_ops: 1
  description: Internal Mobile Configuration Values
  name: Everbridge Internal Mobile Configuration Values API
  phrasing_intents:
  - id: ebs-daa-get-configuration-values
    intent: Get feature flag configuration values
    question: How do I read the feature flag configuration values for my app?
  phrasing_ops: 1
  slug: everbridge-internal-mobile-configuration-values-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Organizations operations
  name: Everbridge Internal Mobile Organizations API
  phrasing_intents:
  - id: ebs-daa-list-organizations
    intent: Search mobile app organizations
    question: How do I find mobile app organizations by a search term?
  - id: ebs-daa-get-organizations-information
    intent: Get mobile app organization details
    question: What information is stored for a mobile app organization?
  - id: ebs-daa-get-organizations-settings
    intent: Get mobile app organization settings
    question: How do I read the settings of a mobile app organization?
  - id: ebs-daa-search-keyword
    intent: Search mobile app keyword responses
    question: How do I find the keyword response for a search term?
  - id: ebs-daa-list-keyword-subscriptions
    intent: List keyword subscriptions for a device
    question: Which keywords is a device subscribed to?
  - id: ebs-daa-get-keyword-image
    intent: Get a keyword image
    question: How do I download the image for a keyword?
  - id: ebs-daa-update-keyword
    intent: Subscribe or unsubscribe a keyword
    question: How do I subscribe a user to a keyword?
  - id: ebs-daa-get-organization-code
    intent: Get an organization code
    question: How do I look up an organization by its code?
  phrasing_ops: 8
  slug: everbridge-internal-mobile-organizations-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Secure Chats operations
  name: Everbridge Internal Mobile Secure Chats API
  phrasing_intents:
  - id: ebs-daa-list-chats-contacts
    intent: List secure chat contacts
    question: Which contacts are available to me in secure chat?
  - id: ebs-daa-get-chats-contact
    intent: Get a secure chat contact
    question: What details are stored for a single secure chat contact?
  - id: ebs-daa-chats-register-device
    intent: Register a secure chat device
    question: How do I register a new device for secure chat?
  - id: ebs-daa-get-chats-unread-message
    intent: Read an unread message from a chat
    question: How do I read the unread message from a secure chat conversation?
  - id: ebs-daa-list-chats
    intent: List secure chats
    question: What chats exist for a given chat type?
  - id: ebs-daa-join-chat
    intent: Join a secure chat
    question: How do I join a secure chat using its context string?
  - id: ebs-daa-update-chat-name
    intent: Rename a secure chat
    question: Can I rename an existing secure chat?
  - id: ebs-daa-chats-invite-to-chat
    intent: Invite contacts to a chat
    question: How do I invite contacts to a secure chat?
  phrasing_ops: 14
  slug: everbridge-internal-mobile-secure-chats-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Service Providers operations
  name: Everbridge Internal Mobile Service Providers API
  phrasing_intents:
  - id: ebs-daa-list-service-providers
    intent: List mobile service providers
    question: Which mobile service providers are available for my app?
  phrasing_ops: 1
  slug: everbridge-internal-mobile-service-providers-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Travels operations
  name: Everbridge Internal Mobile Travels API
  phrasing_intents:
  - id: ebs-daa-list-travel-itineraries
    intent: List travel itineraries
    question: Which travel itineraries are stored for my travelers?
  - id: ebs-daa-list-travel-segments
    intent: List segments of a travel itinerary
    question: What flights and hotels make up a traveler's itinerary?
  - id: ebs-daa-get-travel-itineraries-count
    intent: Count travel itineraries
    question: How many travel itineraries are in the system?
  phrasing_ops: 3
  slug: everbridge-internal-mobile-travels-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - IT Alerting
  name: Everbridge IT Alerting API
  phrasing_intents:
  - id: EBSCreateChatChannel
    intent: Create a chat channel for IT alerting
    question: How do I create a chat channel for IT alerting in an organization?
  phrasing_ops: 1
  slug: everbridge-it-alerting-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Last Known Locations
  name: Everbridge Last Known Locations API
  phrasing_intents:
  - id: EBSCreateDynamicLocationForContact
    intent: Set a dynamic location for a contact
    question: How do I record a contact's current location for a time window?
  phrasing_ops: 1
  slug: everbridge-last-known-locations-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Notification Launch Policy Management
  name: Everbridge Launch Policies API
  phrasing_intents:
  - id: EBSListLaunchPolicies
    intent: List an organization's launch policies
    question: Which launch policies are configured for my organization?
  - id: EBSCreateLaunchPolicy
    intent: Create a launch policy
    question: How do I create a new launch policy for an organization?
  - id: EBSDeleteLaunchPolicy
    intent: Delete a launch policy
    question: How do I delete a launch policy?
  - id: EBSGetLaunchPolicy
    intent: Get a launch policy
    question: What notification and status does a launch policy have?
  - id: EBSUpdateLaunchPolicy
    intent: Update a launch policy
    question: Can I change the notification on an existing launch policy?
  phrasing_ops: 5
  slug: everbridge-launch-policies-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Location Source Data Management
  name: Everbridge Locations API
  phrasing_intents:
  - id: EBSListLocationSourceData
    intent: List location source data for an organization
    question: What passenger name record is stored for a location source?
  - id: EBSListBatchLocationSourceData
    intent: Look up location source data by ID
    question: Can I fetch several location source records in one request?
  - id: EBSGetLocationSourceData
    intent: Get one location source record
    question: How do I read a single location source record by ID?
  phrasing_ops: 3
  slug: everbridge-locations-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Lookup
  name: Everbridge Lookup API
  phrasing_intents:
  - id: EBSGetAttributes
    intent: Look up attributes for an organization
    question: What attributes are configured for an organization?
  phrasing_ops: 1
  slug: everbridge-lookup-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Message Builder APIs API from Everbridge — 1 operation(s) for message builder apis.
  name: Everbridge Message Builder APIs API
  phrasing_intents:
  - id: GenerateMessage
    intent: Generate a message from source content
    question: How do I turn a draft into a finished message with edits applied?
  phrasing_ops: 1
  slug: everbridge-message-builder-apis-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Nixle Event Group Management
  name: Everbridge Nixle Event Groups API
  phrasing_intents:
  - id: EBSListNixleEventGroups
    intent: List Nixle event groups
    question: What Nixle event groups exist for my organization?
  phrasing_ops: 1
  slug: everbridge-nixle-event-groups-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Get City/Town, County or ZIP Code within jurisdiction
  name: Everbridge Nixle Region Ids API
  phrasing_intents:
  - id: EBSListNixleRegionIds
    intent: List Nixle region IDs for a jurisdiction
    question: Which city, town, county or ZIP code region IDs does Nixle support for my organization?
  phrasing_ops: 1
  slug: everbridge-nixle-region-ids-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Notes API API from Everbridge — 2 operation(s) for notes api.
  name: Everbridge Notes API
  phrasing_intents:
  - id: postCem-commsCommidNotes
    intent: Add a note to a communication
    question: How do I add a note to a communication?
  - id: commsCommidNotes
    intent: List notes on a communication
    question: What notes have been added to a communication?
  - id: getCem-commsCommidANotesNoteid
    intent: Get one communication note
    question: What does a specific note on a communication say?
  phrasing_ops: 3
  slug: everbridge-notes-api-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Notification Category Management
  name: Everbridge Notification Categories API
  phrasing_intents:
  - id: EBSListNotificationCategories
    intent: List notification categories
    question: What notification categories exist in my organization?
  - id: EBSCreateNotificationCategories
    intent: Create a notification category
    question: How do I add a new notification category to an organization?
  - id: EBSGetNotificationCategory
    intent: Get a notification category
    question: What are the details of one notification category?
  phrasing_ops: 3
  slug: everbridge-notification-categories-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Notification Message Operations
  name: Everbridge Notification messages API
  phrasing_intents:
  - id: ebs-daa-list-messages
    intent: List messages sent to a contact
    question: Which messages has a contact received in my app?
  - id: ebs-daa-get-message
    intent: Get a message by ID
    question: What does a specific message say?
  - id: ebs-daa-reply-message
    intent: Reply to a message
    question: How do I reply to a message a contact received?
  - id: ebs-daa-update-message
    intent: Mark a message read, confirmed or shared
    question: How do I mark a message as read?
  - id: ebs-daa-submit-survey-response
    intent: Respond to a message's poll
    question: How do I answer a poll in a message?
  phrasing_ops: 5
  slug: everbridge-notification-messages-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - BroadcastTemplate Template Management
  name: Everbridge Notification Templates API
  phrasing_intents:
  - id: EBSListNotificationTemplates
    intent: List notification templates
    question: Which notification templates exist in my organization?
  - id: EBSCreateNotificationTemplate
    intent: Create a notification template
    question: How do I create a new notification template for a broadcast?
  - id: EBSDeleteNotificationTemplate
    intent: Delete a notification template
    question: How do I delete a notification template I no longer send?
  - id: EBSGetNotificationTemplate
    intent: Get a notification template
    question: What message and priority does a notification template carry?
  - id: EBSUpdateNotificationTemplate
    intent: Update a notification template
    question: Can I change the message of an existing notification template?
  phrasing_ops: 5
  slug: everbridge-notification-templates-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Notifications Management
  name: Everbridge Notifications API
  phrasing_intents:
  - id: ListNotificationEvents
    intent: List an organization's notification events
    question: What notification events have happened in my organization?
  - id: CreateNotificationEvent
    intent: Create a notification event
    question: How do I create a new notification event in an organization?
  - id: GetNotificationEvent
    intent: Get a notification event
    question: What are the details of one notification event?
  - id: EBSLaunchPushNotification
    intent: Send an immediate push notification
    question: How do I send an immediate push notification to contacts?
  - id: EBSListMassNotifications
    intent: List an organization's mass notifications
    question: Which mass notifications have been sent in my organization?
  - id: EBSLaunchMassNotification
    intent: Send a mass notification
    question: How do I broadcast a message to many contacts at once?
  - id: EBSGetNotification
    intent: Get a notification
    question: What happened to a specific mass or incident notification?
  - id: EBSUpdateNotification
    intent: Update a notification's status
    question: How do I stop a mass notification that's still running?
  phrasing_ops: 8
  slug: everbridge-notifications-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Organization Management
  name: Everbridge Organizations API
  phrasing_intents:
  - id: EBSListOrganizations
    intent: List organizations I can access
    question: Which emergency management organizations can I see in my account?
  - id: EBSGetOrganization
    intent: Get one organization
    question: What are the details of a specific organization?
  phrasing_ops: 2
  slug: everbridge-organizations-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Plan APIs API from Everbridge — 2 operation(s) for plan apis.
  name: Everbridge Plan APIs API
  phrasing_intents:
  - id: getPlans
    intent: List communication plans
    question: Which communication plans exist in my organization?
  - id: createPlan
    intent: Create a communication plan
    question: How do I create a new communication plan?
  - id: getPlan
    intent: Get a communication plan
    question: What are the details of one communication plan?
  - id: partialUpdatePlan
    intent: Update a communication plan
    question: How do I rename an existing communication plan?
  - id: deletePlan
    intent: Delete a communication plan
    question: How do I delete a communication plan?
  phrasing_ops: 5
  slug: everbridge-plan-apis-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Privacy Policy Management
  name: Everbridge Privacy Policy API
  phrasing_intents:
  - id: EBSListPrivacyPolicies
    intent: List an organization's privacy policies
    question: Which privacy policies exist for my organization?
  - id: EBSCreatePrivacyPolicy
    intent: Create a privacy policy
    question: How do I add a new privacy policy to an organization?
  - id: EBSDeletePrivacyPolicy
    intent: Delete a privacy policy
    question: How do I remove a privacy policy from an organization?
  - id: EBSGetPrivacyPolicy
    intent: Get a privacy policy
    question: What items does a particular privacy policy contain?
  - id: EBSUpdatePrivacyPolicy
    intent: Update a privacy policy
    question: Can I change the items in an existing privacy policy?
  - id: EBSAssignOrUn-assignPrivacyPolicy
    intent: Assign or unassign a privacy policy to roles
    question: How do I apply a privacy policy to certain roles?
  - id: EBSGetPrivacyPolicyAssigment
    intent: List privacy policies assigned to roles
    question: Which privacy policies are assigned to roles in my organization?
  phrasing_ops: 7
  slug: everbridge-privacy-policy-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Profile Management
  name: Everbridge Profiles API
  phrasing_intents:
  - id: EBSListProfiles
    intent: List profiles in an organization
    question: Which profiles exist in my organization?
  phrasing_ops: 1
  slug: everbridge-profiles-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Contact Record Type Management
  name: Everbridge Record Types API
  phrasing_intents:
  - id: EBSListRecordTypes
    intent: List contact record types
    question: What contact record types exist in my organization?
  - id: EBSCreateRecordType
    intent: Create a contact record type
    question: How do I add a new record type for contacts?
  - id: EBSDeleteRecordType
    intent: Delete a contact record type
    question: How do I remove a record type I no longer use?
  - id: EBSGetRecordType
    intent: Get a contact record type
    question: What are the details of one record type?
  - id: EBSUpdateRecordType
    intent: Update a contact record type
    question: Can I change the name or color of an existing record type?
  phrasing_ops: 5
  slug: everbridge-record-types-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Registration Management
  name: Everbridge Registration API
  phrasing_intents:
  - id: EBSSendRegistrationEmail
    intent: Send a registration email to contacts
    question: How do I invite contacts to register for my organization?
  phrasing_ops: 1
  slug: everbridge-registration-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Reports Management
  name: Everbridge Reports API
  phrasing_intents:
  - id: EBSGetNotificationReport
    intent: Get the report for one notification
    question: How do I see the delivery report for a single notification?
  - id: EBSMassNotificationReport
    intent: List mass notifications sent
    question: Which mass notifications went out in my organization last week?
  - id: report-publishing-statistics
    intent: Get publishing statistics
    question: How many messages have been published in my organization this month?
  - id: report-users
    intent: List users in the organization
    question: Who are the users in my organization?
  - id: report-success-report
    intent: Get a success report for an asset
    question: How do I see the success report for an asset?
  - id: report-questionnaire-summary
    intent: Get a questionnaire summary
    question: What are the summary results of a questionnaire?
  - id: report-questionnaire-responses
    intent: Get questionnaire responses
    question: What did people actually answer in a questionnaire?
  phrasing_ops: 7
  slug: everbridge-reports-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Residents Management
  name: Everbridge Residents API
  phrasing_intents:
  - id: EBSQueryResidentsByFilters
    intent: Query residents matching filters
    question: How do I find residents in an organization by address or shape?
  phrasing_ops: 1
  slug: everbridge-residents-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Response Subscription Profiles.
  name: Everbridge Response Subscription Profiles API
  phrasing_intents:
  - id: EBSGetProfiles
    intent: Get a response subscription profile
    question: How do I look up one response subscription profile by id?
  phrasing_ops: 1
  slug: everbridge-response-subscription-profiles-api
- baseURL: https://api.everbridge.net/riskevents/v1/riskevents
  baseurl_source: contract
  description: Risk Event APIs
  name: Everbridge Risk Events API
  phrasing_intents:
  - id: REIExport
    intent: Export risk events for external use
    question: How do I pull risk events out of Everbridge for use in another system?
  phrasing_ops: 1
  slug: everbridge-risk-events-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Roles Management
  name: Everbridge Roles API
  phrasing_intents:
  - id: EBSListRoles
    intent: List roles in an organization
    question: What roles exist in my organization?
  - id: EBSCreateRole
    intent: Create a role in an organization
    question: How do I create a new role for my organization?
  - id: EBSDeleteRole
    intent: Delete a role in an organization
    question: How do I remove a role from my organization?
  - id: EBSGetRole
    intent: Get a role in an organization
    question: What template and scope does a specific role have?
  - id: EBSUpdateRole
    intent: Update a role in an organization
    question: Can I rename an existing role?
  phrasing_ops: 5
  slug: everbridge-roles-api
- baseURL: https://api.everbridge.net/safety-connection/v1
  baseurl_source: contract
  description: The Safety Devices Event API from Everbridge — 1 operation(s) for safety devices event.
  name: Everbridge Safety Devices Event API
  phrasing_intents:
  - id: PushASafetyDeviceEvent
    intent: Report an SOS or check-in event from a safety device
    question: How do I send an SOS alert from a safety device?
  phrasing_ops: 1
  slug: everbridge-safety-devices-event-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: Scheduling operations
  name: Everbridge Scheduling API
  phrasing_intents:
  - id: ebs-daa-create-staff-substitutions
    intent: Create staff substitution records
    question: How do I record a staff substitution?
  - id: ebs-daa-get-staff-substitutions
    intent: List staff substitution records
    question: Which staff members have been substituted in a schedule?
  - id: ebs-daa-update-staff-substitutions
    intent: Update staff substitution records
    question: How do I change an existing staff substitution?
  - id: ebs-daa-delete-staff-substitutions
    intent: Delete staff substitution records
    question: How do I remove staff substitution records?
  - id: ebs-daa-list-scheduling-events
    intent: List scheduling events
    question: What events are scheduled for my organization?
  - id: ebs-daa-get-scheduling-calendars
    intent: Get scheduling calendars
    question: Which calendars are used for scheduling?
  - id: EBSListSchedulingAudits
    intent: List scheduling audit trail
    question: Who changed what in the scheduling system?
  - id: EBSListCalendarEvents
    intent: List calendar events and assignments
    question: What events and assignments are on the calendar?
  phrasing_ops: 35
  slug: everbridge-scheduling-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Shape Library
  name: Everbridge Shape Library API
  phrasing_intents:
  - id: EBSDeleteShapeFile
    intent: Delete a shape file region
    question: How do I delete a shape file region?
  - id: EBSUploadShapeFile
    intent: Upload a shape file to a region
    question: How do I upload a KML or ZIP shape file for a region?
  phrasing_ops: 2
  slug: everbridge-shape-library-api
- baseURL: https://api.snapcomms.com/v1
  baseurl_source: contract
  description: Authentication related API's
  name: Everbridge SnapComms Authentication API
  phrasing_intents:
  - id: token
    intent: Get an authentication token
    question: How do I get an API token for SnapComms?
  phrasing_ops: 1
  slug: everbridge-snapcomms-authentication-api
- baseURL: https://api.everbridge.net/digitalapps/v2
  baseurl_source: contract
  description: SSO Authorize operations
  name: Everbridge SSO Authorize API
  phrasing_intents:
  - id: ebs-daa-sso-authorize
    intent: Log in a user with an encrypted SSO key
    question: How do I log a user into the app with their single sign-on key?
  phrasing_ops: 1
  slug: everbridge-sso-authorize-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Scheduling Assignment Management
  name: Everbridge Staff API
  phrasing_intents:
  - id: EBSGetStaffAssignedByCalendarExternalId
    intent: Get staff assigned to an event
    question: Which staff have been assigned to an event with a given external ID?
  phrasing_ops: 1
  slug: everbridge-staff-api
- baseURL: https://api.snapcomms.com/v1
  baseurl_source: contract
  description: Targeting related API's
  name: Everbridge Targeting API
  phrasing_intents:
  - id: targeting-attributes
    intent: List targeting attributes
    question: What targeting attributes can I use to segment audiences?
  - id: targeting-groups
    intent: List targeting groups
    question: What targeting groups are available for audience segmentation?
  phrasing_ops: 2
  slug: everbridge-targeting-api
- baseURL: https://api.snapcomms.com/v1
  baseurl_source: contract
  description: Template related API's
  name: Everbridge Template API
  phrasing_intents:
  - id: template-tags
    intent: List tags available for templates
    question: What tags can I use when searching or filtering templates?
  phrasing_ops: 1
  slug: everbridge-template-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Template APIs API from Everbridge — 6 operation(s) for template apis.
  name: Everbridge Template APIs API
  phrasing_intents:
  - id: getTemplates
    intent: List communication templates
    question: Which communication templates are available for crisis messaging?
  - id: CheckMatchedTemplatesExistOrNot
    intent: Check whether templates exist
    question: Does a template with a given name already exist?
  - id: createTemplate
    intent: Create a communication template
    question: How do I create a new template for crisis alerts?
  - id: getTemplate
    intent: Get a communication template
    question: What message and recipients does a specific template use?
  - id: partialUpdateTemplate
    intent: Update a communication template
    question: Can I change the message on an existing template?
  - id: deleteTemplate
    intent: Delete a communication template
    question: How do I delete a template I no longer use?
  - id: updateTemplateRepresentation
    intent: Update a template's representation
    question: Can I edit one specific representation of a template?
  - id: convertLegacyTemplate
    intent: Convert a legacy template
    question: Can I convert an old IC or MN template into a new Comms template?
  phrasing_ops: 10
  slug: everbridge-template-apis-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Template Category APIs API from Everbridge — 2 operation(s) for template category apis.
  name: Everbridge Template Category APIs API
  phrasing_intents:
  - id: getTemplateCategories
    intent: List template categories
    question: What categories of templates exist for my organization?
  - id: CheckMatchedCategoryExistOrNot
    intent: Check whether a category exists
    question: Does a category with a given name already exist?
  - id: addCategory
    intent: Create a template category
    question: How do I create a new category to group templates?
  - id: updateCategory
    intent: Update a template category
    question: How do I rename an existing category?
  - id: deleteCategory
    intent: Delete a template category
    question: How do I delete a category I no longer use?
  phrasing_ops: 5
  slug: everbridge-template-category-apis-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Template Reservation APIs API from Everbridge — 2 operation(s) for template reservation apis.
  name: Everbridge Template Reservation APIs API
  phrasing_intents:
  - id: post-template-reservation
    intent: Reserve a communication template
    question: How do I reserve a communication template for a campaign?
  - id: get-template-reservations
    intent: List reservations on a template
    question: Which systems have reserved a given communication template?
  - id: delete-template-reservations
    intent: Delete template reservations
    question: How do I release a template reservation I no longer need?
  phrasing_ops: 3
  slug: everbridge-template-reservation-apis-api
- baseURL: https://api.everbridge.net/authorization/v1
  baseurl_source: contract
  description: Work with oAuth token.
  name: Everbridge Tokens API
  phrasing_intents:
  - id: GenerateToken
    intent: Get an OAuth token for API calls
    question: How do I get an access token to call the Everbridge API?
  phrasing_ops: 1
  slug: everbridge-tokens-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Travel Itinerary Management
  name: Everbridge Travel Itinerary API
  phrasing_intents:
  - id: EBSGetExpectedLocationsByItineraryID
    intent: List expected locations on an itinerary
    question: Where are the travelers on a given itinerary expected to be?
  - id: EBSQueryItinerariesByParameters
    intent: Search itineraries with field filters
    question: How do I find itineraries where a field matches a value?
  - id: EBSAddItinerary
    intent: Add a single itinerary
    question: How do I add a new itinerary from a booking reference?
  - id: EBSDeleteBatchItinerary
    intent: Delete a batch of itineraries
    question: Can I remove many itineraries in one request?
  - id: EBSAddBatchItinerary
    intent: Add several itineraries at once
    question: Can I bulk import a batch of itineraries?
  - id: EBSDeleteItinerary
    intent: Delete an itinerary
    question: How do I remove one itinerary?
  - id: EBSUpdateItinerary
    intent: Update an existing itinerary
    question: How do I change the status of an itinerary I already added?
  phrasing_ops: 7
  slug: everbridge-travel-itinerary-api
- baseURL: https://api.everbridge.net/travel/v1
  baseurl_source: contract
  description: Travel risk intelligence operations
  name: Everbridge Travel Risk Intelligence API
  phrasing_intents:
  - id: travel-risk-intelligence-list-country-ratings
    intent: List risk ratings for all countries
    question: What is the risk level for every country in the world?
  - id: travel-risk-intelligence-get-country-rating
    intent: Get the risk rating for one country
    question: What is the risk rating for a specific country?
  - id: travel-risk-intelligence-list-city-ratings-by-country
    intent: List city risk ratings for a country
    question: What are the risk ratings for cities in a given country?
  phrasing_ops: 3
  slug: everbridge-travel-risk-intelligence-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: Uploaded Assets Status operations
  name: Everbridge Uploaded Assets API
  phrasing_intents:
  - id: EBAMListUploadedAssetDetailByStatus
    intent: List uploaded asset records by status
    question: Which uploaded asset records in a batch are still processing?
  - id: EBAMGetUploadedAssetDetailById
    intent: Get an uploaded asset record
    question: What are the details of one uploaded asset record?
  phrasing_ops: 2
  slug: everbridge-uploaded-assets-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Uploads
  name: Everbridge Uploads API
  phrasing_intents:
  - id: EBSListDynamicGroups
    intent: List dynamic groups
    question: Which dynamic groups exist in my organization?
  - id: EBSGetDynamicGroupsDetails
    intent: Get a dynamic group
    question: What are the details of one dynamic group?
  - id: EBSUploadDynamicLocations
    intent: Upload dynamic location data
    question: How do I upload last-known location data for many contacts?
  - id: EBSGetDynamicLocationsDetails
    intent: Get a dynamic location upload
    question: What is the status of my dynamic location upload?
  - id: EBSGetContactsGroupUploadDetails
    intent: Get a contact group upload
    question: How did my contact group upload perform?
  - id: EBSGetContactsUploadDetails
    intent: Get a contact upload batch
    question: What is the status of my contact import batch?
  - id: EBSGetUploadDynamicLocationsDetails
    intent: Get a dynamic location upload batch
    question: How do I see where the records went in a dynamic location import?
  - id: EBSListUploadContacts
    intent: List contact uploads
    question: What contact uploads have I done before?
  phrasing_ops: 13
  slug: everbridge-uploads-api
- baseURL: https://api.snapcomms.com/v1
  baseurl_source: contract
  description: User, Group and Machine related API's
  name: Everbridge User Management API
  phrasing_intents:
  - id: user-management-delete-machines
    intent: Mark machines as deleted
    question: How do I delete machines from the user management system?
  - id: user-management-delete-users
    intent: Mark users as deleted
    question: How do I delete users from the user management system?
  - id: user-management-disable-machines
    intent: Mark machines as disabled
    question: How do I disable machines without deleting them?
  - id: user-management-disable-users
    intent: Mark users as disabled
    question: How do I disable users without deleting them?
  - id: user-management-group-members
    intent: List users and machines in a group
    question: Which users and machines belong to a group?
  - id: user-management-groups
    intent: List all groups
    question: What groups exist in the user management system?
  - id: user-management-machines
    intent: List all machines
    question: Which machines are registered in the user management system?
  - id: user-management-get-users
    intent: List all users
    question: Who are the users in the user management system?
  phrasing_ops: 8
  slug: everbridge-user-management-api
- baseURL: https://api.everbridge.net/rest
  baseurl_source: declared
  description: EB Suites - Users Management
  name: Everbridge Users API
  phrasing_intents:
  - id: EBSListUsers
    intent: List all users in an account
    question: Who are all the users in my account?
  - id: EBSCreateUser
    intent: Create a user
    question: How do I add a new user to my account?
  - id: EBSListUsersBasic
    intent: List basic user IDs with pagination
    question: Can I get just the user IDs for a page of users?
  - id: EBSDeleteUser
    intent: Delete a user
    question: How do I remove a user from my account?
  - id: EBSGetUser
    intent: Get a user's details
    question: How do I look up a user by their ID?
  - id: EBSUpdateUserPartial
    intent: Partially update a user
    question: Can I change just one field on a user without resending the whole profile?
  - id: EBSUpdateUser
    intent: Replace a user's details
    question: How do I fully update a user's profile?
  - id: EBSSendRegistrationEmail
    intent: Send a registration email to a user
    question: How do I send a registration email to a user who hasn't registered yet?
  phrasing_ops: 8
  slug: everbridge-users-api
- baseURL: https://api.snapcomms.com/v1
  baseurl_source: contract
  description: Utility related API's
  name: Everbridge Utility API
  phrasing_intents:
  - id: status
    intent: Check the status of SnapComms services
    question: Are the SnapComms services up and responding?
  phrasing_ops: 1
  slug: everbridge-utility-api
- baseURL: https://api.everbridge.net/managerapps/communications/v1
  baseurl_source: contract
  description: The Variables APIs API from Everbridge — 3 operation(s) for variables apis.
  name: Everbridge Variables APIs API
  phrasing_intents:
  - id: getVariables
    intent: List communication variables
    question: Which variables are in my variable library?
  - id: postVariables
    intent: Create a communication variable
    question: How do I add a new variable to the variable library?
  - id: deleteVariables
    intent: Delete communication variables
    question: How do I remove variables from the library?
  - id: getVariablesById
    intent: Get a communication variable
    question: What are the details of one variable?
  - id: patchVariablesById
    intent: Update a communication variable
    question: How do I change a variable's display name?
  - id: postVariablesValidation
    intent: Validate variables
    question: Can I check my variables for errors before saving?
  phrasing_ops: 6
  slug: everbridge-variables-apis-api
- baseURL: https://ipaas-ingestion.everbridge.net
  baseurl_source: declared
  description: Operations for integrations with access control systems
  name: Everbridge Access Control API
  phrasing_intents:
  - id: safety
    intent: Send safety dynamic locations
    question: How do I send dynamic location updates for a safety event?
  - id: deleteReaders
    intent: Remove readers from safety events
    question: How do I remove readers from a safety event?
  - id: getInternalReaderes
    intent: List readers for safety events
    question: Which readers are mapped for safety events?
  - id: postReaders
    intent: Map readers to safety events
    question: How do I map readers to a safety event?
  phrasing_ops: 4
  slug: everbridge-access-control-api
- baseURL: https://ipaas-ingestion.everbridge.net
  baseurl_source: declared
  description: Settings and shared operations for all iPaaS integrations
  name: Everbridge Agent API
  phrasing_intents:
  - id: getConfiguration
    intent: Get the iPaaS agent configuration
    question: What configuration is set on my iPaaS agent?
  - id: getHeartbeatStatus
    intent: Check the iPaaS agent heartbeat status
    question: Is my iPaaS agent alive and responding?
  - id: processHeartbeat
    intent: Report the iPaaS agent heartbeat
    question: How do I send a heartbeat to the iPaaS agent?
  phrasing_ops: 3
  slug: everbridge-agent-api
- baseURL: https://ipaas-ingestion.everbridge.net
  baseurl_source: declared
  description: Operations for integrations with IT systems
  name: Everbridge ITA API
  phrasing_intents:
  - id: itsm
    intent: Create or update an ITSM incident
    question: How do I send a new ITSM incident into Everbridge from my ITSM tool?
  - id: itsmClose
    intent: Close an ITSM incident
    question: How do I mark an ITSM incident as closed?
  - id: getItsmFieldNameValues
    intent: List ITSM field name values
    question: What field name values are available for ITSM incidents?
  - id: createItsmFieldNameValues
    intent: Set ITSM field name values
    question: How do I set the values for ITSM field names?
  - id: itsmStatusList
    intent: Get status of several ITSM incidents
    question: What is the status of several ITSM incidents at once?
  - id: itsmStatus
    intent: Get status of one ITSM incident
    question: What is the current status of a single ITSM incident?
  - id: messageInformation
    intent: Get information about a message
    question: What information is available about a message?
  phrasing_ops: 7
  slug: everbridge-ita-api
artifact_total: 110
common:
- group: commercial
  href: https://artifacts.apis.io/everbridge/finops/everbridge-finops.yml
  title: ''
  type: FinOps
  url: finops/everbridge-finops.yml
- group: other
  href: https://artifacts.apis.io/everbridge/capabilities/everbridge-capability-edges.yml
  title: Everbridge Business Capability Map
  type: CapabilityMap
  url: capabilities/everbridge-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-eb-suite-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-eb-suite-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-communications-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-communications-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-digital-apps-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-digital-apps-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-cem-alerts-query-public-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-cem-alerts-query-public-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-cem-alerts-query-stream-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-cem-alerts-query-stream-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-asset-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-asset-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-asset-query-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-asset-query-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-travel-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-travel-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-pnr-check-service-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-pnr-check-service-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-risk-intelligence-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-risk-intelligence-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-safety-devices-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-safety-devices-overlay.yaml
- group: other
  href: https://artifacts.apis.io/everbridge/overlays/everbridge-snapcomms-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/everbridge-snapcomms-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.everbridge.net/home
- group: docs
  title: ''
  type: Documentation
  url: https://developers.everbridge.net/home/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.everbridge.net/home/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.everbridge.net/home/docs/ebs-gs-guide
- group: auth
  href: https://artifacts.apis.io/everbridge/authentication/everbridge-authentication.yml
  title: ''
  type: Authentication
  url: authentication/everbridge-authentication.yml
- group: auth
  href: https://artifacts.apis.io/everbridge/scopes/everbridge-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/everbridge-scopes.yml
- group: operate
  href: https://artifacts.apis.io/everbridge/rate-limits/everbridge-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/everbridge-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/everbridge/plans/everbridge-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/everbridge-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/everbridge/changelog/everbridge-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/everbridge-changelog.yml
- group: design
  href: https://artifacts.apis.io/everbridge/lifecycle/everbridge-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/everbridge-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/everbridge/errors/everbridge-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/everbridge-problem-types.yml
- group: design
  href: https://artifacts.apis.io/everbridge/conventions/everbridge-conventions.yml
  title: ''
  type: Conventions
  url: conventions/everbridge-conventions.yml
- group: design
  href: https://artifacts.apis.io/everbridge/conformance/everbridge-conformance.yml
  title: ''
  type: Conformance
  url: conformance/everbridge-conformance.yml
- group: auth
  href: https://artifacts.apis.io/everbridge/security/everbridge-trust-center.yml
  title: ''
  type: Compliance
  url: security/everbridge-trust-center.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.everbridge.com/
- group: auth
  href: https://artifacts.apis.io/everbridge/security/everbridge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everbridge-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/everbridge/agentic-access/everbridge-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/everbridge-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/everbridge/mcp/everbridge-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/everbridge-mcp.yml
- group: build
  href: https://artifacts.apis.io/everbridge/mcp/everbridge-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/everbridge-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/everbridge/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/everbridge/llms/everbridge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everbridge-llms.txt
- group: design
  href: https://artifacts.apis.io/everbridge/data-model/everbridge-data-model.yml
  title: ''
  type: DataModel
  url: data-model/everbridge-data-model.yml
- group: build
  href: https://artifacts.apis.io/everbridge/packages/everbridge-packages.yml
  title: ''
  type: Packages
  url: packages/everbridge-packages.yml
- group: start
  href: https://artifacts.apis.io/everbridge/sandbox/everbridge-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/everbridge-sandbox.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.everbridge.net/home/changelog
- group: operate
  title: ''
  type: Support
  url: https://www.everbridge.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://supportcenter.everbridge.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://developers.everbridge.net/home/discuss
- group: company
  title: ''
  type: Blog
  url: https://www.everbridge.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Everbridge
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/everbridge
- group: start
  title: ''
  type: Login
  url: https://manager.everbridge.net/
- group: start
  title: ''
  type: SignUp
  url: https://www.everbridge.com/demo/
- group: operate
  title: ''
  type: Contact
  url: https://www.everbridge.com/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.everbridge.com/company-policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.everbridge.com/about/legal/everbridge-global-privacy-notice/
- group: company
  title: ''
  type: Website
  url: https://www.everbridge.com
- group: other
  href: https://artifacts.apis.io/everbridge/privacy/everbridge-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/everbridge-privacy-policy.yml
created: 2024-01-09 00:00:00+00:00
description: 'Everbridge is a global critical event management (CEM) software company whose platform helps organizations anticipate, manage and respond to disruption — unifying risk intelligence, mass communication and coordinated response across people, assets, operations and public safety environments. The Everbridge 360 platform serves over 6,500 customers across business services, energy and utilities, federal and local government, healthcare, financial services, higher education, manufacturing and transportation. Its API estate is published on a public ReadMe developer hub as thirteen OpenAPI documents covering roughly 473 operations: the EB Suite REST API (contacts, groups, users, incidents, notifications, scheduling, calendars, locations, conference bridges, custom roles), a Communications API with native OASIS Common Alerting Protocol and FEMA IPAWS delivery, a GraphQL CEM Alerts query and subscription stream, asset management and query, digital apps for mobile and desktop notification,
  travel risk intelligence, safety devices, risk events, and the SnapComms internal-communications API.'
finops:
- has_sources: true
  method: derived
  name: Everbridge Finops
  primary_unit: ''
  service_category: ''
  slug: everbridge-finops
  template: true
graphqls:
- description: 'generated: ''2026-08-27'''
  name: Everbridge CEM Alerts GraphQL API
  slug: everbridge-graphql
image: https://www.everbridge.com/wp-content/uploads/2021/01/everbridge-logo.svg
layout: provider
mcp_servers:
- description: Everbridge serves a Model Context Protocol endpoint from its own developer hub host, developers.everbridge.net/mcp. A JSON-RPC POST of tools/list and of initialize both return HTTP 401 with {"jsonrpc"
  name: Everbridge API Developer Hub MCP Server
  slug: everbridge-api-developer-hub-mcp-server
modified: '2026-08-27'
name: Everbridge
nav: Providers
network: true
overview: 'Everbridge publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 93 APIs, including Asset Association Definition API, Asset License Limit Stats API, Asset Type Templates API, and 90 more. Tagged areas include Critical Event Management, Emergency Management, Mass Notification, Incident Management, and IT Alerting.


  The Everbridge catalog on APIs.io includes 1 Spectral governance ruleset.


  Everbridge''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, sandbox, support, and 46 more developer resources.'
plans:
- name: Everbridge Plans Pricing
  plan_count: 0
  slug: everbridge-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: Everbridge Rate Limits
  slug: everbridge-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Everbridge API Rules
  rule_count: 55
  severity_counts:
    error: 30
    hint: 0
    info: 8
    warn: 17
  slug: everbridge-rules
scopes:
- name: Everbridge Scopes
  scope_count: 4
  slug: everbridge-scopes
  summary_line: 4 scopes
score:
  band: strong
  composite: 56.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 51.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.2
  coverage:
    artifact_dirs: 36
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 58.6
    developer_ergonomics: 55.2
    discoverability: 80.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.7
      derived: 0
      marker_coverage: 3.3
      total: 92
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/everbridge/everbridge-2026-06-20T180905.png
security:
- kind: authentication
  name: Everbridge Authentication
  slug: everbridge-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Everbridge Domain Security
  slug: everbridge-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Everbridge Vulnerability Disclosure
  slug: everbridge-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: Everbridge Trust Center
  slug: everbridge-trust-center
  summary_line: SOC 2, SOC 3, ISO/IEC 27001, ISO/IEC 27001 Statement of Applicability, ISO/IEC 27701, ISO/IEC 27701 Statement of Applicability, ISO 22301, ISO/IEC 42001:2023, FedRAMP Moderate, TX-RAMP, G-Cloud, Cyber Essentials, C5, HIPAA, GDPR, CCPA, DORA, EU-US Data Privacy Framework, TruSight, VPAT
skill_count: 5
skills:
- name: everbridge-authenticate
  slug: everbridge-authenticate
  url: https://artifacts.apis.io/everbridge/skills/everbridge-authenticate.md
- name: everbridge-launch-and-stop-communication
  slug: everbridge-launch-and-stop-communication
  url: https://artifacts.apis.io/everbridge/skills/everbridge-launch-and-stop-communication.md
- name: everbridge-launch-mass-notification
  slug: everbridge-launch-mass-notification
  url: https://artifacts.apis.io/everbridge/skills/everbridge-launch-mass-notification.md
- name: everbridge-manage-contacts
  slug: everbridge-manage-contacts
  url: https://artifacts.apis.io/everbridge/skills/everbridge-manage-contacts.md
- name: everbridge-query-cem-alerts
  slug: everbridge-query-cem-alerts
  url: https://artifacts.apis.io/everbridge/skills/everbridge-query-cem-alerts.md
slug: everbridge
tags:
- Critical Event Management
- Emergency Management
- Mass Notification
- Incident Management
- IT Alerting
- Public Warning
- Risk Intelligence
- Business Continuity
- Employee Safety
- Travel Risk Management
website: https://www.everbridge.com
---
