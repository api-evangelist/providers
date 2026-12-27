---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 171
  human_in_the_loop: 2
  name: Cority Agentic Access
  operation_count: 252
  slug: cority-agentic-access
  summary_line: 252 operations · 171 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Activity API from Cority — 2 operation(s) for activity.
  name: Cority Activity API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.Activities.Impl.ActivityService.CreateActivity
    intent: Create an incident or near miss activity
    question: How do I log a spill or near miss as an activity?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Activities.Impl.ActivityService.GetActivity
    intent: Get an activity
    question: What are the details of a specific activity?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Activities.Impl.ActivityService.UpdateActivity
    intent: Update an activity
    question: Can I change the description or fields of an existing activity?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Activities.Impl.ActivityService.DeleteActivity
    intent: Delete an activity
    question: How do I remove an activity?
  phrasing_ops: 4
  slug: cority-activity-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Authentication API from Cority — 6 operation(s) for authentication.
  name: Cority Authentication API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.GetCurrentSessionInfo
    intent: Get the current user session
    question: Which user is my current session signed in as?
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.EndCurrentSession
    intent: End the current session
    question: How do I log myself out of the current session?
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.AuthenticateByOAuthToken
    intent: Authenticate with an OAuth refresh token
    question: Can I exchange an OAuth refresh token for a session?
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.Authenticate
    intent: Log in with a username and password
    question: How do I sign in with my username and password?
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.AuthenticateByCert
    intent: Authenticate with a certificate
    question: Can I authenticate a user by their encrypted username and certificate ID?
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.CreateLongLivingSession
    intent: Create a long-living session
    question: Can I create a long-lived session from my current session?
  - id: Enviance.RestServices.Ver2.Security.Impl.AuthenticationService.CreateQlikJWTToken
    intent: Create a Qlik session JWT
    question: Can I get a JWT for Qlik from my current session?
  phrasing_ops: 7
  slug: cority-authentication-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The BatchRequest API from Cority — 1 operation(s) for batchrequest.
  name: Cority Batch Request API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.BatchRequest.Impl.BatchRequestService.Execute
    intent: Run a batch of requests
    question: How do I send a batch of requests to Enviance in one call?
  phrasing_ops: 1
  slug: cority-batchrequest-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Bulk API from Cority — 10 operation(s) for bulk.
  name: Cority Bulk API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.BatchesQuery
    intent: Query bulk batches
    question: Which bulk batches have been processed in Enviance?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.BatchFileInfo
    intent: Get a bulk batch's file info
    question: What files were included in a bulk batch?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.CreateBatch
    intent: Create a bulk batch from a file
    question: How do I start a bulk import by uploading a file?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.EventsQuery
    intent: Query events for a bulk batch
    question: What happened during a bulk batch's processing?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.FileInfo
    intent: Get a bulk import file info
    question: What is the state of a bulk import file I uploaded?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.SetCanceled
    intent: Cancel bulk batches
    question: How do I cancel bulk batches that are still running?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.SetPaused
    intent: Pause bulk batches
    question: Can I pause bulk batches that are processing?
  - id: Enviance.RestServices.Ver2.Bulk.Impl.BulkService.SetResumed
    intent: Resume paused bulk batches
    question: How do I resume bulk batches I paused?
  phrasing_ops: 10
  slug: cority-bulk-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Chemical API from Cority — 2 operation(s) for chemical.
  name: Cority Chemical API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalService.CreateChemical
    intent: Create a chemical
    question: How do I add a new chemical to the chemical database?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalService.GetChemical
    intent: Get a chemical
    question: How do I look up a chemical by its alias?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalService.UpdateChemical
    intent: Update a chemical
    question: How do I change a chemical's description or CAS number?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalService.DeleteChemical
    intent: Delete a chemical
    question: How do I remove a chemical from the database?
  phrasing_ops: 4
  slug: cority-chemical-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The ChemicalGroup API from Cority — 3 operation(s) for chemicalgroup.
  name: Cority Chemical Group API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalGroupService.CreateChemicalGroup
    intent: Create a chemical group
    question: How do I group chemicals together for reporting?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalGroupService.GetChemicalGroup
    intent: Get a chemical group
    question: What chemicals are in a chemical group?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalGroupService.UpdateChemicalGroup
    intent: Update a chemical group
    question: How do I change the chemicals in a group?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalGroupService.DeleteChemicalGroup
    intent: Delete a chemical group
    question: How do I remove a chemical group?
  phrasing_ops: 4
  slug: cority-chemicalgroup-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The ChemicalList API from Cority — 3 operation(s) for chemicallist.
  name: Cority Chemical List API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalListService.CreateChemicalList
    intent: Create a chemical list
    question: How do I create a chemical list for a chemical activity?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalListService.UpdateChemicalList
    intent: Update a chemical list
    question: How do I change the limits on chemicals in a list?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalListService.DeleteChemicalList
    intent: Delete a chemical list
    question: How do I delete a chemical list?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Chemicals.Impl.ChemicalListService.GetChemicalList
    intent: Get a chemical list
    question: What limits are set on chemicals in a chemical list?
  phrasing_ops: 4
  slug: cority-chemicallist-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Command API from Cority — 1 operation(s) for command.
  name: Cority Command API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Async.Impl.CommandService.GetCommand
    intent: Check the status of an asynchronous command
    question: Has the asynchronous command I submitted finished processing?
  - id: Enviance.RestServices.Ver2.Async.Impl.CommandService.DeleteCommand
    intent: Delete an asynchronous command
    question: Can I cancel an asynchronous command that is still running?
  phrasing_ops: 2
  slug: cority-command-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Compliance API from Cority — 3 operation(s) for compliance.
  name: Cority Compliance API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.CreateLocation
    intent: Create a location in the compliance model
    question: How do I add a new facility or unit to the compliance model?
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.GetLocation
    intent: Get a location in the compliance model
    question: What details are stored for a facility or unit in the compliance model?
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.UpdateLocation
    intent: Update a location in the compliance model
    question: How do I change the parent or custom field template of a facility?
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.DeleteLocation
    intent: Delete a location in the compliance model
    question: How do I remove a facility or unit from the compliance model?
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.GetOverrides
    intent: Get role and policy overrides for a location
    question: Which roles and policies are overridden for a facility?
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.UpdateOverrides
    intent: Set role and policy overrides on a location
    question: How do I assign specific roles and policies to a facility?
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.ComplianceService.DeleteOverrides
    intent: Clear overrides on a location
    question: How do I reset the role and policy overrides on a facility?
  phrasing_ops: 7
  slug: cority-compliance-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The CompliancePermissions API from Cority — 1 operation(s) for compliancepermissions.
  name: Cority Compliance Permissions API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.ComplianceModel.Impl.CompliancePermissionService.GetLocationPermissions
    intent: Get compliance permissions for a location
    question: What permissions does a location have in Enviance?
  phrasing_ops: 1
  slug: cority-compliancepermissions-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Data API from Cority — 10 operation(s) for data.
  name: Cority Data API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.GetCalculationPeriods
    intent: Get calculation periods for a date range
    question: How do I get the calculation periods for a given date range?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.GetCalculationRanges
    intent: Get calculation ranges for a date range
    question: What calculation ranges exist for a given date range?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.GetCalculationByDateRange
    intent: Get calculations for a date range
    question: How do I get the calculations for a specific date range?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.DeleteNonNumericData
    intent: Delete non-numeric data points
    question: How do I permanently delete non-numeric data points for a requirement?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.EnterNonNumericData
    intent: Enter non-numeric data points
    question: How do I record compliance for a non-numeric requirement?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.DeleteNumericData
    intent: Delete numeric data points
    question: How do I permanently delete numeric data points for a date range?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.EnterNumericData
    intent: Enter numeric data points
    question: How do I enter numeric data points for a parameter?
  - id: Enviance.RestServices.Ver2.Data.Impl.DataService.DownloadExcelData
    intent: Download an Excel template for numeric data
    question: How do I download an Excel template for numeric data?
  phrasing_ops: 10
  slug: cority-data-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Document API from Cority — 5 operation(s) for document.
  name: Cority Document API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.CreateDocument
    intent: Create a document
    question: How do I upload a new document to the document service?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.GetDocumentInfo
    intent: Get a document's details
    question: What are the details of a document by its path?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.UpdateDocument
    intent: Update a document
    question: How do I update an existing document's name or description?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.DeleteDocument
    intent: Delete a document
    question: How do I delete a document by its path?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.GetDocumentsBulk
    intent: Download several documents as a zip
    question: How do I download multiple documents as one zip file?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.CreateDocumentFolder
    intent: Create a document folder
    question: How do I create a folder to organize documents?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.GetDocumentFolder
    intent: Get a document folder's details
    question: What are the details of a document folder by its path?
  - id: Enviance.RestServices.Ver2.Documents.Impl.DocumentService.UpdateDocumentFolder
    intent: Update a document folder
    question: How do I rename or move an existing document folder?
  phrasing_ops: 9
  slug: cority-document-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The DomainWhitelistService API from Cority — 1 operation(s) for domainwhitelistservice.
  name: Cority Domain Whitelist Service API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.DomainWhitelist.Impl.DomainWhitelistService.GetDomainWhitelist
    intent: Get the domain whitelist
    question: Which domains are on the whitelist?
  phrasing_ops: 1
  slug: cority-domainwhitelistservice-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Eql API from Cority — 7 operation(s) for eql.
  name: Cority Eql API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.CreateDataView
    intent: Save an EQL query as a data view
    question: How do I save an EQL query so I can reuse it as a named data view?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.UpdateDataView
    intent: Update an EQL data view
    question: Can I change the query or title of an existing EQL data view?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.GetDataView
    intent: Get an EQL data view
    question: How do I look up an EQL data view by name?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.DeleteDataView
    intent: Delete an EQL data view
    question: How do I delete an EQL data view I no longer need?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.GetDataViewPublishConfigs
    intent: Get an EQL data view's publish configs
    question: How do I see how a saved EQL data view is set up to publish?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.UpdateDataViewPublishConfigs
    intent: Update an EQL data view's publish configs
    question: Can I change how a saved EQL data view publishes?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.GetDataPublishConnections
    intent: List EQL data publish connections
    question: Which EQL data views are connected to publish connections?
  - id: Enviance.RestServices.Ver2.Eql.Impl.EqlService.ExecuteAsync
    intent: Run an EQL query asynchronously
    question: Can I run a long-running EQL query and get the results later?
  phrasing_ops: 11
  slug: cority-eql-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Event API from Cority — 2 operation(s) for event.
  name: Cority Event API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Events.Impl.EventService.CreateEvent
    intent: Create an event in an event log
    question: How do I log an incident in an event log?
  - id: Enviance.RestServices.Ver2.Events.Impl.EventService.GetEvent
    intent: Get an event from an event log
    question: What are the details of an event in an event log?
  - id: Enviance.RestServices.Ver2.Events.Impl.EventService.UpdateEvent
    intent: Update an event in an event log
    question: How do I change an event's name or dates?
  - id: Enviance.RestServices.Ver2.Events.Impl.EventService.DeleteEvent
    intent: Delete an event from an event log
    question: How do I remove an event from an event log?
  phrasing_ops: 4
  slug: cority-event-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The FormTemplate API from Cority — 7 operation(s) for formtemplate.
  name: Cority Form Template API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.CreateFormTemplate
    intent: Create a form template
    question: How do I create a new form template in Enviance?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.GetFormTemplate
    intent: Get a form template
    question: What fields and validation does a form template have?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.UpdateFormTemplate
    intent: Update an existing form template
    question: How do I edit an existing form template without creating a new version?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.DeleteFormTemplate
    intent: Delete a form template
    question: How do I delete a form template I no longer need?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.UpdateFormTemplateCreateNewVersion
    intent: Create a new version of a form template
    question: How do I create a new version of a form template?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.RevertToVersion
    intent: Revert a form template to an earlier version
    question: How do I roll back a form template to an earlier version?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.GetFormTemplateVersion
    intent: Get one version of a form template
    question: What did a form template look like in a specific version?
  - id: Enviance.RestServices.Ver2.FormTemplates.Impl.FormTemplateService.DeleteFormTemplateVersion
    intent: Delete one version of a form template
    question: How do I delete a single version of a form template?
  phrasing_ops: 10
  slug: cority-formtemplate-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The MainMenuService API from Cority — 1 operation(s) for mainmenuservice.
  name: Cority Main Menu Service API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MainMenu.Impl.MainMenuService.GetMainMenu
    intent: Get the main menu
    question: What does the main menu look like for Enviance?
  phrasing_ops: 1
  slug: cority-mainmenuservice-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Material API from Cority — 2 operation(s) for material.
  name: Cority Material API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.Materials.Impl.MaterialService.CreateMaterial
    intent: Create a material
    question: How do I add a new chemical material to Enviance?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Materials.Impl.MaterialService.GetMaterial
    intent: Get a material
    question: What template and fields does a material use?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Materials.Impl.MaterialService.UpdateMaterial
    intent: Update a material
    question: Can I change the fields or chemicals of an existing material?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Materials.Impl.MaterialService.DeleteMaterial
    intent: Delete a material
    question: How do I remove a material?
  phrasing_ops: 4
  slug: cority-material-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The MaterialData API from Cority — 5 operation(s) for materialdata.
  name: Cority Material Data API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.Data.Impl.MaterialDataService.GetMaterialData
    intent: Get material activity data for a location
    question: How do I pull material activity data for a facility over a date range?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Data.Impl.MaterialDataService.DeleteMaterialData
    intent: Delete material data for a location
    question: How do I delete material data for a facility?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Data.Impl.MaterialDataService.DownloadMaterialData
    intent: Download material activity data for a facility
    question: How do I download material activity data for a facility?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Data.Impl.MaterialDataService.EnterMaterialData
    intent: Enter material activity data for a facility
    question: How do I enter material activity data for a facility?
  - id: Enviance.RestServices.Ver2.MaterialActivity.Data.Impl.MaterialDataService.UploadMaterialData
    intent: Upload an Excel template of material activity data
    question: How do I upload an Excel template of material activity data?
  phrasing_ops: 5
  slug: cority-materialdata-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The MaterialGroup API from Cority — 3 operation(s) for materialgroup.
  name: Cority Material Group API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialGroups.Impl.MaterialGroupService.CreateMaterialGroup
    intent: Create a material group
    question: How do I group materials together so I can track them as one?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialGroups.Impl.MaterialGroupService.GetMaterialGroup
    intent: Get a material group
    question: What materials are in a material group?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialGroups.Impl.MaterialGroupService.UpdateMaterialGroup
    intent: Update a material group
    question: How do I rename a material group or change its materials?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialGroups.Impl.MaterialGroupService.DeleteMaterialGroup
    intent: Delete a material group
    question: How do I remove a material group?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialGroups.Impl.MaterialGroupService.GetDependentMacs
    intent: List materials in a material group
    question: Which materials belong to a material group?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialGroups.Impl.MaterialGroupService.UpdateDependentMac
    intent: Set the materials in a material group
    question: How do I replace the materials in a material group?
  phrasing_ops: 6
  slug: cority-materialgroup-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The MaterialProperty API from Cority — 2 operation(s) for materialproperty.
  name: Cority Material Property API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialProperties.Impl.MaterialPropertyService.CreateMaterialProperty
    intent: Create a material property
    question: How do I define a new property for a chemical, like a formula-based primary property?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialProperties.Impl.MaterialPropertyService.GetMaterialProperty
    intent: Get a material property
    question: How do I look up a material property by name?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialProperties.Impl.MaterialPropertyService.UpdateMaterialProperty
    intent: Update a material property
    question: How do I change the formula script of an existing material property?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialProperties.Impl.MaterialPropertyService.DeleteMaterialProperty
    intent: Delete a material property
    question: How do I remove a material property I no longer use?
  phrasing_ops: 4
  slug: cority-materialproperty-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The MaterialTemplate API from Cority — 2 operation(s) for materialtemplate.
  name: Cority Material Template API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialTemplates.Impl.MaterialTemplateService.CreateMaterialTemplate
    intent: Create a material template
    question: How do I create a new material template for a chemical or substance?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialTemplates.Impl.MaterialTemplateService.GetMaterialTemplate
    intent: Get a material template
    question: What fields and description does a material template have?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialTemplates.Impl.MaterialTemplateService.UpdateMaterialTemplate
    intent: Update a material template
    question: How do I change the fields on an existing material template?
  - id: Enviance.RestServices.Ver2.MaterialActivity.MaterialTemplates.Impl.MaterialTemplateService.DeleteMaterialTemplate
    intent: Delete a material template
    question: How do I delete a material template I no longer use?
  phrasing_ops: 4
  slug: cority-materialtemplate-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Message API from Cority — 2 operation(s) for message.
  name: Cority Message API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Messages.Impl.MessageService.CreateMessage
    intent: Send a message to a recipient's inbox
    question: How do I send a notification to a user's Enviance inbox?
  - id: Enviance.RestServices.Ver2.Messages.Impl.MessageService.GetMessage
    intent: Read a message from the inbox
    question: How do I read a message from my Enviance inbox?
  - id: Enviance.RestServices.Ver2.Messages.Impl.MessageService.DeleteMessage
    intent: Delete a message from the inbox
    question: How do I delete a message from my inbox?
  phrasing_ops: 3
  slug: cority-message-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Package API from Cority — 5 operation(s) for package.
  name: Cority Package API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.CreatePackage
    intent: Create a package
    question: How do I add a new package to the environment?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.GetPackage
    intent: Get a package
    question: What are the details of a package?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.UpdatePackage
    intent: Update a package
    question: Can I rename or change a package's description?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.DeletePackage
    intent: Delete a package
    question: How do I remove a package?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.GetPackageAppData
    intent: Get a package's app data
    question: How do I read a key-value pair stored in a package?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.SavePackageAppData
    intent: Save a package's app data
    question: How do I store a key-value pair in a package?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.DeletePackageAppData
    intent: Delete a package's app data
    question: How do I remove a key-value pair from a package?
  - id: Enviance.RestServices.Ver2.Packages.Impl.PackageService.CreatePackageItem
    intent: Add an item to a package
    question: How do I add a new item to an existing package?
  phrasing_ops: 11
  slug: cority-package-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Portal API from Cority — 13 operation(s) for portal.
  name: Cority Portal API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.GetPageGroupAllNestedByCurrentUser
    intent: Get my portal dashboard with nested page groups
    question: What does my portal dashboard look like with all page groups nested?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.GetPageGroups
    intent: List my portal page groups
    question: Which page groups exist in my portal?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.CreatePageGroup
    intent: Create a page group in my portal
    question: How do I create a new page group in the portal?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.GetPageGroup
    intent: Get one portal page group
    question: What are the details of a specific page group?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.UpdatePageGroup
    intent: Update a portal page group
    question: Can I rename or change a page group's properties?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.DeletePageGroup
    intent: Delete a portal page group
    question: How do I remove a page group from my portal?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.GetPages
    intent: List the pages in a page group
    question: What pages are in a particular page group?
  - id: Enviance.RestServices.Ver2.Portal.Impl.PortalService.CreatePage
    intent: Create a page in a page group
    question: How do I add a new page to a page group?
  phrasing_ops: 27
  slug: cority-portal-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Report API from Cority — 1 operation(s) for report.
  name: Cority Report API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Reports.Impl.ReportService.ExecuteReportCommand
    intent: Run a report
    question: How do I run a report by its ID?
  phrasing_ops: 1
  slug: cority-report-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Requirement API from Cority — 4 operation(s) for requirement.
  name: Cority Requirement API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Requirements.Impl.RequirementService.CreateRequirement
    intent: Create a requirement
    question: How do I create a new requirement in Enviance?
  - id: Enviance.RestServices.Ver2.Requirements.Impl.RequirementService.GetRequirement
    intent: Get a requirement
    question: How do I look up one requirement by its path?
  - id: Enviance.RestServices.Ver2.Requirements.Impl.RequirementService.UpdateRequirement
    intent: Update a requirement
    question: How do I change the responsible user on an existing requirement?
  - id: Enviance.RestServices.Ver2.Requirements.Impl.RequirementService.DeleteRequirement
    intent: Delete a requirement
    question: Can I delete a requirement I no longer need?
  - id: Enviance.RestServices.Ver2.Requirements.Impl.RequirementService.CalcGraphForRequirement
    intent: Calculate a requirement's graph
    question: How do I calculate the graph for a requirement or material?
  - id: Enviance.RestServices.Ver2.Requirements.Impl.RequirementService.DoRecalculation
    intent: Recalculate requirements
    question: How do I recalculate requirements for a date range?
  phrasing_ops: 6
  slug: cority-requirement-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The ScimIdentity API from Cority — 9 operation(s) for scimidentity.
  name: Cority SCIM Identity API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.CreateGroup
    intent: Create a group in the SCIM identity service
    question: How do I create a new group for SCIM user provisioning?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.ListGroups
    intent: List groups matching a filter
    question: Which groups match a SCIM filter?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.GetGroup
    intent: Get a SCIM group
    question: Can I fetch a group's details by its SCIM ID?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.UpdatePartialGroup
    intent: Patch a group's attributes
    question: How do I change just a few attributes of a group?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.UpdateGroup
    intent: Replace a group's full definition
    question: How do I replace a group's entire definition?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.DeleteGroup
    intent: Delete a group
    question: How do I delete a SCIM group?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.GetSchemas
    intent: List SCIM schemas
    question: What SCIM schemas does the identity service support?
  - id: Enviance.RestServices.Ver2.Scim.Impl.ScimIdentityService.GetSchema
    intent: Get one SCIM schema
    question: What does a specific SCIM schema look like?
  phrasing_ops: 15
  slug: cority-scimidentity-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Security API from Cority — 6 operation(s) for security.
  name: Cority Security API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.CreateGroup
    intent: Create a user group
    question: How do I create a new group of users in Enviance?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.GetGroup
    intent: Get a user group
    question: What rights and members does a particular group have?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.UpdateGroup
    intent: Update a user group
    question: How do I rename or change the rights of an existing group?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.DeleteGroup
    intent: Delete a user group
    question: How do I delete a user group?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.GetGroupMembers
    intent: List a group's members
    question: Who are the members of a given group?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.SetGroupMembers
    intent: Replace a group's members
    question: How do I replace every member of a group with a new list?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.AddGroupMembers
    intent: Add users to a group
    question: How do I add several users to a group at once?
  - id: Enviance.RestServices.Ver2.Security.Impl.SecurityService.RemoveGroupMember
    intent: Remove a user from a group
    question: How do I take one user out of a group?
  phrasing_ops: 11
  slug: cority-security-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Sync API from Cority — 1 operation(s) for sync.
  name: Cority Sync API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Sync.SyncService.GetLastChanges
    intent: Get the last changes to Enviance data
    question: What changed since my last sync with Enviance?
  phrasing_ops: 1
  slug: cority-sync-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Tag API from Cority — 2 operation(s) for tag.
  name: Cority Tag API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.TaggingObjects.Tag.Impl.TagService.CreateTag
    intent: Create a tag
    question: How do I create a new tag in Enviance?
  - id: Enviance.RestServices.Ver2.TaggingObjects.Tag.Impl.TagService.GetTag
    intent: Get a tag
    question: How do I look up a tag by its name or ID?
  - id: Enviance.RestServices.Ver2.TaggingObjects.Tag.Impl.TagService.UpdateTag
    intent: Update a tag
    question: How do I rename an existing tag?
  - id: Enviance.RestServices.Ver2.TaggingObjects.Tag.Impl.TagService.DeleteTag
    intent: Delete a tag
    question: How do I delete a tag?
  phrasing_ops: 4
  slug: cority-tag-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The TagScheme API from Cority — 2 operation(s) for tagscheme.
  name: Cority Tag Scheme API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.TaggingObjects.TagScheme.Impl.TagSchemeService.CreateTagScheme
    intent: Create a tag scheme
    question: How do I create a new tag scheme for organizing tags?
  - id: Enviance.RestServices.Ver2.TaggingObjects.TagScheme.Impl.TagSchemeService.GetTagScheme
    intent: Get a tag scheme
    question: What name and description does a given tag scheme have?
  - id: Enviance.RestServices.Ver2.TaggingObjects.TagScheme.Impl.TagSchemeService.UpdateTagScheme
    intent: Update a tag scheme
    question: How do I rename an existing tag scheme?
  - id: Enviance.RestServices.Ver2.TaggingObjects.TagScheme.Impl.TagSchemeService.DeleteTagScheme
    intent: Delete a tag scheme
    question: How do I delete a tag scheme I no longer use?
  phrasing_ops: 4
  slug: cority-tagscheme-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Task API from Cority — 5 operation(s) for task.
  name: Cority Task API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.CreateTask
    intent: Create a task
    question: How do I create a recurring task to check steam valves monthly?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.GetTask
    intent: Get a task
    question: What is the due date and assignees of a task?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.UpdateTask
    intent: Update a task
    question: How do I change the due date of an existing task?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.DeleteTask
    intent: Delete a task
    question: How do I delete a task definition?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.ExportTaskAsICal
    intent: Export a task as iCalendar
    question: Can I export a task to my calendar as an iCalendar file?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.GetTaskOccurrence
    intent: Get a task occurrence
    question: What are the details of one occurrence of a recurring task?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.GetTaskOccurrenceByObject
    intent: Get a task occurrence for an object
    question: How do I see one occurrence of a task on a specific object?
  - id: Enviance.RestServices.Ver2.Tasks.Impl.TaskService.CompleteTaskOccurrence
    intent: Complete a task occurrence
    question: How do I mark a task occurrence as completed?
  phrasing_ops: 8
  slug: cority-task-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The UOMService API from Cority — 4 operation(s) for uomservice.
  name: Cority UOM Service API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.CreateUOM
    intent: Create a unit of measure
    question: How do I add a new unit of measure to the compliance model?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.GetUOM
    intent: Get a unit of measure
    question: What is the definition of a particular unit of measure?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.UpdateUOM
    intent: Update a unit of measure
    question: Can I rename an existing unit of measure?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.DeleteUOM
    intent: Delete a unit of measure
    question: How do I remove a unit of measure I no longer use?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.CreateUOMCategory
    intent: Create a unit of measure category
    question: How do I create a category for grouping units of measure?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.GetUOMCategory
    intent: Get a unit of measure category
    question: What units belong to a given unit category?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.UpdateUOMCategory
    intent: Update a unit of measure category
    question: Can I rename a unit category?
  - id: Enviance.RestServices.Ver2.UOM.Impl.UOMService.DeleteUOMCategory
    intent: Delete a unit of measure category
    question: How do I remove a unit category?
  phrasing_ops: 8
  slug: cority-uomservice-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The UUID API from Cority — 2 operation(s) for uuid.
  name: Cority UUID API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.UUID.Impl.UUIDService.GetCurrentSessionInfo
    intent: Get the current session info
    question: What session info does the current user have open?
  - id: Enviance.RestServices.Ver2.UUID.Impl.UUIDService.GetUserAttributes
    intent: Get a user's attributes
    question: How do I look up a user's attributes by name or ID?
  phrasing_ops: 2
  slug: cority-uuid-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Wab API from Cority — 1 operation(s) for wab.
  name: Cority Wab API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Wab.WabService.LastFormConfigChanges
    intent: Get the last form config changes
    question: What changed in a form's configuration most recently?
  phrasing_ops: 1
  slug: cority-wab-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Workflow API from Cority — 18 operation(s) for workflow.
  name: Cority Workflow API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.CreateWorkflow
    intent: Create a workflow
    question: How do I create a new workflow with a due date and comment?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.GetWorkflow
    intent: Get a workflow
    question: What are the details of a specific workflow?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.UpdateWorkflow
    intent: Update a workflow
    question: How do I change the name or due date of an existing workflow?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.DeleteWorkflow
    intent: Delete a workflow
    question: How do I delete a single workflow?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.GetWorkflowAttachments
    intent: List attachments on a workflow
    question: Which attachments are attached to a workflow?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.GenerateWorkflowAttachmentUploadUrl
    intent: Get a URL to upload a workflow attachment
    question: How do I upload a file to a workflow?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.GetWorkflowAttachment
    intent: Get a workflow attachment
    question: How do I download a file attached to a workflow?
  - id: Enviance.RestServices.Ver2.Workflows.Impl.WorkflowService.DeleteWorkflowAttachment
    intent: Delete a workflow attachment
    question: How do I remove a file from a workflow?
  phrasing_ops: 26
  slug: cority-workflow-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The WorkflowRole API from Cority — 3 operation(s) for workflowrole.
  name: Cority Workflow Role API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.Workflows.Role.Impl.WorkflowRoleService.CreateWorkflowRole
    intent: Create a workflow role
    question: How do I create a new role for people to take on workflows?
  - id: Enviance.RestServices.Ver2.Workflows.Role.Impl.WorkflowRoleService.GetWorkflowRole
    intent: Get a workflow role
    question: What are the details of a workflow role?
  - id: Enviance.RestServices.Ver2.Workflows.Role.Impl.WorkflowRoleService.UpdateWorkflowRole
    intent: Update a workflow role
    question: How do I rename or change the members of a workflow role?
  - id: Enviance.RestServices.Ver2.Workflows.Role.Impl.WorkflowRoleService.DeleteWorkflowRole
    intent: Delete a workflow role
    question: How do I delete a workflow role?
  - id: Enviance.RestServices.Ver2.Workflows.Role.Impl.WorkflowRoleService.CopyWorkflowRole
    intent: Copy a workflow role
    question: How do I duplicate a workflow role with a new name?
  phrasing_ops: 5
  slug: cority-workflowrole-api
