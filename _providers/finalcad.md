---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.finalcad.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.orisha.com/fr/construction/logiciel/finalcad — a different registrable domain (finalcad.com -> orisha.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 35.8
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Authentication API from Finalcad — 2 operation(s) for authentication.
  name: Finalcad Authentication API
  phrasing_intents:
  - id: getUserToken
    intent: Get a user token for the API
    question: How do I get a user token to call the Finalcad One API?
  - id: getConnectedUser
    intent: Get my user information
    question: What user information is available for the connected user?
  phrasing_ops: 2
  slug: finalcad-authentication-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Chunk Upload API from Finalcad — 4 operation(s) for chunk upload.
  name: Finalcad Chunk Upload API
  phrasing_intents:
  - id: chunkUploadInit
    intent: Start a chunked media upload
    question: How do I begin uploading a media file over 5 MB to Finalcad One?
  - id: chunkUploadAbort
    intent: Abort a chunked upload
    question: How do I cancel a chunked upload that's in progress?
  - id: chunkUploadUpload
    intent: Upload a chunk of a media file
    question: How do I upload a part of a large file during a chunked upload?
  - id: chunkUploadTerminate
    intent: Finish a chunked upload
    question: How do I finalize a chunked upload once all parts are sent?
  phrasing_ops: 4
  slug: finalcad-chunk-upload-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Companies API from Finalcad — 4 operation(s) for companies.
  name: Finalcad Companies API
  phrasing_intents:
  - id: companiesGetProjectCompaniesList
    intent: List companies in a project
    question: Which companies are deployed on my construction project?
  - id: companiesUpdateProjectCompanyName
    intent: Rename companies on a project
    question: How do I rename a company that is already on a construction project?
  - id: companiesDeleteProjectCompanies
    intent: Remove companies from a project
    question: Can I remove several companies from a project at once?
  - id: companiesCreateProjectCompanies
    intent: Add new companies to a project
    question: How do I add new companies to a project?
  - id: companiesGetCompanyInfo
    intent: Get a company's name in a project
    question: What is the name of a company in my project?
  - id: companiesAddMembers
    intent: Add members to a project company
    question: How do I add existing project members to one of the project's companies?
  - id: companiesRemoveMembers
    intent: Remove members from a project company
    question: Can I take users off a company on a project?
  phrasing_ops: 7
  slug: finalcad-companies-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Datasets API from Finalcad — 3 operation(s) for datasets.
  name: Finalcad Datasets API
  phrasing_intents:
  - id: datasetsGetDatasets
    intent: List active data datasets
    question: Which datasets are active for my organization?
  - id: datasetsPostDatasets
    intent: Set the active datasets for an organization
    question: How do I turn on the Observations and Users datasets for my organization?
  - id: datasetsGetDatasetContent
    intent: Get the content of an active dataset
    question: Can I download the content of an active dataset?
  - id: datasetsGetDatasetUrl
    intent: Get a download URL for an active dataset
    question: Where do I download an active dataset from?
  phrasing_ops: 4
  slug: finalcad-datasets-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Discussion groups API from Finalcad — 6 operation(s) for discussion groups.
  name: Finalcad Discussion groups API
  phrasing_intents:
  - id: discussionGroupsCreateDiscussionGroups
    intent: Create a discussion group
    question: How do I create a discussion group for selected project members?
  - id: discussionGroupsGetDiscussionGroups
    intent: List discussion groups in a project
    question: Which discussion groups exist in my Finalcad project?
  - id: discussionGroupsGetDiscussionGroupsForAnItem
    intent: Find which groups an item is shared in
    question: In which discussion groups is an observation or form shared?
  - id: discussionGroupsGetDiscussionGroup
    intent: Get a discussion group
    question: What members and plans belong to a discussion group?
  - id: discussionGroupsUpdateDiscussionGroup
    intent: Rename a discussion group
    question: Can I rename an existing discussion group?
  - id: discussionGroupsAddMembersToDiscussionGroup
    intent: Add members to a discussion group
    question: Can I add more people to an existing discussion group?
  - id: discussionGroupsAddDiscussionGroupMessage
    intent: Post a message to a discussion group
    question: How do I post a comment in a discussion group?
  - id: discussionGroupsGetDiscussionGroupMessages
    intent: Read a discussion group's messages
    question: What has been said in a discussion group?
  phrasing_ops: 9
  slug: finalcad-discussion-groups-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Documents API from Finalcad — 3 operation(s) for documents.
  name: Finalcad Documents API
  phrasing_intents:
  - id: documentsCreateDocumentOrFolders
    intent: Create a document or folder in a project
    question: How do I add a new folder to organize files in a Finalcad project?
  - id: documentsGetDocumentsAndFolders
    intent: List documents and folders in a project
    question: What folders and documents already exist in my project?
  - id: documentsGetDocumentsAndFoldersByParent
    intent: Browse project documents and folders by parent
    question: What is already deployed in my project's document module before I add more?
  - id: documentsGetDocumentOrFolder
    intent: Get a document or folder
    question: Can I look up one document or folder by its ID?
  - id: documentsUpdateDocumentOrFolder
    intent: Rename or move a document or folder
    question: How do I rename a document or folder in a project?
  - id: documentsDeleteDocumentOrFolder
    intent: Delete a document or folder
    question: Can I delete a folder of documents?
  phrasing_ops: 6
  slug: finalcad-documents-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Exports API from Finalcad — 5 operation(s) for exports.
  name: Finalcad Exports API
  phrasing_intents:
  - id: exportsCreateCustomReportForForms
    intent: Generate a single form report from a custom template
    question: How do I produce a report for one form instance using a custom report template?
  - id: exportsCreateFormsUnitExportInPdf
    intent: Start a unit PDF report for form instances
    question: How do I start a PDF report for a selection of form instances?
  - id: exportsGetFormsUnitExportInPdf
    intent: Get the download URL of a generated forms PDF
    question: Where do I download the forms PDF report I asked to be generated?
  - id: exportsCreateFormsExportInXlsx
    intent: Export selected form instances to an Excel file
    question: How can I get my form instances into an Excel spreadsheet?
  - id: exportsCreateObservationsExportInXlsx
    intent: Export observations to an Excel file
    question: Can I export observations for one trade or plan to Excel?
  phrasing_ops: 5
  slug: finalcad-exports-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Forms API from Finalcad — 11 operation(s) for forms.
  name: Finalcad Forms API
  phrasing_intents:
  - id: formsCreateAnswer
    intent: Fill in a field on a form
    question: How do I fill in a field on a form from the API?
  - id: formsLinkItemToAnswer
    intent: Link an observation or form to a control answer
    question: Can I link an observation to a control field answer on a form?
  - id: formsUpdateAnswer
    intent: Update an existing form answer
    question: How do I change a response I already gave on a form?
  - id: formsDeleteAnswer
    intent: Delete a form answer
    question: How do I delete an answer from a form?
  - id: formsLinkFileToAnswer
    intent: Attach an uploaded file to a form answer
    question: Can I attach a file I already uploaded to a form answer?
  - id: formsUnlinkFileToAnswer
    intent: Detach files from a form answer
    question: Can I detach a file from a signature answer?
  - id: formsGetProjectFormsList
    intent: List a project's form templates
    question: Which form templates exist in my project?
  - id: formsCreateForm
    intent: Create a form from a template
    question: How can I create a new form in a project from a template?
  phrasing_ops: 14
  slug: finalcad-forms-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Languages API from Finalcad — 1 operation(s) for languages.
  name: Finalcad Languages API
  phrasing_intents:
  - id: languagesGetLanguages
    intent: List languages usable for libraries
    question: Which languages can I use for library items?
  phrasing_ops: 1
  slug: finalcad-languages-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Libraries API from Finalcad — 19 operation(s) for libraries.
  name: Finalcad Libraries API
  phrasing_intents:
  - id: getListOfTimeZones
    intent: List available time zones
    question: Which time zones can I choose for a project?
  - id: librariesObservationLibraryAddOrUpdateOrganizationCommonObservations
    intent: Add or update organization common observations
    question: How do I add a model to my organization's common observations library?
  - id: librariesObservationLibraryDeleteOrganizationCommonObservations
    intent: Delete organization common observations
    question: Can I remove specific models from my organization's common observations?
  - id: librariesFormTemplatesGetOrganizationFormTemplates
    intent: List form templates in an organization
    question: Which form templates exist in my organization?
  - id: librariesFormTemplatesGetFormTemplate
    intent: Get one form template
    question: How do I see the full description of a single form template?
  - id: librariesFormTemplatesGetCustomTemplateAssociationInformation
    intent: Get form-to-custom-report associations
    question: Which custom report is linked to a given form template?
  - id: librariesFormTemplatesSetOrganizationFormTemplateCustomReportAssociation
    intent: Attach a custom report to a form template
    question: How do I attach an uploaded custom report template to a form template?
  - id: librariesFormTemplatesGetFormTemplatesStatuses
    intent: List statuses of a form template
    question: What statuses are defined for a given form template?
  phrasing_ops: 26
  slug: finalcad-libraries-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Locations API from Finalcad — 7 operation(s) for locations.
  name: Finalcad Locations API
  phrasing_intents:
  - id: locationsUpdateFolder
    intent: Rename or move a folder
    question: How do I move a folder under another parent folder?
  - id: locationsDeleteFolder
    intent: Delete a folder
    question: How do I delete a folder from a project?
  - id: locationsGetFolderTree
    intent: List a project's folder hierarchy
    question: What folders exist in my project?
  - id: locationsCreateFolder
    intent: Create a folder for organizing plans
    question: How do I create a folder to organize my plans?
  - id: locationsGetFolderContent
    intent: List what a folder contains
    question: What plans and subfolders sit inside a given folder?
  - id: locationsGetPlanTree
    intent: List a project's plan hierarchy
    question: What plans exist in my project?
  - id: locationsCreatePlans
    intent: Add a plan to a project
    question: How do I add a new plan to a project once I have its media ID?
  - id: locationsUploadIfc
    intent: Upload an IFC or RVT file in chunks
    question: How do I upload a large IFC file for a plan?
  phrasing_ops: 12
  slug: finalcad-locations-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Medias API from Finalcad — 3 operation(s) for medias.
  name: Finalcad Medias API
  phrasing_intents:
  - id: uploadMedias
    intent: Upload a media file under 5 MB
    question: How do I upload a small media file for a plan?
  - id: getMediaResource
    intent: Download a media file under 10 MB
    question: How do I download a media file I uploaded?
  - id: getMediaResourceUrl
    intent: Get a downloadable URL for a media file
    question: How do I get a link to download a media file?
  phrasing_ops: 3
  slug: finalcad-medias-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Medias handeling API from Finalcad — 6 operation(s) for medias handeling.
  name: Finalcad Medias handeling API
  phrasing_intents:
  - id: mediasHandelingGetMediaResource
    intent: Get a media resource (obsolete)
    question: How do I download a media file through the old media resource endpoint?
  - id: mediasHandelingChunkUploadInit
    intent: Initialize a chunked media upload (obsolete)
    question: How do I start a chunked upload for a large media file in a Finalcad One project?
  - id: mediasHandelingUploadMedias
    intent: Upload a media file (obsolete)
    question: How do I upload a media file under a project?
  - id: mediasHandelingChunkUploadAbort
    intent: Abort a chunked media upload (obsolete)
    question: How do I cancel a chunked upload in progress?
  - id: mediasHandelingChunkUploadUpload
    intent: Upload a chunk of a media file (obsolete)
    question: How do I upload one part of a large media file?
  - id: mediasHandelingChunkUploadTerminate
    intent: Finish a chunked media upload (obsolete)
    question: How do I finalize a chunked upload?
  phrasing_ops: 6
  slug: finalcad-medias-handeling-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Meetings API from Finalcad — 2 operation(s) for meetings.
  name: Finalcad Meetings API
  phrasing_intents:
  - id: meetingsGetMeetings
    intent: List a project's meetings
    question: What meetings have been held on a construction project?
  - id: meetingsGetMeetingDetails
    intent: Get a meeting's details
    question: What were the attendees and agenda of a specific project meeting?
  phrasing_ops: 2
  slug: finalcad-meetings-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Members API from Finalcad — 7 operation(s) for members.
  name: Finalcad Members API
  phrasing_intents:
  - id: membersGetUserInformation
    intent: Get a member's information
    question: How do I look up a user's details in my organization?
  - id: membersAddMembers
    intent: Add members to an organization
    question: How do I invite new people to my organization?
  - id: membersChangeRole
    intent: Change one member's role
    question: Can I change a single member's role in my organization?
  - id: membersChangeSeveralRoles
    intent: Change roles for several members
    question: Can I change roles for many members at once?
  - id: membersGetMembers
    intent: List members of an organization
    question: Which users are in my organization and what roles do they hold?
  - id: membersGetRoles
    intent: List organization roles
    question: What roles can I assign to members in my organization?
  - id: membersRemoveMembers
    intent: Remove members from an organization
    question: How do I remove someone from my organization?
  phrasing_ops: 7
  slug: finalcad-members-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Modules API from Finalcad — 20 operation(s) for modules.
  name: Finalcad Modules API
  phrasing_intents:
  - id: modulesGetModuleColors
    intent: List colors usable for modules
    question: Which colors can I use when creating a module?
  - id: modulesGetModuleIcons
    intent: List icon names usable for modules
    question: What icon names can I pick for a module?
  - id: modulesGetModuleSuggestions
    intent: List predefined modules for custom creation
    question: What predefined modules can I base a custom module on?
  - id: modulesFormsGetFormCategories
    intent: List form categories in a project
    question: Which form categories exist in my project?
  - id: modulesObservationsCreateCommonObservation
    intent: Create a common observation for a trade
    question: How do I add a reusable common observation for a trade?
  - id: modulesObservationsGetProjectCommonObservation
    intent: Get a common observation model
    question: What are the details of one common observation model?
  - id: modulesFormsGetFormModules
    intent: List form modules in a project
    question: Which form modules exist in my project?
  - id: modulesFormsUpdateFormModule
    intent: Update a forms module
    question: How do I rename a forms module in my project?
  phrasing_ops: 24
  slug: finalcad-modules-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Observations API from Finalcad — 6 operation(s) for observations.
  name: Finalcad Observations API
  phrasing_intents:
  - id: observationsUpdateObservation
    intent: Update an observation
    question: Can I change an observation's priority or status through the API?
  - id: observationsAddImageObservation
    intent: Attach an image to an observation
    question: Can I add a photo to an observation?
  - id: observationsGetProjectObservationsList
    intent: List observations in a project
    question: What observations exist in a project?
  - id: observationsCreateObservation
    intent: Create an observation
    question: How do I log a new observation on a construction project?
  - id: observationsGetFilteredObservationIds
    intent: Find observation IDs by filter
    question: Which observations match a given status or trade?
  - id: observationsGetObservationDetails
    intent: Get an observation
    question: What priority, status and assignee does a given observation have?
  - id: observationsAddObservationComment
    intent: Comment on an observation
    question: Can I post a comment on an observation?
  - id: observationsGetObservationMessages
    intent: Read an observation's messages
    question: What comments and activity has an observation received?
  phrasing_ops: 8
  slug: finalcad-observations-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Phases API from Finalcad — 3 operation(s) for phases.
  name: Finalcad Phases API
  phrasing_intents:
  - id: phasesGetPhases
    intent: List a project's phases
    question: What phases are already deployed in my construction project?
  - id: phasesCreatePhase
    intent: Add a phase to a project
    question: How do I add a new phase to a construction project?
  - id: phasesUpdatePhase
    intent: Rename or reorder a phase
    question: How do I rename a phase in my project?
  - id: phasesDeletePhase
    intent: Delete a project phase
    question: How do I remove a phase from a project?
  phrasing_ops: 4
  slug: finalcad-phases-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Project details API from Finalcad — 5 operation(s) for project details.
  name: Finalcad Project  details API
  phrasing_intents:
  - id: projectDetailsCreateANewProject
    intent: Create a new construction project
    question: How do I set up a new construction project for my organization in Finalcad One?
  - id: projectDetailsGetProjectsListFiltered
    intent: List projects in an organization
    question: What projects exist in my organization?
  - id: projectDetailsUpdateProject
    intent: Update a construction project's details
    question: Can I change a project's name, description or end date?
  - id: projectDetailsCheckProjectSettings
    intent: Check a project's settings
    question: What are the current settings of a project?
  - id: projectDetailsDeleteAProject
    intent: Delete a project
    question: How do I delete a project?
  - id: projectDetailsAddProjectLogo
    intent: Add a logo to a construction project
    question: How do I attach a logo to a project?
  - id: projectDetailsRemoveProjectLogos
    intent: Remove logos from a construction project
    question: How do I take a logo off a project?
  - id: projectDetailsGetProjectLogos
    intent: List a project's logos
    question: Which logos are attached to a project?
  phrasing_ops: 9
  slug: finalcad-project-details-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Project libraries API from Finalcad — 7 operation(s) for project libraries.
  name: Finalcad Project libraries API
  phrasing_intents:
  - id: projectLibrariesGetProjectCommonObservations
    intent: List a project's common observations
    question: Which common observations are available for a project?
  - id: projectLibrariesGetProjectFormPriorities
    intent: List a project's form priorities
    question: What form priorities exist for a project?
  - id: projectLibrariesGetProjectFormTemplates
    intent: List form templates available in a project
    question: Which form templates can I use in my Finalcad project?
  - id: projectLibrariesGetProjectObservationPriorities
    intent: List a project's observation priorities
    question: What observation priorities exist for a project?
  - id: projectLibrariesGetProjectObservationStatus
    intent: List a project's observation statuses
    question: Which observation statuses are available for a project?
  - id: projectLibrariesGetProjectObservationNextStatus
    intent: List statuses following an observation status
    question: What statuses can an observation move to next?
  - id: projectLibrariesGetProjectTrades
    intent: List a project's trades
    question: Which trades are defined for a project?
  phrasing_ops: 7
  slug: finalcad-project-libraries-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Project members management API from Finalcad — 4 operation(s) for project members management.
  name: Finalcad Project members management API
  phrasing_intents:
  - id: projectMembersManagementChangeRole
    intent: Change a user's role in a project
    question: Can I change a person's role on a construction project?
  - id: projectMembersManagementGetMembers
    intent: List members of a project
    question: Who is currently on my project?
  - id: projectMembersManagementAddMembersToAProject
    intent: Add users to a project
    question: How do I invite a new team member to a construction project?
  - id: projectMembersManagementRemoveMembersInAProject
    intent: Remove users from a project
    question: Can I remove a team member from a construction project?
  - id: projectMembersManagementGetProjectRoles
    intent: List roles available on a project
    question: What roles can I assign to members on a project?
  phrasing_ops: 5
  slug: finalcad-project-members-management-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Referential API from Finalcad — 4 operation(s) for referential.
  name: Finalcad Referential API
  phrasing_intents:
  - id: referentialGetDataReferentials
    intent: List data referentials
    question: Which data referentials exist in my organization?
  - id: referentialCreateDataReferential
    intent: Create a data referential
    question: How do I upload a new referential file to the organization?
  - id: referentialGetDataReferential
    intent: Get one data referential
    question: What is the content of a specific data referential?
  - id: referentialDeleteDataReferential
    intent: Delete a data referential
    question: How do I remove a referential from the organization?
  - id: referentialRenameDataReferential
    intent: Rename a data referential
    question: Can I rename a data referential?
  - id: referentialUpdateDataReferential
    intent: Replace a data referential's content
    question: How do I replace the content of an existing referential?
  phrasing_ops: 6
  slug: finalcad-referential-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The User organizations API from Finalcad — 1 operation(s) for user organizations.
  name: Finalcad User organizations API
  phrasing_intents:
  - id: userOrganizationsGetOrganizationId
    intent: Get my organization IDs
    question: Which organization IDs can I see as a member?
  phrasing_ops: 1
  slug: finalcad-user-organizations-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Webhooks API from Finalcad — 5 operation(s) for webhooks.
  name: Finalcad Webhooks API
  phrasing_intents:
  - id: createHook
    intent: Create a webhook subscription
    question: How do I subscribe to a Finalcad One event so my URL is called when it fires?
  - id: getEventsList
    intent: List events a webhook can subscribe to
    question: Which events can I subscribe to with a webhook?
  - id: getHooksForTheOrganization
    intent: List an organization's webhook subscriptions
    question: Which webhook subscriptions does an organization have?
  - id: getHook
    intent: Get one webhook subscription
    question: What event and URL does a specific webhook subscription use?
  - id: deleteHook
    intent: Delete a webhook subscription
    question: How do I stop a webhook from posting to my URL?
  - id: updateHook
    intent: Update an existing webhook subscription
    question: Can I point an existing webhook at a different URL?
  phrasing_ops: 6
  slug: finalcad-webhooks-api
- baseURL: https://developer.finalcad.cloud/api
  baseurl_source: declared
  description: The Workspaces API from Finalcad — 17 operation(s) for workspaces.
  name: Finalcad Workspaces API
  phrasing_intents:
  - id: workspacesGetWorkspaces
    intent: List workspaces in the organization
    question: What workspaces exist in my organization?
  - id: workspacesCreateWorkspace
    intent: Create a workspace
    question: How do I create a new workspace in my organization?
  - id: workspacesGetWorkspace
    intent: Get a workspace
    question: What are the details of one workspace?
  - id: workspacesUpdateWorkspace
    intent: Update a workspace
    question: How do I rename a workspace?
  - id: workspacesAddMembers
    intent: Add a user to a workspace
    question: How do I add someone to a workspace even if they aren't a Finalcad user yet?
  - id: workspacesFormTemplatesGetWorkspaceFormTemplates
    intent: List a workspace's form templates
    question: What form templates exist in my workspace?
  - id: workspacesFormTemplatesSetWorkspaceFormTemplateCustomReportAssociation
    intent: Link a form template to a custom report
    question: How do I attach an uploaded custom report template to a form template?
  - id: workspacesGetMembers
    intent: List members of a workspace
    question: Who are the members of my workspace?
  phrasing_ops: 22
  slug: finalcad-workspaces-api
artifact_total: 36
asyncapis:
- description: ''
  name: Finalcad Webhooks
  slug: finalcad-webhooks
common:
- group: other
  href: https://artifacts.apis.io/finalcad/capabilities/finalcad-capability-edges.yml
  title: Finalcad Business Capability Map
  type: CapabilityMap
  url: capabilities/finalcad-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/finalcad/overlays/finalcad-projects-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalcad-projects-overlay.yaml
- group: other
  href: https://artifacts.apis.io/finalcad/overlays/finalcad-organizations-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalcad-organizations-overlay.yaml
- group: other
  href: https://artifacts.apis.io/finalcad/overlays/finalcad-medias-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalcad-medias-overlay.yaml
- group: other
  href: https://artifacts.apis.io/finalcad/overlays/finalcad-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalcad-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/finalcad/overlays/finalcad-libraries-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalcad-libraries-overlay.yaml
- group: other
  href: https://artifacts.apis.io/finalcad/overlays/finalcad-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/finalcad-authentication-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.finalcad.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.finalcad.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.finalcad.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.finalcad.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.finalcad.com/en/articles/43-introductory-guide-to-apis
- group: build
  title: ''
  type: Postman
  url: https://developer.finalcad.com/
- group: build
  href: https://artifacts.apis.io/finalcad/collections/finalcad.postman_collection.json
  title: ''
  type: PostmanCollection
  url: collections/finalcad.postman_collection.json
- group: operate
  title: ''
  type: Support
  url: https://help.finalcad.com/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.finalcad.com/en/collections/20-public-api
- group: start
  title: ''
  type: Login
  url: https://finalcadone-web.eu.finalcad.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FinalCAD
- group: operate
  title: ''
  type: StatusPage
  url: https://status.finalcad.cloud/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.orisha.com/en/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.orisha.com/fr/legal/mentions-legales/
- group: company
  title: ''
  type: Blog
  url: https://www.orisha.com/fr/construction/blog/
- group: auth
  href: https://artifacts.apis.io/finalcad/authentication/finalcad-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finalcad-authentication.yml
- group: design
  href: https://artifacts.apis.io/finalcad/conventions/finalcad-conventions.yml
  title: ''
  type: Conventions
  url: conventions/finalcad-conventions.yml
- group: design
  href: https://artifacts.apis.io/finalcad/errors/finalcad-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/finalcad-problem-types.yml
- group: design
  href: https://artifacts.apis.io/finalcad/lifecycle/finalcad-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/finalcad-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/finalcad/changelog/finalcad-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/finalcad-changelog.yml
- group: design
  href: https://artifacts.apis.io/finalcad/data-model/finalcad-data-model.yml
  title: ''
  type: DataModel
  url: data-model/finalcad-data-model.yml
- group: design
  href: https://artifacts.apis.io/finalcad/conformance/finalcad-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finalcad-conformance.yml
- group: design
  href: https://artifacts.apis.io/finalcad/asyncapi/finalcad-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/finalcad-webhooks.yml
- group: start
  href: https://artifacts.apis.io/finalcad/sandbox/finalcad-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/finalcad-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/finalcad/plans/finalcad-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finalcad-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/finalcad/rate-limits/finalcad-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/finalcad-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/finalcad/packages/finalcad-packages.yml
  title: ''
  type: Packages
  url: packages/finalcad-packages.yml
- group: agent
  href: https://artifacts.apis.io/finalcad/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/finalcad/llms/finalcad-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finalcad-llms.txt
- group: auth
  href: https://artifacts.apis.io/finalcad/security/finalcad-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finalcad-domain-security.yml
created: '2026-08-17'
description: Finalcad is a French construction-technology company, founded in Paris in 2011, whose Finalcad One platform digitizes work on building sites — punch lists and defects ("observations"), quality and safety inspection forms, site meetings, plans and BIM models, documents, phases and subcontractor companies — across iOS and Android field apps, a web app (EU and APAC instances), an AutoCAD plugin and the Finalcad One API. The API is a REST surface of 201 published operations spanning organization and workspace administration, project setup and libraries, observations, forms and form answers, locations (folders, plans, IFC/RVT upload), documents, media upload, webhooks, XLSX/PDF exports and a daily Parquet dataset feed for Power BI. Access is restricted to organizations on the Enterprise licence, authenticated with an organization API key plus a per-caller authorization token. Finalcad merged with Wizzcad to form Advae, and Orisha acquired Advae in March 2025; Finalcad is now a solution
  of Orisha Construction, though the developer portal, the API host and the help centre remain live on the Finalcad domains.
finops:
- has_sources: true
  method: derived
  name: Finalcad Finops
  primary_unit: ''
  service_category: ''
  slug: finalcad-finops
  template: true
image: https://res.cloudinary.com/postman/image/upload/t_team_logo_pubdoc/v1/team/7ab6f429a9b1c16b8650531c70d19d77d2e28100973615e0de9f1663a5faf6b7
layout: provider
modified: '2026-08-17'
name: Finalcad
nav: Providers
network: true
overview: 'Finalcad publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Authentication API, Chunk Upload API, Companies API, and 22 more. Tagged areas include Company, Construction, Construction Technology, Field Management, and Project Management.


  The Finalcad catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Finalcad''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, changelog, and 30 more developer resources.'
plans:
- name: Finalcad Plans Pricing
  plan_count: 0
  slug: finalcad-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Finalcad Rate Limits
  slug: finalcad-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Finalcad API Rules
  rule_count: 69
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 13
  slug: finalcad-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 34
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 65.1
    developer_ergonomics: 69.2
    discoverability: 71.4
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 52.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/finalcad/finalcad-2026-09-02T145528.png
security:
- kind: authentication
  name: Finalcad Authentication
  slug: finalcad-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Finalcad Domain Security
  slug: finalcad-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: finalcad-export-datasets-to-bi
  slug: finalcad-export-datasets-to-bi
  url: https://artifacts.apis.io/finalcad/skills/finalcad-export-datasets-to-bi.md
- name: finalcad-onboard-project
  slug: finalcad-onboard-project
  url: https://artifacts.apis.io/finalcad/skills/finalcad-onboard-project.md
- name: finalcad-sync-observations
  slug: finalcad-sync-observations
  url: https://artifacts.apis.io/finalcad/skills/finalcad-sync-observations.md
- name: finalcad-upload-plans-and-documents
  slug: finalcad-upload-plans-and-documents
  url: https://artifacts.apis.io/finalcad/skills/finalcad-upload-plans-and-documents.md
slug: finalcad
tags:
- Company
- Construction
- Construction Technology
- Field Management
- Project Management
- Quality Control
- Safety
- BIM
- Documents
- Collaboration
- Software-as-a-Service
website: https://www.finalcad.com/
---