- baseURL: https://api.enviance.com
  baseurl_source: declared
  description: The Custom Field API from Cority — 3 operation(s) for custom field.
  name: Cority Custom Field API
  phrasing_intents:
  - id: Enviance.RestServices.Ver2.CustomFields.Impl.CustomFieldService.CreateCustomField
    intent: Create a custom field
    question: How do I add a new custom field to a record type?
  - id: Enviance.RestServices.Ver2.CustomFields.Impl.CustomFieldService.GetCustomField
    intent: Get a custom field
    question: How do I look up one custom field by name or ID?
  - id: Enviance.RestServices.Ver2.CustomFields.Impl.CustomFieldService.PartialUpdateCustomField
    intent: Update a custom field
    question: How do I rename a custom field or change its caption?
  - id: Enviance.RestServices.Ver2.CustomFields.Impl.CustomFieldService.DeleteCustomField
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  - id: Enviance.RestServices.Ver2.CustomFields.Impl.CustomFieldService.GetCustomFieldList
    intent: Look up several custom fields
    question: How do I fetch a batch of custom fields by their IDs or names?
  - id: Enviance.RestServices.Ver2.CustomFields.Impl.CustomFieldService.UpdateCustomFieldBulkPartial
    intent: Update many custom fields at once
    question: How do I rename several custom fields in one request?
  phrasing_ops: 6
  slug: cority-custom-field-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/cority/capabilities/cority-capability-edges.yml
  title: Cority Business Capability Map
  type: CapabilityMap
  url: capabilities/cority-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cority/agentic-access/cority-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cority-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/cority/plans/cority-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cority-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cority/rules/cority-rules.yml
  title: ''
  type: Spectral
  url: rules/cority-rules.yml
- group: design
  href: https://artifacts.apis.io/cority/vocabulary/cority-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cority-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cority/data-model/cority-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cority-data-model.yml
- group: design
  href: https://artifacts.apis.io/cority/errors/cority-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cority-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/cority/well-known/cority-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cority-status-security.txt
- group: agent
  href: https://artifacts.apis.io/cority/well-known/cority-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cority-well-known.yml
- group: other
  href: https://artifacts.apis.io/cority/hosts/cority-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cority-hosts.yml
- group: build
  href: https://artifacts.apis.io/cority/integrations/cority-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cority-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cority/vendors/cority-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cority-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.cority.com/security/
- group: auth
  href: https://artifacts.apis.io/cority/authentication/cority-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cority-authentication.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cority.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.cority.com/feed/
- group: company
  title: ''
  type: Website
  url: https://cority.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.enviance.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cority.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cority.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.cority.com/our-people/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cority.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.enviance.com/swagger
- group: company
  title: ''
  type: Blog
  url: https://www.cority.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.cority.com/contact-us/
- group: start
  title: ''
  type: SignUp
  url: https://www.cority.com/get-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cority.com/legal-center/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cority.com/legal-center/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cority.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.cority.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.cority.com/legal-center/security
- group: auth
  href: https://artifacts.apis.io/cority/security/cority-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cority-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cority/security/cority-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cority-trust-center.yml
- group: design
  href: https://artifacts.apis.io/cority/conformance/cority-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cority-conformance.yml
- group: design
  href: https://artifacts.apis.io/cority/lifecycle/cority-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cority-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cority/llms/cority-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cority-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cority/terms/cority-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cority-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cority/privacy/cority-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cority-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cority/compliance/cority-compliance.yml
  title: ''
  type: Attestations
  url: compliance/cority-compliance.yml
- group: other
  href: https://artifacts.apis.io/cority/eligibility/cority-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cority-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cority/ai-preferences/cority-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cority-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cority/data-license/cority-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cority-data-license.yml
created: '2026-07-17'
description: Cority is an enterprise Environmental, Health, Safety, and Quality (EHSQ) and sustainability software provider, founded in 1985 as Medgate and headquartered in Toronto, Canada. Its CorityOne platform converges occupational health, safety and incident management, industrial hygiene, environmental and ESG/sustainability reporting, quality, and audit/compliance management for more than 1,500 enterprise organizations worldwide, layered with its Cortex AI agents. Cority exposes RESTful integration through the Cority Enviance API (Swagger-documented), used to connect CorityOne with corporate and third-party systems under a Connectors license.
finops:
- has_sources: true
  method: derived
  name: Cority Finops
  primary_unit: ''
  service_category: ''
  slug: cority-finops
  template: true
image: https://www.cority.com/wp-content/uploads/2025/06/Cority_Logo_RGB_orange.svg
layout: provider
modified: '2026-10-06'
name: Cority
nav: Providers
network: true
overview: 'Cority publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including Activity API, Authentication API, Batch Request API, and 36 more. Tagged areas include Company, Environmental Health and Safety, EHS, Sustainability, and ESG.


  The Cority catalog on APIs.io includes 1 Spectral governance ruleset.


  Cority''s developer surface includes authentication, engineering blog, documentation, API reference, support, signup flow, and 36 more developer resources.'
plans:
- name: Cority Plans Pricing
  plan_count: 2
  slug: cority-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Cority Rate Limits
  slug: cority-rate-limits
rules:
- authorship: generated
  effective_rule_count: 48
  extends:
  - spectral:oas
  name: Cority API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: cority-rules
score:
  band: developing
  composite: 50.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 12.1
      score: 24.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.4
  coverage:
    artifact_dirs: 36
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 70.2
    contract_governance: 35.6
    contract_quality: 48.6
    developer_ergonomics: 34.9
    discoverability: 87.5
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cority/cority-2026-07-25T210437.png
security:
- kind: authentication
  name: Cority Authentication
  slug: cority-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Cority Domain Security
  slug: cority-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cority Trust Center
  slug: cority-trust-center
  summary_line: ISO/IEC 27001, ISO/IEC 27017:2015, ISO/IEC 27018:2019, ISO 9001
slug: cority
tags:
- Company
- Environmental Health and Safety
- EHS
- Sustainability
- ESG
- Occupational Health
- Quality Management
- Compliance
- Enterprise Software
website: https://cority.com
---
